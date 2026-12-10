# Microphone Boosters — how loudness actually works

A "booster" is not one thing. It is four different operations, and they stack:

1. **Distance** — move the mic closer. Free, cleanest, +6 dB per halving.
2. **Gain** — amplify the signal. Hardware, Windows, or Equalizer APO Preamp. Amplifies noise too.
3. **Compression** — narrow the dynamic range, so quiet words get pulled up. ReaComp makeup, OTT upward.
4. **Limiting** — push everything to the ceiling. LoudMax / ReaLimit. This is what makes v5 maximum.

## Files in this folder

| File | What it covers |
|---|---|
| `mic-distance-gain.md` | Inverse square law: 60 cm -> 30 cm = +6 dB, 60 cm -> 15 cm = +12 dB, 60 cm -> 7.5 cm = +18 dB. Free gain, no distortion. |
| `gain-staging.md` | The correct order for every gain stage, with targets (-6 dBFS peaks, -0.3 dB ceiling), and what to turn down first when it distorts. |

## Rule of thumb

If you are 60 cm from your mic, you are leaving +12 dB on the table. Move to 15 cm before buying a booster or turning up a preset. Distance is the only booster that raises your voice without raising the room.
