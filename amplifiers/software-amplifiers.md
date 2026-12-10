# Software Amplifiers — comparison

All free unless noted. All Windows unless noted. Use only one main amplifier at a time for the same mic — stacking two software preamps at +20 dB each is just distortion.

| Amplifier | Gain / what it does | Cost / license | Best for | Watch out |
|---|---|---|---|---|
| **Equalizer APO** | Preamp +6 to +24 dB in `config.txt`, unlimited filters, VST hosting. System-wide. | Free, GPLv2 | Direct system-level preamp, reusable configs. This repo's presets run on it. | Text config, must tick mic in Configurator Capture devices. |
| **Peace Equalizer** | GUI for Equalizer APO, Pre Amplifying slider, presets (dance, rock, classic, bass boost), hotkeys. | Free, GPLv2 | Easier control of Equalizer APO, per-device profiles. | Install Equalizer APO first. Download only from SourceForge. |
| **Voicemeeter Banana** | Virtual mixer. Hardware Input 1 gain +6 to +12 dB, built-in comp / gate / EQ / limiter, virtual outputs. | Free, donationware, VB-Audio | One mic for Discord + OBS + Zoom at once, separate mixes. | Steep setup. Set interface gain first, Windows 80-100, then +6 to +12 dB in Hardware Input 1. Peaks near -6 dBFS, never over 0 dBFS. Disable exclusive mode while troubleshooting. |
| **FxSound** | 10-band EQ, presets, dynamic / volume boost. | Free, AGPL (open source) | Beginners, laptop speakers, quick boost. | Less control than Equalizer APO. |
| **NVIDIA Broadcast** | AI noise removal + room echo removal, not a preamp. | Free, NVIDIA, needs RTX GPU | Fan / keyboard noise, not loudness. | Not open source, needs RTX card. Use it BEFORE gain, not instead of it. |
| **OBS Studio** | Filters per source: Gain, Compressor, Limiter, Noise Suppression. | Free, open source | Recording / streaming only — does NOT make Discord louder, OBS only. | Do not use OBS gain + Equalizer APO gain together at max, or you will clip twice. |
| **FreeSeries** | Parametric EQ, Game/Media/Chat mixer, AutoEq, RNNoise mic, virtual mic. | Free, AGPL-3.0 | SteelSeries Sonar alternative, all-in-one. | No release build yet (2026), build from source. |
| **RNNoise / Noise Suppression for Voice** | Noise suppression VST, not a gain amp. VAD 85%, 48 kHz only, 30 ms latency. | Free, GPL-3.0 | Clean first, then gain. Best when noise is the limit. | 48 kHz only. Do NOT use other sample rates. |

Sources: Voicemeeter gain +6 to +12 dB, Windows 80-100, peaks -6 dBFS — laptopjudge.com Voicemeeter Banana guide. Equalizer APO / Peace / FxSound licenses — see community/SOURCES.md.

## How to combine them (do this, in order)

1. Windows Mic Boost: start +10 dB, test, then +20 dB only if needed. See `windows-mic-boost.md`.
2. Equalizer APO: our v3/v4/v5 preset. This is your main amplifier.
3. Voicemeeter: only if you need routing to multiple apps. Put Equalizer APO on the mic, Voicemeeter AFTER it, gain +6 dB max in Voicemeeter — do not add +24 dB in both.
4. Discord: Input 100%, AGC OFF. Discord's AGC will undo your amplifier if left on.
