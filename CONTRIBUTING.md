# Contributing to Awesome Remote Instruments

Thank you for helping expand this catalog of free remote-access scientific instruments!

## Inclusion Criteria

Every submitted instrument **must** meet all three requirements:

1. **Real physical hardware:** The instrument must be a real physical apparatus, observatory, beamline, wet lab, or hardware testbed. Pure software simulations (e.g., PhET, LabXchange) and passive-only archival data portals (where users cannot steer, schedule, program, or trigger hardware) are out of scope.
2. **Genuinely free access:** The instrument must offer one of:
   - **Tier A (Direct / Self-Serve):** Free public/community account (or no login) with immediate booking, queuing, or control.
   - **Tier B (Lightweight Application / Academic):** Free for researchers, educators, students, or citizen scientists via a short project request, course enrollment, or institutional email.
   - **Tier C (Open-Science Proposal):** National/international user facility providing 100% fee-waived remote or mail-in access for non-proprietary, publishable research via peer-reviewed proposals.
3. **Discovery-capable:** Suitable for generating genuinely new experimental data, measurements, or scientific publications.

## How to Add or Update an Instrument

`README.md` is auto-generated from [`instruments.json`](instruments.json). Please do not edit `README.md` directly.

1. Fork this repository and create a branch.
2. Add or edit an entry in `instruments.json` following the schema below:

```json
{
  "id": "unique-kebab-case-id",
  "name": "Instrument or Facility Name",
  "category": "astronomy",
  "location": "City, Country",
  "hardware": "Concise description of the physical apparatus",
  "access_tier": "A",
  "interface": "Web UI / Python API / Mail-in + Remote GUI",
  "programmatic": true,
  "discoveries": "Concrete examples of real experiments or discoveries possible",
  "url": "https://example.org/"
}
```

3. Regenerate `README.md` and run validation locally:

```bash
python3 scripts/generate_readme.py
python3 scripts/generate_readme.py --check
```

4. Open a pull request with a brief note explaining how you verified that the instrument is active and offers free remote access.

## Adding a New Discipline

If your instrument belongs to a scientific discipline not yet listed in `categories` (e.g., oceanography, seismology, ecology, acoustics), feel free to add a new object to the `categories` array in `instruments.json`.
