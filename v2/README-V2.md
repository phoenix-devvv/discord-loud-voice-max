# Discord Loud Voice v2 — MAX PLUS

Louder than v1. Same goal: max loudness, no clipping.

## What changed from v1

| | v1 | v2 MAX PLUS |
|---|---|---|
| Preamp | +18 dB | +12 + +12 = **+24 dB** |
| Peak EQ | +6 dB @ 2.5k | **+7 dB @ 2.5k, +6 dB @ 4k** |
| ReaComp | 6:1, -30 dB, +12 makeup | **8:1, -36 dB, +15 makeup** |
| Upward compression | — | **OTT 30% — lifts whispers up** |
| Dynamic EQ | — | **TDR Nova — +3 dB @ 3k only when speaking** |
| Glue comp | — | **TDR Kotelnikov 4:1** |
| LoudMax | -12 dB / -0.3 dB | **-18 dB / -0.1 dB** |
| Final limiter | — | **ReaLimit -0.1 dB, 2nd limiter** |
| Noise first | — | **ReaFIR / RNNoise before gain** |
| Perceived gain | ~+30 dB | **~+40 dB** |

OTT is the big jump: it does upward and downward compression at the same time, so quiet parts come forward while loud parts are controlled. TDR Nova is a dynamic EQ — each band can compress only when that frequency gets loud, so presence boosts don't boost room noise in pauses.

## Files in v2

- `config-v2-MAX-PLUS.txt` — main preset, copy to `C:\Program Files\EqualizerAPO\config\config.txt`
- `VST-CHAIN-V2-SETTINGS.txt` — exact settings for all 8 DLL stages
- `INSTALL-V2-MAX-PLUS.ps1` + `.bat` — auto-installer, run as admin
- `README-V2.md` — this file

## Install v2

1. Copy the `v2` folder to your Windows laptop
2. Right-click `INSTALL-V2-MAX-PLUS.bat` > Run as administrator
3. It installs Equalizer APO 1.4.2 + ReaPlugs, copies the v2 config (backs up v1)
4. It opens official pages for LoudMax, TDR Nova, TDR Kotelnikov, OTT — download VST2 64-bit from each, install to `C:\Program Files\VSTPlugins\`
5. Restart PC
6. Configurator > Capture devices > tick your mic only
7. Configuration Editor > add VSTs in order: ReaFIR, TDR Nova, ReaComp, OTT, ReaXcomp, Kotelnikov, LoudMax, ReaLimit — settings in `VST-CHAIN-V2-SETTINGS.txt`
8. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Audio Subsystem Legacy, Mic Test

Use VST2 64-bit only. VST3 will not load in Equalizer APO 1.4.2. If OTT VST2 isn't in the new Xfer installer, skip OTT and use ReaXcomp 4:1 instead.

## If v2 is too much

- Too noisy / breaths loud: OTT 30% → 15%, keep noise reduction on
- Distorts: LoudMax -18 dB → -12 dB, second Preamp 12 dB → 6 dB
- Still too much: go back to v1 `config.txt` in the parent folder — your v1 backup is also saved in `C:\Program Files\EqualizerAPO\config\`

## Other methods included

- **Voicemeeter Banana** as a fallback if APO can't attach to your mic: mic → Voicemeeter Input, +12 dB gain + compressor, Discord Input = Voicemeeter Output
- **Mic distance:** 60 cm → 15 cm = ~+12 dB free, no extra noise

Full v1 chain and Discord settings are in the parent `README.md`.
