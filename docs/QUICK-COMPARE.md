# Quick Compare — every preset on one page

Built 2026-12-10. One page, no scrolling through ten READMEs. Pick a row,
then read that preset's own README for the install steps and VST settings.

**Scope note — read this first:** this table covers what is actually in
the repo today: **v1, v1 Balanced, v2, v3, v4, v5, v6** and **Ultimate
presets 01–10**. There is **no v7 and no Ultimate preset 11 in the repo
yet** — no v7 folder, no preset-11 folder, no test for either. This file
does not invent specs for them. When v7 / preset 11 are built, add their
rows here and delete this note.

Perceived-loudness figures (~+dB) come from the repo's own test scripts
(`v4/test-v4.py`, `v5/test-v5.py`, `v6/test-v6.py`) and the preset READMEs.
Those are gain-staging simulations, not live mic recordings. Ultimate
presets 03–07 do not have a simulated perceived figure — the table gives
their Preamp total and LoudMax threshold instead, which is what the
configs actually say. Do not compare a simulated number with a config
number as if they were measured the same way.

Discord settings are the same for every row: Input Device = your mic,
Input Volume 100%, AGC OFF, Noise Suppression OFF, Echo Cancellation OFF,
Audio Subsystem Legacy. See `ultimate/PRESET-GUIDE.md`.

## The versioned presets (v1–v6)

| Preset | Loudness | Distortion risk | Preamp | LoudMax | OTT | Best use | Switcher |
|---|---|---|---|---|---|---|---|
| **v1 MAX** | ~+30 dB | Medium | +18 dB | −12 dB / −0.3 dB | — | First loud preset, simple chain | 1 |
| **v1 Balanced** | ~+10 dB (safe fallback) | Low | +10 dB | — | — | Fallback / reset to clean | 2 |
| **v2 MAX PLUS** | ~+40 dB | **High — most squashed** | +24 dB | −18 dB / −0.1 dB | 30% | Loudest of the early versions; superseded by v4 | 3 |
| **v3 CLEAR PEAK** | ~+25 dB | **Low** | +12 dB | −9 dB / −1.0 dB | 10% | **Recommended daily preset** — clear, not distorted | 4 |
| **v4 ULTRA LOUD CLEAR** | ~+48 dB | Medium | +18 dB | −21 dB / −0.5 dB | 40% | Loud and still clear; best loud daily | 11 |
| **v5 MAXIMUM LOUDNESS** | ~+58 dB | **High** | +24 dB | −24 dB / −0.3 dB | 50% | Physical maximum; short bursts, not all-day | 12 |
| **v6 ADVANCED SMART** | ~+52 dB | Medium | +20 dB | −22 dB / −0.4 dB | 35% | Loud + smart: detector HP 200 Hz, no pumping from bass thumps | — *not in switcher yet* |

*Switcher = option number in `SWITCH-PRESET.bat` / `.ps1` (run as admin,
10 seconds, no reinstall). v6 is not in the switcher yet — copy
`v6/config-v6-ADVANCED.txt` to
`C:\Program Files\EqualizerAPO\config\config.txt` manually until the
switcher is updated. v3's switcher entry (option 4) points to
`v3\config-v3-CLEAR-PEAK.txt`, which does not exist in a fresh GitHub
clone — use `ultimate/presets/01-clear-peak/config.txt` instead, which
is the same preset.*

## The Ultimate Pack presets (01–10)

01, 08, 09, and 10 are the same presets as v3, v4, v5, and v6 above.
02–07 are Ultimate-only.

| # | Preset | Preamp | LoudMax | Level | Best use | Switcher |
|---|---|---|---|---|---|---|
| 01 | Clear Peak (= v3) | +12 dB | −9 dB / −1.0 dB | Medium | Daily, 90% of people | 4 |
| 02 | Max Loud (= v2 chain) | +24 dB | −18 dB / −0.1 dB | Max | Loudest, do not care if squashed | 5 |
| 03 | Broadcast Radio | +14 dB | −10 dB / −1.0 dB | Loud | Warm, hosting / talking a lot | 6 |
| 04 | Gaming Shout | +18 dB | −12 dB / −1.0 dB | Loud | Gaming, shouts do not clip | 7 |
| 05 | Quiet Mic / Whisper | +24 dB | −15 dB / −1.0 dB | Max | Very quiet / far mic, quiet room only | 8 |
| 06 | Deep Warm Bass | +14 dB | −9 dB / −1.0 dB | Medium | Deep voice, warm low end | 9 |
| 07 | Crisp Studio Air | +12 dB | −8 dB / −1.0 dB | Medium | Recording / streaming, crisp highs | 10 |
| 08 | Ultra Loud Clear (= v4) | +18 dB | −21 dB / −0.5 dB | — | Loud and clear | 11 |
| 09 | Maximum Loudness (= v5) | +24 dB | −24 dB / −0.3 dB | — | Absolute maximum | 12 |
| 10 | Advanced Smart (= v6) | +20 dB | −22 dB / −0.4 dB | — | Loud + smart, less squashed than v5 | — *not in switcher yet* |

Level (Medium / Loud / Max) is from `ultimate/PRESET-GUIDE.md`:
Medium = LoudMax −8 dB, Loud = −12 dB, Max = −15 dB, output −1.0 dB
(except 02, which is −0.1 dB by design).

## How to choose in 10 seconds

- **Do not know?** v3 / 01 Clear Peak. It works for 90% of people.
- **Want loud, still clear?** v4 / 08 Ultra Loud Clear.
- **Want loudest, do not care if squashed?** v5 / 09 Maximum Loudness —
  short bursts only, see `docs/SAFETY.md`.
- **Want loud + smart?** v6 / 10 Advanced Smart — 6 dB less drive than
  v5, transients survive, no pumping from bass thumps.
- **Hosting / talking a lot?** 03 Broadcast Radio.
- **Gaming and shouting?** 04 Gaming Shout.
- **Mic very quiet / far away?** 05 Quiet Mic / Whisper — quiet room only.
- **Deep voice?** 06 Deep Warm Bass.
- **Recording / streaming?** 07 Crisp Studio Air.
- **Something is wrong and you need clean fast?** v1 Balanced
  (switcher 2) or `SWITCH-PRESET.bat` > 0 to restore backup. See
  `docs/ADVANCED-TROUBLESHOOTING.md` section 8.

## Distortion risk — what it actually means

- **Low (v3):** consonants survive, shouts stay clean, room noise stays
  low. You can use this all day.
- **Medium (v1, v4, v6):** loud and mostly clean. Shouts and esses may
  need the de-esser or a small OTT cut. Fine for daily use if your
  room is quiet.
- **High (v2, v5):** squashed, hissy between words, shouts can crackle.
  Use for short bursts, or when maximum loudness matters more than
  sounding natural. If it crackles, lower OTT first (v5 50% → 30%,
  v4 40% → 25%), then LoudMax threshold up 3 dB. Never raise LoudMax
  Output above the preset ceiling.

## If it is too quiet / too loud

- **Too quiet:** lower LoudMax threshold before raising Preamp. Check
  mic distance (60 cm → 15 cm is about +12 dB free), Windows input
  100%, Configurator capture tick, Discord Legacy / AGC off.
- **Too loud / friends complain:** switch down one row (v5 → v6 → v4 →
  v3), do not just turn Discord Input Volume down. See
  `docs/SAFETY.md` for the turn-down ladder.
- **Crackling:** OTT down first, then LoudMax threshold up 3 dB, then
  first Preamp down 2 dB. Never raise Output.
- **Noisy:** strengthen ReaFIR / RNNoise / gate, or reduce OTT. A
  louder preset will not fix noise — it amplifies it.

## Not in this table

- **Community presets (01–06)** — clean voice, dialogue clarity,
  mic boost +16 dB, RNNoise-first, hum removal 50/60 Hz. They are
  utility presets, not loudness presets. See `community/README.md`.
- **v7 / Ultimate preset 11** — do not exist yet. See the scope note
  at the top.

## See also

- `ultimate/PRESET-GUIDE.md` — the per-preset fix table
- `docs/MIC-BUYING-GUIDE.md` — which preset pairs with which mic
- `docs/ADVANCED-TROUBLESHOOTING.md` — when the table's fix does not work
- `tools/preset-builder.html` — build a custom config from v3/v4/v5
- `tools/loudness-simulator.py` — simulate whisper / normal / shout
  for v3/v4/v5/v6
