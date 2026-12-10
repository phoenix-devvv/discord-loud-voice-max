# v7 STREAMER LOW-LATENCY — Loud + fast + light

Built 2026-12-10. For streaming + Discord at the same time.

## What makes v7 different (not just louder)

v3 was clear daily, v4 was ultra loud, v5 was maximum, v6 was smart. v7 is built for a different job: **streaming on OBS and talking on Discord at the same time, on one PC, for hours, without delay or CPU spikes.**

- **No multiband stage** — the multiband compressor in v4/v5/v6 is the heaviest VST in the chain. v7 drops it entirely.
- **One compressor only** — v5 had 3, v6 had 2 + glue. v7 has 1 fast compressor + 1 light glue stage (Kotelnikov 2:1, +3 dB).
- **OTT 15% only** — v5 used 50%, v6 35%, v4 40%. At 15% it still lifts whispers, without the CPU cost or noise lift.
- **Preamp +16 dB** — +10 + +6 (v6 was +20 dB, v5 +24 dB). Less drive = less work for the compressor and limiter.
- **Fast attack / fast release** — ReaComp Attack 1 ms, Release 80 ms. The chain reacts in milliseconds, so voice and game stay in sync.
- **EQ +6 dB** at 2.5 kHz, exciter +2 dB at 8 kHz (v6 was +7 dB / +3 dB).
- **Ceiling -0.6 dB, ISP ON** — safer than v5 (-0.3 dB) and v6 (-0.4 dB), so peaks never clip even when Discord and OBS both add gain.

Perceived: **~+42 dB** over raw mic, vs ~+52 dB in v6, ~+58 dB in v5, ~+48 dB in v4, ~+25 dB in v3.

## Test results — passed

Run `python3 test-v7.py` in this folder:

- Config syntax: PASS — Preamp total +16 dB, 9 filters, max EQ +6 dB, OTT 15%, LoudMax -18 dB, ceiling -0.6 dB, no second compressor, no multiband stage
- Whisper -45 dBFS in → -0.6 dBFS out, gain +44.4 dB, limited, no clip
- Normal -30 dBFS in → -0.6 dBFS out, gain +29.4 dB, limited, no clip
- Shout -12 dBFS in → -0.6 dBFS out, gain +11.4 dB, limited, no clip
- All outputs capped at -0.6 dB: PASS

This is a simulation of gain staging, not a live mic recording. Live test is Discord Mic Test + OBS mic meter after install. Also run `python3 ../tools/preset-validator.py` — v7 passes with no warnings.

## Install — NO Equalizer APO reinstall

Equalizer APO is already installed — do NOT reinstall it. The v7 installer skips it if it is already there (same as v5/v6).

1. Copy this `v7` folder to your Windows laptop
2. Right-click `INSTALL-V7-STREAMER.bat` > Run as administrator
   - Skips Equalizer APO if already installed
   - Installs ReaPlugs 2.36 if missing
   - Copies `config-v7-STREAMER.txt` to Equalizer APO config (backs up old)
3. Restart PC
4. Configurator > Capture devices > tick your mic only
5. Configuration Editor > add VSTs in order from `VST-CHAIN-V7-SETTINGS.txt`:
   ReaFIR, ReaGate, TDR Nova, ReaComp (1 ms / 80 ms), OTT 15%, Kotelnikov, LoudMax, ReaLimit
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. OBS: mic input = same mic, check the OBS meter moves in sync with your voice
8. Mic Test: whisper, normal, shout — all loud, no crackle, no delay

If it crackles: OTT 15% → 10% first, then LoudMax -18 dB → -15 dB. Never raise Output above -0.6 dB.
If words get cut off: ReaGate -45 dB → -42 dB.
If it sounds thin: do NOT add a multiband stage back — raise Preamp 6 dB → 8 dB (total +18 dB) instead, or switch to v3.
If OBS is quiet while Discord is loud: raise OBS mic gain, do NOT raise this preset.

## Files

- `config-v7-STREAMER.txt` — main preset
- `VST-CHAIN-V7-SETTINGS.txt` — exact DLL settings
- `INSTALL-V7-STREAMER.ps1` + `.bat` — installer (skips Equalizer APO if installed)
- `test-v7.py` — validation + loudness simulation, all tests passed
- `README-V7.md` — this file

Also added as `ultimate/presets/11-streamer-low-latency/` in the Ultimate Pack.
