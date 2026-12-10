# Gain Staging — the correct order

Gain staging means: add gain in small steps, in the right order, checking the meter at each step. If you add +24 dB in one place, you get noise + distortion. If you add +6 dB in four places, you get loud + clean.

## The order (do not reorder)

| Stage | Tool | Target | If it distorts, turn this down first |
|---|---|---|---|
| 1. Distance | Mic arm, 15 cm | Voice 12 dB louder than at 60 cm, room down | Move mic, do not add gain |
| 2. Hardware | Interface knob, or Cloudlifter / FetHead / DM-1 (+25 to +28 dB) | Normal speech peaks near -12 dBFS at the interface | Interface gain knob down |
| 3. Windows | Levels, Microphone 100%, Boost +10 dB, then +20 dB if needed | Peaks near -9 dBFS | Boost +20 dB -> +10 dB |
| 4. Noise first | ReaFIR / RNNoise (48 kHz, VAD 85%) | Fan / keys gone, voice intact | VAD 85% -> 80%, or bypass if it cuts words |
| 5. EQ | Equalizer APO filters, +8 dB max at 2.5 kHz | Presence up, mud / rumble down | EQ boost down 2 dB |
| 6. Preamp | Equalizer APO Preamp +12 to +24 dB | Peaks near -6 dBFS | Preamp down 2 dB |
| 7. Compressor 1 | ReaComp, makeup +8 to +14 dB | Quiet words pulled up, peaks controlled | Makeup down, ratio down |
| 8. OTT | OTT Depth 10% (v3) to 50% (v5) | Upward compression, quiet parts louder | OTT Depth down first — this is the #1 distortion fix in v4/v5 |
| 9. Compressor 2/3 | ReaComp-2 / ReaComp-3, makeup +6 to +10 dB | Glue, maximizer | Makeup down |
| 10. Limiter | LoudMax Threshold -9 dB (v3) to -24 dB (v5), Output -1.0 to -0.3 dB, ISP ON | Peaks capped at ceiling, no clip | Threshold up 3 dB (-24 -> -21 dB). Never raise Output above ceiling. |
| 11. Final limiter | ReaLimit, ceiling = LoudMax Output | Second brickwall, safety net | Do not remove this |

## Targets to remember

- Normal speech peaks: **-6 dBFS** in Voicemeeter / Discord meter, below 0 dBFS clipping.
- Limiter ceiling: **-0.3 dB** (v5), **-0.5 dB** (v4), **-1.0 dB** (v3). 0 dBFS is the physical maximum.
- If you are clipping at stage 3, stages 7-11 cannot fix it — they will only make clipped audio louder. Fix the early stage.

## When it distorts, in order

1. OTT Depth down (50% -> 30%, 40% -> 25%)
2. LoudMax Threshold up 3 dB (-24 -> -21 dB)
3. First Preamp down 2 dB
4. Compressor makeup down
5. Switch to a lower preset (v5 -> v4 -> v3) with SWITCH-PRESET.bat

Do NOT raise LoudMax Output, do NOT remove the limiter, do NOT add another preamp on top.
