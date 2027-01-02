#!/usr/bin/env python3
"""Validate instruments.json and generate README.md.

Usage:
    python3 scripts/generate_readme.py          # Generate README.md
    python3 scripts/generate_readme.py --check  # Validate JSON and verify README.md is up to date
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "instruments.json"
README_PATH = ROOT / "README.md"

VALID_TIERS = {"A", "B", "C", "A / B", "B / C", "A / C"}
REQUIRED_INSTRUMENT_FIELDS = {
    "id",
    "name",
    "category",
    "location",
    "hardware",
    "access_tier",
    "interface",
    "programmatic",
    "discoveries",
    "url",
}


def slugify(text: str) -> str:
    slug = text.lower()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug.strip())
    return slug


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def validate_data(data: dict) -> list[str]:
    errors: list[str] = []

    categories = data.get("categories")
    instruments = data.get("instruments")
    if not isinstance(categories, list) or not categories:
        errors.append("`categories` must be a non-empty list.")
        return errors
    if not isinstance(instruments, list) or not instruments:
        errors.append("`instruments` must be a non-empty list.")
        return errors

    cat_ids: set[str] = set()
    for i, cat in enumerate(categories):
        cid = cat.get("id")
        if not cid or not isinstance(cid, str):
            errors.append(f"Category #{i} missing string `id`.")
        elif cid in cat_ids:
            errors.append(f"Duplicate category id: {cid}")
        else:
            cat_ids.add(cid)
        if not cat.get("title"):
            errors.append(f"Category `{cid}` missing `title`.")

    inst_ids: set[str] = set()
    for i, inst in enumerate(instruments):
        missing = REQUIRED_INSTRUMENT_FIELDS - set(inst.keys())
        if missing:
            errors.append(f"Instrument #{i} ({inst.get('id', 'unknown')}) missing fields: {sorted(missing)}")
            continue

        iid = inst["id"]
        if iid in inst_ids:
            errors.append(f"Duplicate instrument id: {iid}")
        inst_ids.add(iid)

        if inst["category"] not in cat_ids:
            errors.append(f"Instrument `{iid}` references unknown category `{inst['category']}`.")

        if inst["access_tier"] not in VALID_TIERS:
            errors.append(f"Instrument `{iid}` has invalid access_tier `{inst['access_tier']}`.")

        if not isinstance(inst["programmatic"], bool):
            errors.append(f"Instrument `{iid}` field `programmatic` must be boolean.")

        parsed = urlparse(inst["url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"Instrument `{iid}` has invalid URL `{inst['url']}`.")

    return errors


def render_readme(data: dict) -> str:
    categories = data["categories"]
    instruments = data["instruments"]
    meta_dirs = data.get("meta_directories", [])

    total = len(instruments)
    num_cats = len(categories)
    num_api = sum(1 for x in instruments if x["programmatic"])
    num_tier_a = sum(1 for x in instruments if "A" in x["access_tier"])

    lines: list[str] = []
    lines.append("# Awesome Remote Instruments [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)")
    lines.append("")
    lines.append(
        "> A curated, cross-disciplinary catalog of **real, physical scientific instruments and hardware testbeds** "
        "that anyone—or any researcher—can operate, program, or schedule remotely over the internet **for free** "
        "to run authentic experiments and make genuinely new scientific discoveries."
    )
    lines.append("")
    lines.append(
        f"**{total} instruments & facilities** across **{num_cats} disciplines** · "
        f"**{num_tier_a}** with direct/self-serve access (Tier A) · "
        f"**{num_api}** with programmatic/API/code interfaces"
    )
    lines.append("")
    lines.append(
        "*(Auto-generated from [`instruments.json`](instruments.json) — see [`CONTRIBUTING.md`](CONTRIBUTING.md) to add an instrument!)*"
    )
    lines.append("")
    lines.append("## Inclusion Criteria")
    lines.append("")
    lines.append("- **Real physical hardware only:** Pure software simulations (e.g., PhET, LabXchange) and passive-only archival data portals (where you cannot steer, schedule, or trigger an instrument) are excluded.")
    lines.append("- **Genuinely free access:** Every entry offers either a permanently free public/community tier, free academic/educational access, or 100% fee-waived non-proprietary research access (where results are published openly).")
    lines.append("- **Discovery-capable:** Suitable for generating genuinely new experimental data, measurements, or publications.")
    lines.append("")
    lines.append("## Access-Tier Key")
    lines.append("")
    lines.append("| Tier | Label | How Access Works |")
    lines.append("| :--- | :--- | :--- |")
    lines.append("| **A** | **Direct / Self-Serve** | Register an account (or no login) and immediately book time, queue jobs, or steer hardware via web UI, Python API, or CLI. |")
    lines.append("| **B** | **Lightweight Application / Academic** | Free for researchers, educators, students, or citizen scientists via a short project request, course enrollment, or institutional email. |")
    lines.append("| **C** | **Open-Science Proposal (User Facility)** | World-class national/international facilities where instrument time is **100% free** for non-proprietary, publishable research via peer-reviewed proposals (supporting remote operation, queue scheduling, or mail-in samples). |")
    lines.append("")
    lines.append("## Responsible Use & Stewardship")
    lines.append("")
    lines.append(
        "Many facilities listed here—especially Tier B and Tier C national user facilities—are publicly or philanthropically funded and expensive to operate. "
        "Please respect their queues, quotas, and staff: **do not submit AI-generated proposal spam or automated help-desk requests.** "
        "If you are a genuine researcher (including a beginner) interested in a Tier C facility, reach out to the beamline or instrument scientists and check their training workshops—staff are generally welcoming and happy to collaborate on well-motivated experiments."
    )
    lines.append("")
    lines.append("## Contents")
    lines.append("")
    for cat in categories:
        count = sum(1 for x in instruments if x["category"] == cat["id"])
        lines.append(f"- [{cat['title']}](#{slugify(cat['title'])}) ({count})")
    lines.append("- [Meta-Directories & Jumping-Off Points](#meta-directories--jumping-off-points)")
    lines.append("- [Contributing](#contributing)")
    lines.append("- [License](#license)")
    lines.append("")

    by_cat: dict[str, list[dict]] = {cat["id"]: [] for cat in categories}
    for inst in instruments:
        by_cat[inst["category"]].append(inst)

    for cat in categories:
        lines.append(f"## {cat['title']}")
        lines.append("")
        if cat.get("description"):
            lines.append(cat["description"])
            lines.append("")
        lines.append("| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |")
        lines.append("| :--- | :--- | :---: | :--- | :--- |")
        for inst in by_cat[cat["id"]]:
            name_link = f"[**{escape_md(inst['name'])}**]({inst['url']})"
            api_badge = " `API`" if inst["programmatic"] else ""
            lines.append(
                f"| {name_link} | {escape_md(inst['hardware'])} | **{inst['access_tier']}** | "
                f"{escape_md(inst['interface'])}{api_badge} | {escape_md(inst['discoveries'])} |"
            )
        lines.append("")

    lines.append("## Meta-Directories & Jumping-Off Points")
    lines.append("")
    for m in meta_dirs:
        lines.append(f"- [**{escape_md(m['name'])}**]({m['url']}) — {escape_md(m['description'])}")
    lines.append("")

    lines.append("## Contributing")
    lines.append("")
    lines.append(
        "Know a real physical scientific instrument, observatory, beamline, wet lab, or hardware testbed that offers "
        "free remote access? Contributions are very welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md), add your "
        "entry to [`instruments.json`](instruments.json), and run `python3 scripts/generate_readme.py`."
    )
    lines.append("")

    lines.append("## License")
    lines.append("")
    lines.append(
        "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)"
    )
    lines.append("")
    lines.append(
        "To the extent possible under law, the contributors have waived all copyright and related or neighboring rights "
        "to this work under [CC0 1.0 Universal](LICENSE)."
    )
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate instruments.json and generate README.md.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate instruments.json and verify README.md is up to date without writing.",
    )
    args = parser.parse_args()

    with DATA_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    errors = validate_data(data)
    if errors:
        print("Validation errors in instruments.json:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    rendered = render_readme(data)

    if args.check:
        if not README_PATH.exists():
            print("README.md does not exist. Run `python3 scripts/generate_readme.py`.", file=sys.stderr)
            return 1
        current = README_PATH.read_text(encoding="utf-8")
        if current != rendered:
            print("README.md is out of sync with instruments.json. Run `python3 scripts/generate_readme.py`.", file=sys.stderr)
            return 1
        print(f"OK: {len(data['instruments'])} instruments validated and README.md is up to date.")
        return 0

    README_PATH.write_text(rendered, encoding="utf-8")
    print(f"Generated README.md with {len(data['instruments'])} instruments across {len(data['categories'])} categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
