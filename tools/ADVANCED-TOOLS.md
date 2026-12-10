# Advanced Tools

Tools added with v6 (2026-12-10). The original tools are listed in `tools/README.md` — this file lists the advanced ones. No install needed, Python 3 only, no dependencies beyond the standard library.

## Tools

| Tool | Run | What it does |
|---|---|---|
| `preset-validator.py` | `python3 tools/preset-validator.py` | Validates all 22 preset configs in the repo: Device lines, Preamp total, Filter syntax, max EQ boost, limiter ceiling. FAILs on Preamp > +24 dB, Output > -0.1 dB, missing Device lines, bad filters. Warnings (not fails) for limiter-absent community presets, Preamp > +20 dB, Output exactly -0.1 dB. Exit 0 = no failures, 1 = any failure. Also accepts single files: `python3 tools/preset-validator.py v6/config-v6-ADVANCED.txt`. `--strict` turns warnings into failures. |
| `gain-calculator.py` | `python3 tools/gain-calculator.py` | Distance gain (inverse square law), gain staging calculator, preset picker. Self-test PASS. See `tools/README.md`. |
| `VALIDATION-REPORT.md` | (read it) | Latest full validation run: 11 PASS clean, 11 PASS with warnings, 0 FAIL, out of 22 files. Every warning explained. Re-generate by running the validator. |

## CI — GitHub Actions

`.github/workflows/test-presets.yml` runs on every push and pull request to `main`, on `ubuntu-latest` with Python 3.11:

1. `python3 v4/test-v4.py` — v4 config validation + loudness simulation
2. `python3 v5/test-v5.py` — v5 config validation + loudness simulation
3. `python3 v6/test-v6.py` — v6 config validation + loudness simulation
4. `python3 tools/gain-calculator.py` — distance gain + self-test
5. `python3 tools/preset-validator.py` — all 22 preset configs

No audio hardware is needed in CI — every test is config validation + dB simulation. A failing test blocks the merge: fix the preset, do not weaken the test.

## Adding a new tool (advanced)

- One file in `tools/`, no dependencies beyond Python standard library.
- Must run with `python3 tools/<tool>.py` from the repo root and exit 0 on success, non-zero on failure.
- Add one row to this file, one row to `tools/README.md` is NOT required (this file is the advanced index — do not edit the existing README), and one entry in `docs/CHANGELOG-V6.md` (or the current changelog file for the version).
- If the tool tests presets, add it to `.github/workflows/test-presets.yml` as a new step.
