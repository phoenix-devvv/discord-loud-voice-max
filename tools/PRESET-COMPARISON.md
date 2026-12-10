# Preset Comparison — all presets in this repo

Generated 2026-12-10 by running:

```
python3 tools/preset-compare.py --markdown
```

Parsed from the repo's own config + VST settings files. Perceived dB is only shown where the repo documents it; 'n/a' means no figure exists in the repo — not zero.

| Preset | Preamp total | Max EQ | OTT | LoudMax threshold | Ceiling | Perceived |
|---|---|---|---|---|---|---|
| v1 MAX | +18 dB | +6 dB | n/a | -12 dB | -0.3 dB | ~+30 dB |
| v1 Balanced (fallback) | +10 dB | +4 dB | n/a | -9 dB | -0.3 dB | n/a |
| v2 MAX PLUS | +24 dB | +7 dB | 30% | -18 dB | -0.1 dB | ~+40 dB |
| v3 CLEAR PEAK | +12 dB | +4 dB | 10% | -9 dB | -1.0 dB | ~+25 dB |
| v4 ULTRA LOUD CLEAR | +18 dB | +7 dB | 40% | -21 dB | -0.5 dB | ~+48 dB |
| v5 MAXIMUM LOUDNESS | +24 dB | +8 dB | 50% | -24 dB | -0.3 dB | ~+58 dB |
| v6 ADVANCED SMART | +20 dB | +7 dB | 35% | -22 dB | -0.4 dB | ~+52 dB |
| v7 STREAMER LOW-LATENCY | +16 dB | +6 dB | 15% | -18 dB | -0.6 dB | ~+42 dB |
| Ultimate 01 Clear Peak | +12 dB | +4 dB | 10% | -9 dB | -1.0 dB | ~+25 dB |
| Ultimate 02 Max Loud | +24 dB | +7 dB | 30% | -18 dB | -0.1 dB | ~+40 dB |
| Ultimate 03 Broadcast Radio | +14 dB | +4 dB | OFF | -10 dB | -1.0 dB | n/a |
| Ultimate 04 Gaming Shout | +18 dB | +5 dB | 15% | -12 dB | -1.0 dB | n/a |
| Ultimate 05 Quiet Mic / Whisper | +24 dB | +6 dB | 25% | -15 dB | -1.0 dB | n/a |
| Ultimate 06 Deep Warm Bass | +14 dB | +5 dB | OFF | -9 dB | -1.0 dB | n/a |
| Ultimate 07 Crisp Studio Air | +12 dB | +4 dB | OFF | -8 dB | -1.0 dB | n/a |
| Ultimate 08 Ultra Loud Clear | +18 dB | +7 dB | 40% | -21 dB | -0.5 dB | ~+48 dB |
| Ultimate 09 Maximum Loudness | +24 dB | +8 dB | 50% | -24 dB | -0.3 dB | ~+58 dB |
| Ultimate 10 Advanced Smart | +20 dB | +7 dB | 35% | -22 dB | -0.4 dB | ~+52 dB |
| Ultimate 11 Streamer Low-Latency | +16 dB | +6 dB | 15% | -18 dB | -0.6 dB | ~+42 dB |
| Community 01 Clean Voice | -2 dB | +2 dB | n/a | n/a | n/a | n/a |
| Community 02 Dialogue Clarity | -3 dB | +3 dB | n/a | n/a | n/a | n/a |
| Community 03 Mic Boost +16 dB | +16 dB | n/a | n/a | n/a | n/a | n/a |
| Community 04 RNNoise Noise-First | +4 dB | +2 dB | n/a | n/a | n/a | n/a |
| Community 05 Hum Removal 50 Hz | n/a | n/a | n/a | n/a | n/a | n/a |
| Community 06 Hum Removal 60 Hz | n/a | n/a | n/a | n/a | n/a | n/a |

## Notes

- **v1 Balanced (fallback)** (`Discord-Loud-Balanced.txt`): EQ-only / utility preset — no loudness figure
- **Ultimate 03 Broadcast Radio** (`ultimate/presets/03-broadcast-radio/config.txt`): Loudness: High (no dB figure in repo)
- **Ultimate 04 Gaming Shout** (`ultimate/presets/04-gaming-shout/config.txt`): Loudness: Very High (no dB figure in repo)
- **Ultimate 05 Quiet Mic / Whisper** (`ultimate/presets/05-quiet-mic-whisper/config.txt`): Loudness: Extreme (no dB figure in repo)
- **Ultimate 06 Deep Warm Bass** (`ultimate/presets/06-deep-warm-bass/config.txt`): Loudness: High (no dB figure in repo)
- **Ultimate 07 Crisp Studio Air** (`ultimate/presets/07-crisp-studio-air/config.txt`): Loudness: Medium-High (no dB figure in repo)
- **Community 01 Clean Voice** (`community/01-clean-voice/config.txt`): EQ-only / utility preset — no loudness figure
- **Community 02 Dialogue Clarity** (`community/02-dialogue-clarity/config.txt`): EQ-only / utility preset — no loudness figure
- **Community 03 Mic Boost +16 dB** (`community/03-mic-boost-16db/config.txt`): EQ-only / utility preset — no loudness figure
- **Community 04 RNNoise Noise-First** (`community/04-rnnoise-noise-first/config.txt`): EQ-only / utility preset — no loudness figure
- **Community 05 Hum Removal 50 Hz** (`community/05-hum-removal-50hz/config.txt`): EQ-only / utility preset — no loudness figure
- **Community 06 Hum Removal 60 Hz** (`community/06-hum-removal-60hz/config.txt`): EQ-only / utility preset — no loudness figure

## Which preset to pick

| You want | Pick | Why |
|---|---|---|
| Daily driver, loud + clear | **v3 Clear Peak** (~+25 dB) | Lowest distortion risk. OTT 10% only, ceiling -1.0 dB. Start here. |
| Louder, still clear | **v4 Ultra Loud Clear** (~+48 dB) | Two compressors, OTT 40%, ceiling -0.5 dB. |
| Loud + smart, less squashed than v5 | **v6 Advanced Smart** (~+52 dB) | Detector HP 200 Hz, OTT 35%, ceiling -0.4 dB. |
| Maximum loudness, don't care if squashed | **v5 Maximum Loudness** (~+58 dB) | Physical maximum in this repo. High distortion risk — short bursts, not all day. |
| Streaming / recording / hosting | **v7 Streamer** (~+42 dB) for streaming + Discord at once, **v3** for recording, **Ultimate 03 Broadcast Radio** for hosting | v7 drops the multiband stage and uses 1 compressor + OTT 15%, so it is light on CPU and low-latency. See `docs/STREAMING-OBS-GUIDE.md`. |
| Shouting / gaming | **Ultimate 04 Gaming Shout** | Fast compressor, OTT 15%, LoudMax -12 dB. |
| Very quiet / far mic | **Ultimate 05 Quiet Mic / Whisper** | Preamp +24 dB, OTT 25% — lifts whispers. |
| Deep / warm voice | **Ultimate 06 Deep Warm Bass** | Bass-forward EQ, OTT off. |
| Bright / studio clarity | **Ultimate 07 Crisp Studio Air** | Bright EQ, OTT off, very low distortion risk. |
| Just clean up my voice, no loudness | **Community 01 Clean Voice** or **02 Dialogue Clarity** | EQ-only, negative preamp. Add LoudMax after them if you want loudness. |
| Remove hum | **Community 05 (50 Hz)** or **06 (60 Hz)** | Notch filters only — stack BEFORE a loud preset, not instead of one. |

**v7 Streamer Low-Latency** (~+42 dB) is the streamer pick: Preamp +16 dB,
OTT 15%, LoudMax -18 dB, ceiling -0.6 dB, one fast compressor (1 ms / 80 ms),
no multiband stage — built for OBS + Discord at the same time, for hours,
without delay or CPU spikes. It is 10 dB below v6 on purpose.

## How to read the numbers

- **Preamp total** — sum of all `Preamp:` lines in the config. +24 dB is
  the repo's hard limit (see `tools/preset-validator.py`).
- **Max EQ** — biggest positive Filter Gain in the config.
- **OTT** — OTT upward-compression depth from the VST settings file.
  OFF means the preset deliberately skips OTT (broadcast / bass / air).
  Higher OTT = louder whispers, but also louder breaths and keyboard noise.
- **LoudMax** — LoudMax threshold. More negative = more loudness drive.
- **Ceil.** — limiter Output / ceiling. Nothing may go above this; never
  raise it to fix distortion — lower OTT or Preamp instead.
- **Perceived** — documented perceived gain over a raw mic, from the
  repo's own READMEs. "n/a" means the repo never measured / stated a
  figure for that preset. Do not quote a guessed number.
- Ultimate 01/02/08/09/10/11 are the same presets as v3/v2/v4/v5/v6/v7,
  so they share those figures. Community presets are EQ-only starting
  points from public guides — see `community/SOURCES.md` for attribution.

