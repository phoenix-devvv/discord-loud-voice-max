# Discord Loud Voice — MAX, No-Compromise

Built 2026-12-10. Equalizer APO 1.4.2 + DLL chain for Discord.
Your voice, as loud as Discord can cleanly receive it.

## Start here — new in this repo
- **QUICK-START.md** — 5 minutes to loud voice, no reinstall
- **SWITCH-PRESET.bat** — switch any preset 1-14 in 10 seconds, no reinstall, auto-backup
- **TROUBLESHOOTING.md** — no effect, distortion, noise, esses, VST won't load
- **FAQ.md** — which preset, can I go louder than v5, ban risk, uninstall
- **CHANGELOG.md** — what changed in v1-v7
- **LICENSE** — MIT

## All presets — pick one

| Preset | Folder | Loudness | Best for |
|---|---|---|---|
| v1 MAX | `config.txt` | ~+30 dB | First try |
| v1 Balanced | `Discord-Loud-Balanced.txt` | ~+20 dB | Safe fallback if MAX crackles |
| v2 MAX PLUS | `v2/` | ~+40 dB | Loudest old version, most squashed |
| v3 CLEAR PEAK | `v3/` / `ultimate/presets/01-clear-peak/` | ~+25 dB | **Daily use — loud + clear** |
| 02 Max Loud | `ultimate/presets/02-max-loud/` | ~+40 dB | Extreme loud |
| 03 Broadcast Radio | `ultimate/presets/03-broadcast-radio/` | ~+28 dB | Warm, hosting / podcast |
| 04 Gaming Shout | `ultimate/presets/04-gaming-shout/` | ~+35 dB | Shouts don't clip |
| 05 Quiet Mic / Whisper | `ultimate/presets/05-quiet-mic-whisper/` | ~+45 dB | Very quiet / far mic |
| 06 Deep Warm Bass | `ultimate/presets/06-deep-warm-bass/` | ~+28 dB | Deep, full voice |
| 07 Crisp Studio Air | `ultimate/presets/07-crisp-studio-air/` | ~+25 dB | Bright, streaming |
| v4 ULTRA LOUD CLEAR | `v4/` / `ultimate/presets/08-ultra-loud-clear/` | ~+48 dB | Louder than v2, still clear |
| **v5 MAXIMUM LOUDNESS** | `v5/` / `ultimate/presets/09-maximum-loudness/` | **~+58 dB** | **Absolute maximum** |
| v6 ADVANCED SMART | `v6/` / `ultimate/presets/10-advanced-smart/` | ~+52 dB | Loud + smart, less squashed than v5 |
| v7 STREAMER LOW-LATENCY | `v7/` / `ultimate/presets/11-streamer-low-latency/` | ~+42 dB | Streaming + Discord, low CPU / low latency |

v5 is the physical maximum: everything pushed to -0.3 dB, 0.3 dB below the 0 dBFS ceiling. Nothing can be louder without clipping.

v6 gives back 6 dB to buy back dynamics (OTT 35%, 2 compressors, detector HP 200 Hz). v7 gives back more (OTT 15%, 1 compressor, no multiband) to buy back low latency and low CPU for streaming + Discord at the same time.

## Tools — build and check your own preset

| Tool | What it does |
|---|---|
| `tools/preset-builder.html` | Offline web page: pick base preset, Preamp, OTT, LoudMax — it generates your `config.txt` with Copy + Download, and shows loudness + distortion risk |
| `tools/loudness-simulator.py` | CLI simulator: put in whisper / normal / shout levels, get capped output for v3/v4/v5/v6 (v7 not added yet — use `v7/test-v7.py` for v7) |
| `tools/preset-validator.py` | Checks any config in the repo: Preamp total, filter syntax, max EQ boost, limiter ceiling — v7 passes clean |
| `tools/gain-calculator.py` | Mic distance gain: 60 cm → 15 cm = +12 dB, and any other distance |

## What you got

| File | What it is |
|---|---|
| `config.txt` | **MAIN preset — MAX.** Copy to `C:\Program Files\EqualizerAPO\config\config.txt` |
| `Discord-Loud-Balanced.txt` | Fallback if MAX crackles. Preamp +10 dB instead of +18 dB |
| `VST-CHAIN-SETTINGS.txt` | Exact knob settings for ReaComp, ReaXcomp, LoudMax |
| `INSTALL-LOUD-VOICE.ps1` + `.bat` | Auto-installer. Right-click `.bat` > Run as administrator |
| `README.md` | This file |

## The chain — all the methods, in order

This is why it's loud *and* doesn't just distort:

1. **Windows Mic Boost +30 dB** — Sound Settings > your mic > Levels / Input volume 100%
2. **Equalizer APO Preamp +18 dB** — the amplifier, in `config.txt`
3. **Peak EQ** — +6 dB at 2,500 Hz, +5 dB at 4,000 Hz. Presence = perceived loudness. Cut 300 Hz mud, cut 80 Hz rumble x2
4. **ReaComp (DLL)** — compressor, 6:1, Threshold -30 dB, Makeup +12 dB. Quiet words get pulled up
5. **ReaXcomp (DLL)** — multiband compressor, 3:1. Bass/mids/highs compressed separately
6. **LoudMax (DLL)** — brickwall limiter, Threshold -12 dB, Output -0.3 dB, Link ON, ISP ON. Caps peaks at 0 dB so you can drive everything before it hard without clipping
7. **Discord settings** — Input 100%, AGC OFF, Noise Suppression OFF, Echo Cancellation OFF, Audio Subsystem Legacy

Total perceived gain: ~+30 dB over raw mic.

### About "no limit"

There is a hard limit in digital audio: 0 dBFS. Above that is clipping, not loudness — it sounds like crackling and Discord will suppress it.

So this preset doesn't remove the ceiling, it *uses* it: the limiter sits at -0.3 dB and everything before it is pushed up to that ceiling. That is the loudest clean signal possible. Turning Preamp to +40 dB without a limiter would be quieter in Discord, because it would be distorted.

If MAX still isn't loud enough for you, lower LoudMax Threshold from -12 dB to -15 dB. Don't raise Preamp past +18 dB first.

## Install — 10 minutes

### Option A: Auto (recommended)
1. Copy this whole folder to your Windows laptop
2. Right-click `INSTALL-LOUD-VOICE.bat` > **Run as administrator**
3. It downloads Equalizer APO 1.4.2 and ReaPlugs, installs them, copies `config.txt`
4. It opens the LoudMax blog — download VST2 64-bit, copy `LoudMax64.dll` to `C:\Program Files\VSTPlugins\`
5. **Restart your PC**

### Option B: Manual
1. **Equalizer APO 1.4.2** — https://sourceforge.net/projects/equalizerapo/files/ — download `EqualizerAPO-x64-1.4.2.exe`, run it
2. **Peace (optional GUI)** — https://sourceforge.net/projects/peace-equalizer-apo-extension/ — easier sliders, not required
3. **ReaPlugs 2.36 64-bit** — https://www.reaper.fm/reaplugs/ — install, DLLs go to `C:\Program Files\VSTPlugins\ReaPlugs\`
4. **LoudMax v1.46/1.47** — https://loudmax.blogspot.com — VST2 64-bit zip, copy `LoudMax64.dll` to `C:\Program Files\VSTPlugins\`
5. Copy `config.txt` from this folder to `C:\Program Files\EqualizerAPO\config\config.txt` (overwrite, backup the old one first)
6. **Restart your PC**

## The step everyone misses — install it on the MIC

Equalizer APO installs on playback devices by default. For Discord voice you need it on the capture device:

1. Start menu > **Configurator**
2. Go to the **Capture devices** tab (not Playback)
3. Tick **your microphone only**, untick everything else, OK
4. If it has no effect on Windows 11 24H2+, in Configurator > Troubleshooting Options, tick **LFX/GFX**
5. Restart again if prompted

## Add the DLLs in the Editor

The `config.txt` has the VST lines commented out on purpose — the Editor writes them correctly with your settings saved inside.

1. Start menu > **Configuration Editor**
2. Open `config.txt` — you should see Preamp 18 dB and the 9 filters
3. Click green **+** > **Plugins > VST Plugin**, pick:
   - `C:\Program Files\VSTPlugins\ReaPlugs\reacomp-standalone.dll`
4. Click **Open panel**, set the ReaComp values from `VST-CHAIN-SETTINGS.txt`
5. Repeat for `reaxcomp-standalone.dll` (optional), then `LoudMax64.dll` **last**
6. Save. Changes are live in 0.5–1.5 seconds, no restart needed after this point.

Use 64-bit VST2 DLLs only. VST3 will not load in Equalizer APO 1.4.2. Put DLLs in `C:\Program Files\VSTPlugins\` or `C:\Program Files\EqualizerAPO\VSTPlugins\`, not in Downloads — the Windows audio service can't read your user folder reliably.

## Discord settings — do this or it will fight the preset

Discord > User Settings > Voice & Video:

- **Input Device:** your microphone (same one you ticked in Configurator)
- **Input Volume:** 100%
- **Input Sensitivity:** turn OFF "Automatically determine input sensitivity", set slider low so it doesn't cut you off
- **Noise Suppression:** None / OFF
- **Echo Cancellation:** OFF
- **Automatic Gain Control:** OFF — Discord's AGC will turn you back down if you leave it on
- **Audio Subsystem:** Legacy (not Experimental — Experimental bypasses Equalizer APO on the mic)
- **Mic Test:** speak normally, then whisper, then shout. You should be loud on all three, with no crackle.

Also in Windows: Settings > Sound > your mic > Input volume 100%. In the old Sound control panel > Recording > your mic > Levels, set Microphone Boost to +20 to +30 dB if you see it.

## Test it

1. Discord Mic Test first
2. Then join a voice channel and ask a friend / use a second account: "Am I too loud, distorted, or just loud and clear?"
3. If crackling: lower Preamp to +12 dB first, keep everything else. Or switch to `Discord-Loud-Balanced.txt`.
4. If background noise / fan is now loud too: add RNNoise before ReaComp, or lower Preamp and raise LoudMax drive instead.

## Safety note

This is very loud by design. Don't use MAX with headphones as the output device — the `Device: Microphone` line prevents that, but double-check you didn't paste it into a headphone config. If your ears ring or friends say it hurts, turn it down. Loudness that hurts is not a better preset.

## Sources

- Equalizer APO 1.4.2, SourceForge, Jonas Thedering — https://sourceforge.net/projects/equalizerapo/files/
- Equalizer APO mic + Discord guide — https://equalizer-apo.app/guides/equalizer-apo-microphone/ and https://equalizer-apo.app/guides/equalizer-apo-discord/
- VST in Equalizer APO — https://equalizer-apo.app/guides/equalizer-apo-vst-plugins/
- ReaPlugs v2.36 — https://www.reaper.fm/reaplugs/
- LoudMax — https://loudmax.blogspot.com
