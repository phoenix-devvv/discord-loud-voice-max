# Validation Report — all presets in this repo

Generated 2026-12-10 by running:
```
python3 tools/preset-validator.py
```
Validator: `tools/preset-validator.py` (exit code 0 = no failures).
Re-run it any time after editing a config. CI runs it on every push — see `.github/workflows/test-presets.yml`.

## Result

**Summary: 11 PASS clean, 11 PASS with warnings, 0 FAIL, out of 22 files — RESULT: PASS**

No file failed. Every warning below is intentional and documented, not a bug.

## Per-file results

| File | Status | Preamp total | Filters | Max EQ | Limiter ceiling |
|---|---|---|---|---|---|
| `config.txt` (v1 MAX) | PASS | +18 dB | 9 | +6 dB | -0.30 dB |
| `v2/config-v2-MAX-PLUS.txt` | PASS (warnings) | +24 dB | 9 | +7 dB | -0.10 dB |
| `v3/config-v3-CLEAR-PEAK.txt` | PASS | +12 dB | 9 | +4 dB | -1.00 dB |
| `v4/config-v4-ULTRA-LOUD.txt` | PASS | +18 dB | 9 | +7 dB | -0.50 dB |
| `v5/config-v5-MAXIMUM-LOUD.txt` | PASS (warnings) | +24 dB | 10 | +8 dB | -0.30 dB |
| `v6/config-v6-ADVANCED.txt` | PASS | +20 dB | 10 | +7 dB | -0.40 dB |
| `ultimate/presets/01-clear-peak/config.txt` | PASS | +12 dB | 9 | +4 dB | -1.00 dB |
| `ultimate/presets/02-max-loud/config.txt` | PASS (warnings) | +24 dB | 9 | +7 dB | -0.10 dB |
| `ultimate/presets/03-broadcast-radio/config.txt` | PASS | +14 dB | 9 | +4 dB | -1.00 dB |
| `ultimate/presets/04-gaming-shout/config.txt` | PASS | +18 dB | 9 | +5 dB | -1.00 dB |
| `ultimate/presets/05-quiet-mic-whisper/config.txt` | PASS (warnings) | +24 dB | 9 | +6 dB | -1.00 dB |
| `ultimate/presets/06-deep-warm-bass/config.txt` | PASS | +14 dB | 9 | +5 dB | -1.00 dB |
| `ultimate/presets/07-crisp-studio-air/config.txt` | PASS | +12 dB | 9 | +4 dB | -1.00 dB |
| `ultimate/presets/08-ultra-loud-clear/config.txt` | PASS | +18 dB | 9 | +7 dB | -0.50 dB |
| `ultimate/presets/09-maximum-loudness/config.txt` | PASS (warnings) | +24 dB | 10 | +8 dB | -0.30 dB |
| `ultimate/presets/10-advanced-smart/config.txt` | PASS | +20 dB | 10 | +7 dB | -0.40 dB |
| `community/01-clean-voice/config.txt` | PASS (warnings) | -2 dB | 4 | +2 dB | none |
| `community/02-dialogue-clarity/config.txt` | PASS (warnings) | -3 dB | 4 | +3 dB | none |
| `community/03-mic-boost-16db/config.txt` | PASS (warnings) | +16 dB | 0 | n/a | none |
| `community/04-rnnoise-noise-first/config.txt` | PASS (warnings) | +4 dB | 3 | +2 dB | none |
| `community/05-hum-removal-50hz/config.txt` | PASS (warnings) | n/a | 3 | n/a | none |
| `community/06-hum-removal-60hz/config.txt` | PASS (warnings) | n/a | 3 | n/a | none |

## Warnings, explained

1. **v2 / 02-max-loud — Preamp +24 dB, Output exactly -0.10 dB.**
   Intentional: v2 is the hottest old preset, and -0.1 dB is the allowed limit (not above it). No margin, so the validator flags it. Do not raise the Output.
2. **v5 / 09-maximum-loudness — Preamp +24 dB.**
   Intentional: v5 is maximum loudness. Preamp +24 dB is the validator's hard limit, not above it.
3. **05-quiet-mic-whisper — Preamp +24 dB.**
   Intentional: a very quiet / far mic needs +24 dB. Same limit as v5.
4. **Community 01 / 02 — negative Preamp (-2 dB / -3 dB), no limiter.**
   Intentional: these are headroom EQ presets from equalizer-apo.app. Negative preamp leaves headroom for the EQ boosts. No limiter because they are EQ-only starting points — add LoudMax after them if you want loudness.
5. **Community 03 — no Filters, no limiter.**
   Intentional: a preamp-only +16 dB boost from a Tom's Hardware forum example. Nothing to EQ, nothing to limit in the file itself.
6. **Community 04 — no limiter.**
   Intentional: RNNoise noise-first preset. The VST is added in the Editor; the config file itself is EQ + Preamp only.
7. **Community 05 / 06 — no Preamp lines, no limiter.**
   Intentional: hum-removal utility presets (notch filters only). They are meant to be stacked before a loud preset, not used alone.

## What the validator checks (rules)

FAIL (hard): missing `Device: Microphone` or `Device: all` (or wrong order); unparseable Preamp line; Preamp total > +24 dB or < -10 dB; Filter missing Fc/Hz; PK filter missing Gain; Filter Q <= 0 or > 50; Filter Fc outside 20-20000 Hz; max EQ boost > +12 dB; limiter Output/Ceiling > -0.1 dB.

WARNING (soft): no limiter ceiling found; Output exactly -0.1 dB; max EQ boost > +8 dB; Preamp total > +20 dB; no Filter lines; negative Preamp total; no Preamp lines.

## Validator self-check (negative tests, 2026-12-10)

The validator was also tested against 5 throwaway configs in /tmp (not in the repo) to prove it actually fails bad input:
- Preamp total +32 dB → FAIL ("Preamp total +32.0 dB exceeds +24 dB"), exit 1. Correct.
- LoudMax Output -0.05 dB → FAIL ("limiter Output/Ceiling -0.05 dB is above -0.1 dB"), exit 1. Correct.
- Missing `Device: all` → FAIL ("missing 'Device: all'"), exit 1. Correct.
- PK filter without Gain → FAIL ("PK filter missing Gain"), exit 1. Correct.
- Clean config (Preamp +12 dB, PK +7 dB, Output -0.40 dB) → PASS. Correct.

Full negative-test run: 1 PASS clean, 0 PASS with warnings, 4 FAIL, out of 5 files, exit 1.
