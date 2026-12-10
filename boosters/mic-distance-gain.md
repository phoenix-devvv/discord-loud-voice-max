# Mic Distance Gain — the free booster

Sound from your mouth follows the inverse square law: halve the distance, voice arrives about 6 dB louder. The room noise stays roughly the same wherever the mic is near you, so your voice stands further above the room.

## Table — voice level vs 60 cm

| Mouth to mic | Voice vs 60 cm | Gain you can remove | What happens |
|---|---|---|---|
| 60 cm (arm's length, mic behind keyboard) | 0 dB | none | Fans, keys, reverb clearly audible |
| 30 cm | about +6 dB | about 6 dB | Room noticeably further back |
| 15 cm (a hand span, mic on arm) | about +12 dB | about 12 dB | Voice in front, room underneath it |
| 7.5 cm | about +18 dB | about 18 dB | Very close, proximity bass on directional mics |
| 3.75 cm (headset) | about +24 dB | about 24 dB | Headset level, most room rejection |

Formula: change (dB) = 20 x log10(old distance / new distance). Halving = +6.02 dB.

Sources: 60 cm to 15 cm = +12 dB, halve distance = +6 dB — tunedmic.com distance guide. 15 cm to 30 cm = -6 dB, 60 cm to 15 cm = +12 dB — valooptimise.com distance guide.

## How to use it

1. Put the mic on an arm, 15 cm from your mouth, slightly off to the side so breath does not hit it directly.
2. Use a pop filter if you get plosives ("p" / "b" pops).
3. Now turn your preset DOWN by 12 dB (or switch from v5 to v3) — you will be just as loud, but cleaner, because the room dropped 12 dB with it.
4. Do not go closer than 7.5 cm on a directional mic unless you want heavy bass (proximity effect). For most Discord use, 15 cm is the sweet spot.

## What distance cannot fix

- A bad mic, a broken cable, or clipping at the interface. Fix those first.
- A room with loud fan / AC right next to the mic. Move the mic, or use RNNoise (community/04).
