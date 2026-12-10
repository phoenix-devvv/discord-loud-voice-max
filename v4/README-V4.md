# v4 ULTRA LOUD CLEAR — Louder than now, still clear peak

Built 2026-12-10. Louder than v1, v2, v3, and Ultimate 01-07.

## What makes v4 louder

- **Two ReaComps in series** — +12 dB makeup + +8 dB makeup = +20 dB, instead of one compressor +15 dB
- **OTT 40%** — was 30% in v2, 10% in v3
- **LoudMax -21 dB** — was -18 dB in v2, -9 dB in v3
- **Preamp +18 dB + EQ +7 dB** at 2.5 kHz
- **Ceiling -0.5 dB, ISP ON** — safer than v2's -0.1 dB, so peaks don't clip

Perceived: **~+48 dB** over raw mic, vs ~+40 dB in v2, ~+25 dB in v3.

## Test results — passed

Run `python3 test-v4.py` in this folder:

- Config syntax: PASS — Preamp total +18 dB, 9 filters, max EQ +7 dB, Device: Microphone
- Whisper -45 dBFS in → -0.5 dBFS out, gain +44.5 dB, limited, no clip
- Normal -30 dBFS in → -0.5 dBFS out, gain +29.5 dB, limited, no clip
- Shout -12 dBFS in → -0.5 dBFS out, gain +11.5 dB, limited, no clip
- All outputs capped at -0.5 dB: PASS

This is a simulation of gain staging, not a live mic recording. Live test is Discord Mic Test after install.

## Install DLLs + test on Windows

1. Copy this `v4` folder to your Windows laptop
2. Right-click `INSTALL-V4-ULTRA-LOUD.bat` > Run as administrator
   - Installs Equalizer APO 1.4.2 + ReaPlugs 2.36
   - Opens official pages for LoudMax, TDR Nova, OTT — download VST2 64-bit
   - Copies `config-v4-ULTRA-LOUD.txt` to Equalizer APO config (backs up old)
3. Restart PC
4. Configurator > Capture devices > tick your mic only
5. Configuration Editor > add VSTs in order from `VST-CHAIN-V4-SETTINGS.txt`:
   ReaFIR, ReaGate, TDR Nova, ReaComp-1, OTT 40%, ReaComp-2, ReaXcomp, Kotelnikov, LoudMax, ReaLimit
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all loud, no crackle

If it distorts: OTT 40% → 25% first, then LoudMax -21 dB → -18 dB. Never raise Output above -0.5 dB.

## Files

- `config-v4-ULTRA-LOUD.txt` — main preset
- `VST-CHAIN-V4-SETTINGS.txt` — exact DLL settings
- `INSTALL-V4-ULTRA-LOUD.ps1` + `.bat` — installer
- `test-v4.py` — validation + loudness simulation, all tests passed
- `README-V4.md` — this file

Also added as `ultimate/presets/08-ultra-loud-clear/` in the Ultimate Pack.
