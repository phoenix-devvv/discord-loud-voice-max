# FAQ

## Which preset should I use?
- **Daily use, loud + clear:** v3 / 01 Clear Peak (~+25 dB)
- **Louder, still clear:** v4 / 08 Ultra Loud Clear (~+48 dB)
- **Maximum loud:** v5 / 09 Maximum Loudness (~+58 dB)
- **Shouting / gaming:** 04 Gaming Shout
- **Quiet mic / far mic:** 05 Quiet Mic / Whisper
- **Warm / podcast:** 03 Broadcast Radio, 06 Deep Warm Bass
- **Bright / streaming:** 07 Crisp Studio Air

## Can I go louder than v5?
No, not cleanly. v5 already pushes everything to -0.3 dB, 0.3 dB below the digital ceiling of 0 dBFS. Raising gain past that is clipping, not loudness — it sounds like crackling and Discord suppresses it. To sound louder than v5, move the mic closer (15 cm instead of 60 cm, about +12 dB) or use a better mic.

## Will this get me banned on Discord?
No. This is local audio processing on your own mic. Discord has no rule against Equalizer APO or VSTs. Do not use it to deafen people — if friends say it hurts, turn it down.

## Do I need to pay for any DLL?
No. All DLLs in this repo are free: ReaPlugs, LoudMax, TDR Nova, TDR Kotelnikov, OTT, RNNoise. Download only from official pages linked in the READMEs.

## Does it work on Mac / Linux / phone?
No. Equalizer APO is Windows only. On Mac, use a different host (e.g. BlackHole + AU plugins). On phone, Discord mobile has no VST support.

## Does it work for streaming / recording, not just Discord?
Yes. It processes your mic at the Windows audio level, so OBS, Audacity, Zoom, Teams, and games hear the same loud mic. Turn it off (Configurator untick, or SWITCH-PRESET to Balanced) for quiet recordings.

## Why is there a limiter? I said no limit.
The limiter IS what makes it loud. Without it, +58 dB of gain would clip at 0 dBFS and sound broken. With it, quiet parts are pushed up to the ceiling and peaks are held at the ceiling. The ceiling is -0.3 dB, not a volume cap on your voice.

## How do I switch presets fast?
Run `SWITCH-PRESET.bat` as admin, pick 1-12. Live in under 2 seconds, no restart. It backs up your current config first.

## How do I uninstall / go back to normal?
Configurator > Capture devices > untick your mic, or delete `C:\Program Files\EqualizerAPO\config\config.txt` and restore the backup (`config.txt.backup-*.txt`). Or uninstall Equalizer APO from Windows Settings > Apps.
