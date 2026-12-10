# v6 ADVANCED SMART — Loud + smart, less squashed than v5

Built 2026-12-10. Louder than v4, smarter than v5.

## What makes v6 advanced (not just louder)

v5 chased maximum loudness: 3 compressors, OTT 50%, LoudMax -24 dB, ~+58 dB. It is the loudest preset in this repo — and the most squashed. v6 gives back 6 dB of raw drive to buy back dynamics.

- **Sidechain-aware ReaComp-1** — detector high-pass at 200 Hz, RMS 5 ms. Bass thumps, desk knocks, and plosives no longer pump the whole compressor. Honest note: Equalizer APO does not route a second audio bus into a VST, so this is ReaComp's built-in detector filter (internal sidechain), not external ducking.
- **Stronger de-esser** — TDR Nova 6500 Hz, 5:1 (v5 was 4:1), Threshold -22 dB.
- **Slower ReaComp-2** — Attack 5 ms (v5 was 1 ms), Release 120 ms. Transients (t, k, p) survive.
- **Gentler multiband + glue** — ReaXcomp 3:1 +5 dB (v5 was 4:1 +6 dB), Kotelnikov 3:1 +4 dB (v5 was 5:1 +6 dB).
- **No ReaComp-3** — v5's third compressor is dropped on purpose. Two compressors + multiband + glue is enough at OTT 35%.
- **OTT 35%** — between v4's 40% and v3's 10%. Less harsh than v5's 50%.
- **Preamp +20 dB** — +12 + +8 (v5 was +24 dB).
- **EQ +7 dB** at 2.5 kHz, exciter +3 dB at 8 kHz (v5 was +8 dB / +4 dB).
- **Ceiling -0.4 dB, ISP ON** — between v4's -0.5 dB and v5's -0.3 dB.

Perceived: **~+52 dB** over raw mic, vs ~+58 dB in v5, ~+48 dB in v4, ~+25 dB in v3.

## Test results — passed

Run `python3 test-v6.py` in this folder:

- Config syntax: PASS — Preamp total +20 dB, 10 filters, max EQ +7 dB, OTT 35%, detector HP 200 Hz
- Whisper -45 dBFS in → -0.4 dBFS out, gain +44.6 dB, limited, no clip
- Normal -30 dBFS in → -0.4 dBFS out, gain +29.6 dB, limited, no clip
- Shout -12 dBFS in → -0.4 dBFS out, gain +11.6 dB, limited, no clip
- All outputs capped at -0.4 dB: PASS

This is a simulation of gain staging, not a live mic recording. Live test is Discord Mic Test after install. Also run `python3 ../tools/preset-validator.py` — v6 passes with no warnings.

## Install — NO Equalizer APO reinstall

Equalizer APO is already installed — do NOT reinstall it. The v6 installer skips it if it is already there (same as v5).

1. Copy this `v6` folder to your Windows laptop
2. Right-click `INSTALL-V6-ADVANCED.bat` > Run as administrator
   - Skips Equalizer APO if already installed
   - Installs ReaPlugs 2.36 if missing
   - Copies `config-v6-ADVANCED.txt` to Equalizer APO config (backs up old)
3. Restart PC
4. Configurator > Capture devices > tick your mic only
5. Configuration Editor > add VSTs in order from `VST-CHAIN-V6-SETTINGS.txt`:
   ReaFIR, ReaGate, TDR Nova, ReaComp-1 (detector HP 200 Hz), OTT 35%, ReaComp-2, ReaXcomp, Kotelnikov, LoudMax, ReaLimit
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all loud, consonants clear, no pumping

If it pumps on bass / desk knocks: ReaComp-1 detector HP 200 Hz → 300 Hz.
If esses pierce: TDR Nova de-esser -22 dB → -25 dB.
If it crackles: OTT 35% → 25% first, then LoudMax -22 dB → -19 dB. Never raise Output above -0.4 dB.
If it sounds too squashed: do NOT add ReaComp-3 back — switch to v3 Clear Peak instead.

## Files

- `config-v6-ADVANCED.txt` — main preset
- `VST-CHAIN-V6-SETTINGS.txt` — exact DLL settings
- `INSTALL-V6-ADVANCED.ps1` + `.bat` — installer (skips Equalizer APO if installed)
- `test-v6.py` — validation + loudness simulation, all tests passed
- `README-V6.md` — this file

Also added as `ultimate/presets/10-advanced-smart/` in the Ultimate Pack.
