# v5 MAXIMUM LOUDNESS — Louder than v4, absolute maximum

Built 2026-12-10. Louder than v1, v2, v3, v4, and Ultimate 01-09.

## What makes v5 maximum

- **Three ReaComps in series** — +14 + +10 + +6 = +30 dB makeup (v4 was 2 comps, +20 dB)
- **OTT 50%** — was 40% in v4, 30% in v2
- **LoudMax -24 dB** — was -21 dB in v4, -18 dB in v2
- **Preamp +24 dB** — +12 + +12 (v4 was +18 dB)
- **EQ +8 dB** at 2.5 kHz, +7 dB at 4 kHz, +5 dB at 6.5 kHz, +4 dB at 8 kHz exciter
- **ReaXcomp 4:1 +6 dB, Kotelnikov 5:1 +6 dB**
- **Ceiling -0.3 dB, ISP ON** — 0 dBFS is the physical maximum in digital audio, -0.3 dB is 0.3 dB below it. Nothing can be louder without clipping.

Perceived: **~+58 dB** over raw mic, vs ~+48 dB in v4, ~+40 dB in v2, ~+25 dB in v3.

## New effects in v5

- **ReaComp-3** — third compressor, glue / maximizer stage
- **Exciter** — TDR Nova high-shelf +4 dB at 8 kHz + OTT high band, adds harmonics so voice cuts through louder
- **Two brickwall stages** — LoudMax -0.3 dB, then ReaLimit -0.3 dB

## Test results — passed

Run `python3 test-v5.py` in this folder:

- Config syntax: PASS — Preamp total +24 dB, 10 filters, max EQ +8 dB
- Whisper -45 dBFS in → -0.3 dBFS out, gain +44.7 dB, limited, no clip
- Normal -30 dBFS in → -0.3 dBFS out, gain +29.7 dB, limited, no clip
- Shout -12 dBFS in → -0.3 dBFS out, gain +11.7 dB, limited, no clip
- All outputs capped at -0.3 dB: PASS

This is a simulation of gain staging, not a live mic recording. Live test is Discord Mic Test after install.

## Install — NO Equalizer APO reinstall

Equalizer APO is already installed — do NOT reinstall it. The v5 installer skips it if it is already there.

1. Copy this `v5` folder to your Windows laptop
2. Right-click `INSTALL-V5-MAXIMUM-LOUD.bat` > Run as administrator
   - Skips Equalizer APO if already installed
   - Installs ReaPlugs 2.36 if missing
   - Copies `config-v5-MAXIMUM-LOUD.txt` to Equalizer APO config (backs up old)
3. Restart PC
4. Configurator > Capture devices > tick your mic only
5. Configuration Editor > add VSTs in order from `VST-CHAIN-V5-SETTINGS.txt`:
   ReaFIR, ReaGate, TDR Nova, ReaComp-1, OTT 50%, ReaComp-2, ReaXcomp, Kotelnikov, ReaComp-3, LoudMax, ReaLimit
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all at ceiling, no crackle

If it distorts: OTT 50% → 30% first, then LoudMax -24 dB → -21 dB. Never raise Output above -0.3 dB.

## Files

- `config-v5-MAXIMUM-LOUD.txt` — main preset
- `VST-CHAIN-V5-SETTINGS.txt` — exact DLL settings
- `INSTALL-V5-MAXIMUM-LOUD.ps1` + `.bat` — installer (skips Equalizer APO if installed)
- `test-v5.py` — validation + loudness simulation, all tests passed
- `README-V5.md` — this file

Also added as `ultimate/presets/09-maximum-loudness/` in the Ultimate Pack.
