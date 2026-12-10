# Discord Loud Voice — ULTIMATE PACK

**Advanced level. 7 preset types. 3 loudness levels. Properly organised.**

Built 2026-12-10. Equalizer APO 1.4.2 + free VST DLLs. For Discord mic only.
Rule: **loud, but clear — never distorted.** Every preset ends at -1.0 dB ceiling, ISP ON.

## Quick start — 2 minutes

1. Copy this `ultimate` folder to your Windows laptop
2. Right-click `INSTALL-ULTIMATE.bat` > Run as administrator
3. Pick a preset number 1-7 in the menu — it installs Equalizer APO + ReaPlugs and copies that preset
4. Restart PC
5. Configurator > Capture devices > tick your mic only
6. Configuration Editor > add the VSTs listed in that preset's `VST-SETTINGS.txt`
7. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Audio Subsystem Legacy, Mic Test

## Presets — choose one

| # | Preset | Loudness | Clarity | Best for | Preamp | ReaComp | OTT | LoudMax |
|---|---|---|---|---|---|---|---|---|
| 01 | **Clear Peak** ⭐ recommended | High | Very High | Daily Discord, talking | +12 dB | 3:1, +8 dB | 10% | -9 / -1.0 dB |
| 02 | **Max Loud** | Extreme | Medium | Loudest possible, noisy ok | +24 dB | 8:1, +15 dB | 30% | -18 / -0.1 dB |
| 03 | **Broadcast Radio** | High | High | Hosting, podcast, DJ voice | +14 dB | 4:1, +9 dB | OFF | -10 / -1.0 dB |
| 04 | **Gaming Shout** | Very High | Medium-High | Gaming, shouts don't clip | +18 dB | 6:1, +12 dB | 15% | -12 / -1.0 dB |
| 05 | **Quiet Mic / Whisper** | Extreme | Medium | Very quiet mic, far mic | +24 dB | 8:1, +15 dB | 25% | -15 / -1.0 dB |
| 06 | **Deep Warm Bass** | High | Medium-High | Deep voice, warm talk | +14 dB | 3:1, +8 dB | OFF | -9 / -1.0 dB |
| 07 | **Crisp Studio Air** | Medium-High | Very High | Recording, streaming, clear speech | +12 dB | 2:1, +6 dB | OFF | -8 / -1.0 dB |

Start with **01 Clear Peak**. Only switch if you need a specific sound above.

## Loudness levels — same preset, 3 levels

Every preset in `presets/` has a clear version. To make any preset louder *without* distortion, change LoudMax only:

- **Medium:** LoudMax Threshold -8 dB, Output -1.0 dB
- **Loud:** LoudMax Threshold -12 dB, Output -1.0 dB
- **Max:** LoudMax Threshold -15 dB, Output -1.0 dB

Never raise Output above -1.0 dB, never raise Preamp first. That is how you stay clear.

## Folder structure — properly organised

```
ultimate/
  README.md                  <- you are here, master index
  PRESET-GUIDE.md            <- how to choose, test, fix distortion
  INSTALL-ULTIMATE.bat       <- run as admin, menu installer
  INSTALL-ULTIMATE.ps1       <- the installer script
  dll-chain/
    VST-MASTER-SETTINGS.md   <- all DLLs, all downloads, all settings in one place
  presets/
    01-clear-peak/
      config.txt             <- copy to C:\Program Files\EqualizerAPO\config\config.txt
      VST-SETTINGS.txt
    02-max-loud/
      config.txt
      VST-SETTINGS.txt
    03-broadcast-radio/
      config.txt
      VST-SETTINGS.txt
    04-gaming-shout/
      config.txt
      VST-SETTINGS.txt
    05-quiet-mic-whisper/
      config.txt
      VST-SETTINGS.txt
    06-deep-warm-bass/
      config.txt
      VST-SETTINGS.txt
    07-crisp-studio-air/
      config.txt
      VST-SETTINGS.txt
```

Old versions are still in the parent folder: v1 `config.txt`, v2 in `v2/`, v3 in `v3/`. Ultimate re-uses v3 as 01 and v2 as 02, so nothing is lost.

## Features — what's in the chain

All presets use the same advanced chain, tuned per type:

1. **Windows Mic Boost** +20 to +30 dB, Input 100% — hardware gain first
2. **ReaFIR / RNNoise** — noise reduction *before* gain, so loud ≠ noisy
3. **ReaGate** — silence in pauses, -40 to -50 dB
4. **Equalizer APO Preamp + Peak EQ** — amplifier + presence boost at 2.5-4 kHz
5. **TDR Nova** — dynamic EQ, presence only when speaking, de-esser at 6.5-7 kHz
6. **ReaComp** — main compressor, 2:1 to 8:1 per preset
7. **OTT** — upward multiband compression, 0% to 30% per preset, lifts quiet parts
8. **ReaXcomp** — multiband compressor, 2:1 to 4:1
9. **TDR Kotelnikov** — glue compressor (02 only, optional in others)
10. **LoudMax** — brickwall limiter, Threshold -8 to -18 dB, Output -1.0 dB, ISP ON
11. **ReaLimit** — final ceiling -1.0 dB, catches inter-sample peaks
12. **Discord settings** — Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy

Plus:
- **Voicemeeter fallback** in `PRESET-GUIDE.md` — if Equalizer APO can't attach to your mic
- **Mic distance trick** — 60 cm → 15 cm = ~+12 dB free, no extra noise
- **Test checklist** in `PRESET-GUIDE.md` — whisper / normal / shout, "ssss" test, silence test

## DLLs — all free, official sites only

- Equalizer APO 1.4.2 — https://sourceforge.net/projects/equalizerapo/files/
- ReaPlugs 2.36 — https://www.reaper.fm/reaplugs/ — ReaComp, ReaXcomp, ReaFIR, ReaGate, ReaLimit
- LoudMax — https://loudmax.blogspot.com — LoudMax64.dll, VST2 64-bit
- TDR Nova 2.2.3 — https://www.tokyodawn.net/tdr-nova/
- TDR Kotelnikov — https://www.tokyodawn.net/tdr-kotelnikov/
- OTT 1.37 — https://xferrecords.com/freeware
- RNNoise — Noise Suppression for Voice by werman, 48 kHz only

Use VST2 64-bit only. VST3 will not load in Equalizer APO 1.4.2. Put DLLs in `C:\Program Files\VSTPlugins\`, not Downloads.

## Safety

All presets except 02 end at -1.0 dB. 02 ends at -0.1 dB and is the only one that can distort easily — use 01 for daily use. If friends say it hurts, turn it down. Loud that hurts is not a better preset.
