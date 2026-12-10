# Changelog — v6 ADVANCED SMART (2026-12-10)

This file covers v6 only. The full history (v1–v5, Ultimate Pack, community presets, amplifiers, boosters) is in `CHANGELOG.md` at the repo root — this file does not replace it.

## v6 — 2026-12-10 — ADVANCED SMART

### New preset: v6 / 10 Advanced Smart — loud + smart, less squashed than v5

- **Positioning:** ~+52 dB perceived — 6 dB below v5 (~+58 dB), 4 dB above v4 (~+48 dB). The 6 dB is given up on purpose to buy back dynamics.
- **Preamp +20 dB** (+12 + +8; v5 was +24 dB).
- **2x ReaComp, not 3:** ReaComp-1 +11 dB makeup, ReaComp-2 +9 dB makeup. ReaComp-3 (v5, +6 dB) removed on purpose.
- **Sidechain-aware ReaComp-1 (NEW):** detector high-pass 200 Hz, RMS 5 ms. Bass thumps / desk knocks / plosives no longer pump the compressor. Honest scope note: Equalizer APO does not route an external sidechain bus into a VST, so this is ReaComp's built-in detector filter (internal sidechain), not external ducking.
- **Stronger de-esser:** TDR Nova 6500 Hz, Ratio 5:1 (v5 was 4:1), Threshold -22 dB.
- **Slower ReaComp-2:** Attack 5 ms (v5 was 1 ms), Release 120 ms — transients survive.
- **Gentler multiband + glue:** ReaXcomp 3:1 +5 dB (v5 was 4:1 +6 dB), Kotelnikov 3:1 +4 dB (v5 was 5:1 +6 dB).
- **OTT 35%** (v5 was 50%, v4 was 40%).
- **EQ +7 dB** at 2.5 kHz, exciter +3 dB at 8 kHz (v5 was +8 dB / +4 dB).
- **LoudMax -22 dB / -0.4 dB**, ReaLimit -0.4 dB (v5 was -24 dB / -0.3 dB).
- **ReaGate -42 dB** (v5 was -40 dB).
- **Test:** `test-v6.py` passed — config syntax PASS (Preamp +20 dB, 10 filters, max EQ +7 dB, OTT 35%, detector HP 200 Hz); whisper -45 dBFS → -0.4 dBFS (+44.6 dB), normal -30 dBFS → -0.4 dBFS (+29.6 dB), shout -12 dBFS → -0.4 dBFS (+11.6 dB); all capped at -0.4 dB, no clip in simulation.
- **Installer:** `INSTALL-V6-ADVANCED.ps1/.bat` skips Equalizer APO if already installed (same as v5).
- **Also added as** `ultimate/presets/10-advanced-smart/` (config.txt + VST-SETTINGS.txt, verified identical to the v6/ files with `diff`).
- **Validator:** v6 passes `tools/preset-validator.py` with no warnings.

### New tool: preset validator

- `tools/preset-validator.py` — validates all 22 preset configs (v1 root, v2–v6, ultimate 01–10, community 01–06). Checks Device lines, Preamp total (fail > +24 dB), Filter syntax, max EQ boost (fail > +12 dB), limiter ceiling (fail > -0.1 dB). Limiter-absent community presets are warnings, not failures, by design.
- `tools/VALIDATION-REPORT.md` — first full run: **11 PASS clean, 11 PASS with warnings, 0 FAIL, out of 22 files, exit 0**. Every warning explained in the report.
- Negative tests (throwaway configs in /tmp): Preamp +32 dB, Output -0.05 dB, missing `Device: all`, PK without Gain — all 4 correctly FAIL, exit 1; clean config correctly PASSes.
- Two validator bugs found and fixed during testing: preamp sign formatting (`+-2 dB` → `-2 dB`) and ceiling rounding (`-0.05 dB` displayed as `-0.1 dB` — now shown to 2 decimals).

### New: GitHub Actions CI

- `.github/workflows/test-presets.yml` — runs on every push / pull request to `main`, `ubuntu-latest`, Python 3.11: `v4/test-v4.py`, `v5/test-v5.py`, `v6/test-v6.py`, `tools/gain-calculator.py`, `tools/preset-validator.py`. No audio hardware needed. Failing tests block the merge.

### New docs

- `tools/ADVANCED-TOOLS.md` — validator + calculator + CI index. Existing `tools/README.md` untouched.
- This file, `docs/CHANGELOG-V6.md`. Existing root `CHANGELOG.md` untouched.

### What still needs doing (not done by this task)

- GitHub upload: `v6/` (6 files), `ultimate/presets/10-advanced-smart/` (2 files), `tools/preset-validator.py`, `tools/VALIDATION-REPORT.md`, `tools/ADVANCED-TOOLS.md`, `.github/workflows/test-presets.yml`, `docs/CHANGELOG-V6.md` — 13 new files. The main agent uploads these via browser; nothing was uploaded by this task.
- Root `README.md` preset table and root `CHANGELOG.md` do not yet list v6 — update them at upload time (separate task, to avoid editing existing files here).
- `SWITCH-PRESET.bat/.ps1` does not yet offer v6 / preset 10 — add option 13 in a follow-up.
