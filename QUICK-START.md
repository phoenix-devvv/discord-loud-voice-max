# Quick Start — 5 minutes to loud Discord voice

Equalizer APO is already installed? Skip to step 3. Do NOT reinstall it.

## 1. Get the files (1 min)
Download this repo, or copy the `discord-loud-voice-max` folder to your Windows laptop.
You need: `v5/` or `ultimate/presets/09-maximum-loudness/` for maximum, or `v3/` for clear daily use.

## 2. Install DLLs once (2 min, first time only)
Run `INSTALL-V5-MAXIMUM-LOUD.bat` as admin — it skips Equalizer APO if installed, installs ReaPlugs if missing, and copies the v5 config.
Or manually: ReaPlugs 2.36 from reaper.fm/reaplugs, LoudMax from loudmax.blogspot.com, TDR Nova from tokyodawn.net, OTT from xferrecords.com/freeware. DLLs go to `C:\Program Files\VSTPlugins\`.

## 3. Tick your mic (1 min — the step everyone misses)
Start menu > Configurator > **Capture devices** tab > tick **your microphone only** > OK. Restart if prompted.

## 4. Pick a preset (10 sec)
Run `SWITCH-PRESET.bat` as admin, pick a number:
- **Daily, loud + clear: 4** — v3 Clear Peak, ~+25 dB
- **Louder, still clear: 11** — v4 Ultra Loud Clear, ~+48 dB
- **Maximum: 12** — v5 Maximum Loudness, ~+58 dB

Or copy the preset's `config.txt` by hand to `C:\Program Files\EqualizerAPO\config\config.txt`.

## 5. Add DLLs in the Editor (1 min)
Start menu > Configuration Editor > green + > Plugins > VST Plugin, in this order from the preset's `VST-SETTINGS.txt`:
ReaFIR, ReaGate, TDR Nova, ReaComp-1, OTT, ReaComp-2, ReaXcomp, Kotelnikov, ReaComp-3 (v5 only), LoudMax, ReaLimit.
Use VST2 64-bit only. VST3 will not load.

## 6. Discord settings (30 sec)
Voice & Video: Input Device = your mic, Input Volume 100%, Auto Sensitivity OFF, Noise Suppression OFF, Echo Cancellation OFF, Automatic Gain Control OFF, Audio Subsystem Legacy.

## 7. Mic Test
Discord Mic Test: whisper, normal, shout. All loud, no crackle.
If crackle: OTT 50% → 30% first, then LoudMax -24 dB → -21 dB. Never raise LoudMax Output above -0.3 dB (v5) / -0.5 dB (v4).

Done. To change loudness later, just run `SWITCH-PRESET.bat` again — no reinstall, no restart.
