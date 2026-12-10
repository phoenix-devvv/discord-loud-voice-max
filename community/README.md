# Community / Open-Source Presets

Curated open-source loud / clean voice presets, adapted from public guides and projects. These are NOT our v1-v5 presets — they are starting points from the open-source community, kept here with attribution so you can try them in one place.

## What I found in the search (2026-12-10)

There is no big GitHub repo of "loud Discord mic presets". What exists openly is:
- Small public guide configs from equalizer-apo.app (clean voice, dialogue clarity, hum removal, mic boost)
- A public Gist with a ReaEQ + ReaFIR mic chain
- Open-source tools that make loudness possible: Equalizer APO, Peace, RNNoise, AutoEq, FreeSeries, FxSound

So this folder collects the useful public configs, adapted to our repo format (Device: Microphone ... Device: all), with source + license for each. Full source list in SOURCES.md.

## Presets in this folder

| # | Preset | Source | What it does | Loudness |
|---|---|---|---|---|
| 01 | Clean Voice | equalizer-apo.app — Microphone guide | HP 90 Hz x2, cut 300 Hz boom, +2 dB at 3.5 kHz presence | Gentle, clean — start here if v3 is too loud |
| 02 | Dialogue Clarity | equalizer-apo.app — Discord guide | HP 80 Hz, cut 250 Hz, +3 dB at 3 kHz, -1 dB shelf at 10 kHz | Clear speech for calls / films / podcasts |
| 03 | Mic Boost +16 dB | Tom's Hardware forum — USB headset mic fix | Device: Microphone, Preamp +16 dB only | Simple loud boost, no EQ — noisy if your room is noisy |
| 04 | RNNoise Noise-First | werman/noise-suppression-for-voice (GPL-3.0) + equalizer-apo.app RNNoise guide | RNNoise VST first (48 kHz only, VAD 85%), then clean voice EQ + Preamp +4 dB | Clean + loud, best if fan / keyboard noise is the problem |
| 05 | Hum Removal 50 Hz | equalizer-apo.app — Microphone guide | Notch 50 Hz Q30, Notch 100 Hz Q30, HP 70 Hz | Removes mains hum, most of the world |
| 06 | Hum Removal 60 Hz | equalizer-apo.app — Microphone guide | Notch 60 Hz Q30, Notch 120 Hz Q30, HP 70 Hz | Removes mains hum, Americas |

## How to use

1. Copy the preset's `config.txt` to `C:\Program Files\EqualizerAPO\config\config.txt` — or use `SWITCH-PRESET.bat` after adding them to its list (see below).
2. Configurator > Capture devices > tick your mic only.
3. For 04 RNNoise: mic must be set to **48000 Hz** in Sound > Recording > mic > Properties > Advanced. Add the RNNoise VST in the Editor first, VAD Threshold 85%.
4. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy.
5. Mic Test. If a community preset is too quiet, stack it with our presets: use 01 Clean Voice EQ, then add LoudMax from v3/v4/v5 after it.

## Open-source tools behind these presets

- **Equalizer APO 1.4.2** — GPLv2, Jonas Thedering, sourceforge.net/projects/equalizerapo — the engine all presets here run on.
- **Peace Equalizer** — GPLv2, Peter Verbeek, sourceforge.net/projects/peace-equalizer-apo-extension — GUI + built-in presets (dance, rock, classic, bass boost, etc.), hotkeys, per-device profiles.
- **RNNoise / Noise Suppression for Voice** — GPL-3.0, werman, github.com/werman/noise-suppression-for-voice — VST2, 48 kHz only, VAD 85%.
- **AutoEq** — MIT, Jaakko Pasanen, github.com/jaakkopasanen/AutoEq — 5,000+ headphone models, autoeq.app web app, use it to correct your headphones so you hear others clearly.
- **FreeSeries** — AGPL-3.0, noxire-dev, github.com/noxire-dev/freeseries — free SteelSeries Sonar alternative, parametric EQ, Game/Media/Chat mixer, AutoEq, RNNoise mic.
- **FxSound** — AGPL, open source — 10-band EQ, presets, dynamic boost, beginners.
- **LinuxAPO** — MiniSharkCraft, github.com/MiniSharkCraft/LinuxAPO — Linux port of Equalizer APO, PipeWire, virtual mic for Discord on Linux.

See SOURCES.md for full URLs, licenses, and what each project does.

## Attribution / license note

Each preset folder has a `SOURCE.txt` with its origin URL and license. The configs themselves are short functional EQ settings (4-5 lines) adapted from public guides — I did not copy any guide's prose. Do not remove the SOURCE.txt files. If a source project asks for removal, remove that preset.
