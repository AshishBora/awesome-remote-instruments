#!/usr/bin/env python3
"""Verify that all instrument URLs in instruments.json resolve cleanly."""
from __future__ import annotations

import json
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check(item: dict) -> tuple[str, str, str]:
    url = item.get("url", "")
    name = item.get("name", item.get("id", "?"))
    if not url:
        return (name, url, "NO_URL")
    ctx = ssl.create_default_context()
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=12, context=ctx) as r:
                if 200 <= r.status < 400:
                    return (name, url, f"OK {r.status}")
        except urllib.error.HTTPError as e:
            if e.code in (403, 405, 429) and method == "HEAD":
                continue
            if e.code in (403, 429):
                return (name, url, f"BOT_GATE {e.code}")
            if method == "HEAD":
                continue
            return (name, url, f"HTTP {e.code}")
        except Exception as e:
            if method == "HEAD":
                continue
            return (name, url, f"ERR {type(e).__name__}: {str(e)[:80]}")
    return (name, url, "FAIL")


def main() -> None:
    data = json.loads((ROOT / "instruments.json").read_text())
    items = data["instruments"] if isinstance(data, dict) and "instruments" in data else data
    with ThreadPoolExecutor(max_workers=20) as ex:
        results = list(ex.map(check, items))
    bad = [r for r in results if not r[2].startswith(("OK", "BOT_GATE"))]
    print(f"Checked {len(items)} URLs: {len(items) - len(bad)} alive, {len(bad)} failed/timed out")
    for name, url, st in bad:
        print(f"  {st:28s} | {name:40s} | {url}")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
