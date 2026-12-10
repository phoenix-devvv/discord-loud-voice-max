# Sources — Open-Source Loud Presets & Tools

Searched 2026-12-10. All URLs below were returned by web search and are public.

## Preset sources (configs adapted in this folder)

| Source | URL | License / note | What was used |
|---|---|---|---|
| equalizer-apo.app — Microphone guide | https://equalizer-apo.app/guides/equalizer-apo-microphone/ | Public guide, checked against Equalizer APO 1.4.2, updated 1 Dec 2026 | Clean voice: HP 90 Hz x2, PK 300 Hz -2 dB, PK 3500 Hz +2 dB, Preamp -2 dB. Hum removal: Notch 50/100 Hz Q30, HP 70 Hz. Mic boost: start Preamp +6 dB, go up in steps. |
| equalizer-apo.app — Discord guide | https://equalizer-apo.app/guides/equalizer-apo-discord/ | Public guide, checked against Equalizer APO 1.4.2, updated 1 Dec 2026 | Dialogue clarity: HP 80 Hz, PK 250 Hz -2 dB, PK 3000 Hz +3 dB, HSC 10000 Hz -1 dB, Preamp -3 dB. |
| equalizer-apo.app — Config file reference | https://equalizer-apo.app/guides/equalizer-apo-config-file/ | Public guide | Preamp / Filter / Device / Include syntax used in all presets. |
| equalizer-apo.app — RNNoise guide | https://equalizer-apo.app/guides/equalizer-apo-noise-suppression/ | Public guide, checked against Equalizer APO 1.4.2, updated 1 Dec 2026 | RNNoise first, then HP 90 Hz, PK 300 Hz -2 dB, PK 3500 Hz +2 dB, Preamp +4 dB. VAD 85%, 48 kHz only. |
| Tom's Hardware forum — USB Headset Mic Very Low | https://forums.tomshardware.com/threads/usb-headset-mic-very-low.2137359/ | Public forum post | Mic boost example: Device: Microphone, Preamp +16 dB. User settled on +16 dB, more caused hiss. |
| GitHub Gist — Equalizer APO Configuration (dsebastien) | https://gist.github.com/dsebastien/80078388282e30e0cda0b32e6e0c215c | Public Gist | ReaEQ + ReaFIR VST chain on a Microphone device (NVIDIA RTX Voice). Not copied verbatim — listed here as a reference chain, because its ChunkData is device-specific. |

## Tool sources (the open-source tools that make loudness possible)

| Project | URL | License | What it does |
|---|---|---|---|
| Equalizer APO | https://sourceforge.net/projects/equalizerapo/ | GPLv2 | System-wide EQ for Windows, 1.4.2, 11.4 MB, unlimited filters, VST hosting. Engine for every preset in this repo. |
| Peace Equalizer | http://sourceforge.net/projects/peace-equalizer-apo-extension/ | GPLv2 | GUI for Equalizer APO, up to 31 sliders, presets (dance, rock, classic, bass boost), hotkeys, AutoEq interface. Download only from SourceForge — scam site warning on the project page. |
| Noise Suppression for Voice (RNNoise) | https://github.com/werman/noise-suppression-for-voice | GPL-3.0 | Real-time noise suppression VST2/VST3/LV2 based on Xiph RNNoise. 48 kHz only, VAD Threshold 85% default, 30 ms latency. Windows + Equalizer APO guide in its README. |
| AutoEq | https://github.com/jaakkopasanen/AutoEq | MIT | Automatic headphone EQ from frequency responses. 5,000+ models, autoeq.app web app, `pip install autoeq`. Use it for headphones, not for mic loudness. |
| FreeSeries | https://github.com/noxire-dev/freeseries | AGPL-3.0 | Free SteelSeries Sonar alternative: parametric EQ, Game/Media/Chat mixer, AutoEq headphone correction, RNNoise mic, virtual mic for Discord. |
| FxSound | https://www.fxsound.com/ (search: FxSound open source AGPL) | AGPL | Free open-source enhancer: 10-band EQ, presets, dynamic/volume boost. Beginners. |
| LinuxAPO | https://github.com/MiniSharkCraft/LinuxAPO | Open source (see repo) | Native Linux port of Equalizer APO, PipeWire, virtual mic, config-compatible (Preamp, Filter, Device, GraphicEQ). 0.9.0 beta. |
| LoudMax | https://loudmax.blogspot.com | Freeware (author's site) | Brickwall limiter VST2, used in v1-v5. v1.47, 667 KB zip. |
| ReaPlugs | https://www.reaper.fm/reaplugs/ | Freeware (REAPER) | ReaComp, ReaXcomp, ReaFIR, ReaGate, ReaLimit, ReaEQ VST2. Used in v1-v5. |
| TDR Nova / Kotelnikov | https://www.tokyodawn.net/tdr-nova/ | Freeware | Dynamic EQ / compressor. Used in v2-v5. |
| OTT | https://xferrecords.com/freeware | Freeware | Multiband upward/downward compressor. Used in v2-v5. |

## What I did NOT find

No large, maintained GitHub repo dedicated to "loud Discord mic presets" for Equalizer APO. Most loud-mic advice is in guides and forums, not in a preset collection. That is why this folder is a curated collection with attribution, not a mirror of another repo. If you know a good open-source preset repo, open an issue / PR with its URL and license and I will add it with attribution.
