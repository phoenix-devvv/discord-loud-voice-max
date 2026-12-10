# Streaming & OBS Guide — using these presets in OBS Studio, Streamlabs, Zoom, and Teams

Equalizer APO processes your microphone at the Windows audio level, so OBS, Streamlabs, Zoom, and Teams all hear the same loud microphone. OBS also has its own filters. That is powerful, and it is also the easiest way to double your gain by accident and clip twice. This guide shows the two correct setups — pick one — and the one setup to avoid.

## The rule first: one main amplifier per app

Your microphone should be amplified in **one** place per app, not in every place at once:

- **Discord:** Equalizer APO preset (v3 / v4 / v5) is the main amplifier. Discord's own settings are off (Input 100%, AGC OFF, Noise Suppression OFF, Echo Cancellation OFF, Audio Subsystem Legacy).
- **OBS / Streamlabs:** either Equalizer APO preset **or** OBS filters — not both at full strength. See Setup A vs Setup B below.
- **Zoom / Teams:** Equalizer APO preset is the main amplifier. Zoom/Teams noise suppression should be off or on Low, because their suppression will fight the preset the same way Discord's does.

If you hear distortion in a stream but not in Discord, you almost certainly have gain in two places. Turn one of them down first — do not add a third.

## Setup A — Equalizer APO preset + OBS (recommended for streamers who already use Discord)

Use this if you already have v3, v4, or v5 working in Discord and want the same voice in your stream.

1. **Equalizer APO is already installed — do not reinstall it.** Check: Start menu > Configurator > Capture devices > your mic is ticked. If it is not, tick it and restart the PC once.
2. **Pick a preset for streaming.** Streaming is not Discord — your stream is recorded, and distortion in a recording cannot be undone. Recommended:
   - **Streaming (live, talking over game audio): v4 Ultra Loud Clear (~+48 dB)** — loud enough to sit over game audio, still clear.
   - **Recording (YouTube, podcast, VOD): v3 Clear Peak (~+25 dB)** — cleaner, easier to edit and normalise later. You can always raise the volume in editing; you cannot remove clipping.
   - **Discord only (not streaming): v4 / v5** — v5 Maximum (~+58 dB) is fine for live Discord, where nobody is recording you for later.
   - Do **not** use v5 for recording unless you have tested it and it does not distort on your mic. v5's OTT 50% and LoudMax -24 dB are the most squashed settings in the repo.
   - Switch with `SWITCH-PRESET.bat` (run as administrator, pick 4 for v3, 11 for v4, 12 for v5). No reinstall, no restart.
3. **OBS audio settings:**
   - Settings > Audio > Sample Rate: **48 kHz**. Mic/Auxiliary Audio: your microphone (the same mic Equalizer APO is ticked on). Do **not** select a Voicemeeter output here unless you are using Setup C below.
   - Settings > Audio > Channels: Stereo. Global Audio Devices: leave Desktop Audio as default, Mic/Auxiliary as your mic.
4. **OBS mic filters — keep them minimal:**
   - Right-click the mic source in Audio Mixer > Filters.
   - Add **Noise Suppression (RNNoise)** only if you do **not** already have RNNoise / ReaFIR in your Equalizer APO chain. If you already have it in Equalizer APO, do not add it again in OBS — two noise suppressors in series will cut your quiet words.
   - Add **Limiter** only as a safety net: Threshold **-3.0 dB**, Release 60 ms. This catches anything that slips past LoudMax. Do **not** add OBS Gain, OBS Compressor, or OBS Expander on top of a v4/v5 preset — the preset already has ReaComp, OTT, ReaXcomp, Kotelnikov, LoudMax, and ReaLimit. Adding OBS Compressor on top is double compression.
   - Do **not** add OBS Noise Gate if you already have ReaGate in the preset (v3/v4/v5 all have ReaGate -40 to -45 dB). Two gates will chop your word endings.
5. **Test before going live:** OBS > Start Recording (not streaming), speak normally, whisper, shout, laugh. Play it back. Check:
   - Normal speech peaks near **-6 dBFS** on the OBS mixer meter, never hitting 0 dBFS (red).
   - Whisper is audible, shout does not crackle.
   - Silence between sentences is quiet, not hissing.
   - If it crackles: OTT 50% → 30% first (v5), then LoudMax -24 dB → -21 dB. See `TROUBLESHOOTING.md`.

## Setup B — OBS filters only (no Equalizer APO on the mic)

Use this if you want OBS to be loud but Discord to stay normal, or if Equalizer APO cannot attach to your mic on your system.

1. **Untick the mic in Equalizer APO Configurator** (Capture devices), or use `SWITCH-PRESET.bat` to switch to v1 Balanced, and leave it there. Do not leave v5 on and add OBS filters — that is the double-gain trap.
2. **OBS mic filters, in this order** (top to bottom in the Filters window — OBS applies them top to bottom):
   1. **Noise Suppression — RNNoise** (Quality: High). Best for fan / keyboard noise.
   2. **Noise Gate** — Close Threshold **-40 dB**, Open Threshold **-30 dB**, Attack 25 ms, Hold 200 ms, Release 150 ms. Silence in pauses, no chopped words.
   3. **Gain** — **+6 dB** to start, then +3 dB at a time, testing each step. Do not start at +20 dB.
   4. **Compressor** — Ratio **3:1**, Threshold **-18 dB**, Attack 6 ms, Release 100 ms, Output Gain **+6 dB**. This is the OBS equivalent of ReaComp 3:1 in v3.
   5. **Limiter** — Threshold **-3.0 dB**, Release 60 ms. Safety net, same as above.
3. **Test the same way as Setup A.** If it distorts, turn down OBS Gain first, then Compressor Output Gain — never turn up the limiter to fix distortion.

### Setup A vs Setup B — which to pick?

| | Setup A: Equalizer APO + OBS | Setup B: OBS filters only |
|---|---|---|
| Discord voice | Loud (same preset) | Normal (no preset on mic) |
| Stream / recording voice | Loud, same as Discord | Loud, OBS-only |
| Setup effort | Already done if Discord works | 5 OBS filters to tune by hand |
| Risk | Double gain if you add OBS filters on top | Lower — OBS filters are visible in one place |
| Best for | Streamers who talk on Discord and stream at the same time | Streamers who want Discord quiet and OBS loud, or whose mic will not take Equalizer APO |

## Setup C — Voicemeeter Banana → OBS (one mic, many apps)

Use this if one microphone must feed Discord, OBS, Zoom, and a recording at the same time, with separate mixes. Full step-by-step is in `amplifiers/voicemeeter-setup.md` — the OBS part is summarised here:

1. Voicemeeter Banana: Hardware Input 1 = your mic, gain **+6 to +12 dB**, comp/gate on, output **B1 (Voicemeeter VAIO)** on.
2. Discord Input: **Voicemeeter VAIO** (not your physical mic).
3. OBS Settings > Audio > Mic/Auxiliary Audio: **Voicemeeter VAIO** (not your physical mic).
4. OBS filters: **none** on the mic source, except a Limiter at -3.0 dB as a safety net. Voicemeeter already did the gain, comp, and gate. Adding OBS Compressor on top is double compression.
5. Zoom / Teams Input: **Voicemeeter VAIO** as well. One mic, three apps, one gain stage.

Warning: if you select your physical mic in OBS **and** Voicemeeter VAIO in OBS, you will hear yourself twice (echo / doubled voice). Pick one input per app, never both.

## Discord vs OBS gain double-counting — the warning in full

This is the most common mistake in this repo, so it is stated plainly:

- Equalizer APO v5 adds ~+58 dB of perceived gain, capped at -0.3 dB.
- OBS Gain +10 dB on top of that does **not** make you +68 dB loud. It makes you clip, because v5 already pushed everything to the ceiling. The extra +10 dB has nowhere to go except into distortion.
- OBS Compressor Output Gain +6 dB on top of v5's three ReaComps (+30 dB makeup) is the same problem in a different place.
- The fix is always subtraction, not addition: turn down the **last** gain stage you added (OBS Gain, then OBS Compressor Output Gain, then OTT Depth in the preset), until the OBS meter peaks at -6 dBFS again.

A quick check: if your OBS mixer meter is pinned red on normal speech, you have double gain. Turn OBS Gain to 0 dB first. If it is still red, switch the preset down one step (v5 → v4 → v3) with `SWITCH-PRESET.bat`.

## Recommended presets per use

| Use | Recommended preset | Why | Avoid |
|---|---|---|---|
| Discord voice chat | v4 Ultra Loud Clear, or v5 Maximum | Live, no recording, loud wins | v1 Balanced (too quiet for Discord) |
| Streaming (live, over game audio) | v4 Ultra Loud Clear | Loud over game audio, still clear | v5 for long streams (fatiguing, most squashed) |
| Recording (YouTube, podcast, VOD) | v3 Clear Peak | Cleanest, easiest to edit / normalise later | v5 (clipping cannot be undone in editing) |
| Zoom / Teams meetings | v3 Clear Peak, or community 01 Clean Voice | Professional, clear, not tiring to listen to | v5 (too aggressive for a meeting) |
| Gaming shout / loud moments | Ultimate 04 Gaming Shout | Shouts do not clip | v2 Max Loud (most squashed, shouts distort first) |
| Quiet mic / far mic | Ultimate 05 Quiet Mic / Whisper, or v5 | Designed for quiet input | Community 03 Mic Boost +16 dB alone (no limiter, will clip on shouts) |

## Zoom / Teams — specific settings

- **Input:** your microphone (if using Equalizer APO directly) or Voicemeeter VAIO (if using Setup C). Never select "Same as System" if you have a choice — pick the device by name.
- **Zoom:** Settings > Audio > Microphone volume: 100%. Untick "Automatically adjust microphone volume". Noise suppression: **Low** (or Off if you have RNNoise in the preset). Echo cancellation: Off if you use headphones.
- **Teams:** Settings > Devices > Microphone: your mic / Voicemeeter VAIO. Noise suppression: **Low**. Teams' "High" suppression will cut your quiet words after a v5 preset has already compressed them.
- **Both:** test with a 30-second recorded meeting before an important call. Play it back. If your voice pumps (gets louder and quieter by itself), that is Zoom/Teams AGC fighting the preset — turn their auto-volume / AGC off.

## Streamlabs (Streamlabs Desktop / OBS fork)

Streamlabs Desktop is OBS with a different skin. Everything in Setup A and B applies, with two differences:

- Filters are under the mic source > gear icon > Filters, same order as OBS.
- Streamlabs has its own "Audio Monitoring" — set it to **Monitor Off** for the mic, or you will hear yourself delayed (echo). Monitor your game/desktop audio only, not your mic.

## Troubleshooting (streaming-specific)

- **Stream hears me, Discord does not (or vice versa):** you selected different inputs in the two apps. Check: Discord Input and OBS Mic/Auxiliary must be the **same** device (physical mic for Setup A/B, Voicemeeter VAIO for Setup C).
- **Echo / I hear myself twice:** you have two inputs for the same mic in OBS, or Monitoring is on in OBS/Streamlabs, or Discord's "Listen to this device" is on in Windows. Turn off all three, keep one input.
- **Stream is quiet but Discord is loud:** OBS has its own volume slider for the mic in the Audio Mixer — it is separate from Discord Input Volume. Raise the OBS mixer slider to 100% (0 dB), do not add OBS Gain first.
- **Stream audio is delayed vs video:** that is not a gain problem. OBS Settings > Audio > Sync Offset for the mic, in milliseconds. Start at 0, adjust in 50 ms steps. RNNoise adds a fixed 30 ms of latency — if you use RNNoise in Equalizer APO, your mic will be about 30 ms late in OBS; that is normal and usually not noticeable.
- **Crackle only in the recording, not live:** your recording bitrate / encoder is struggling, or your disk is slow. Lower the recording bitrate, or record to a different drive. It is not the preset if Discord sounds clean at the same time.
