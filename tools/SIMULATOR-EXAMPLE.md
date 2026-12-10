# Loudness Simulator — Example Output

Generated 2026-12-10 by running:

```
python3 loudness-simulator.py --all
```

Inputs: whisper -45 dBFS, normal -30 dBFS, shout -12 dBFS.
v4 and v5 rows reproduce the repo's own `test-v4.py` / `test-v5.py` exactly
(same raw, capped, and gain values). v3 has no test-*.py in the repo, so
its rows are this simulator's model only.

```
=== Discord Loud Voice - Loudness Simulator ===
Model: gain-staging estimate in dB, not real DSP.
Chain: Preamp -> EQ -> ReaComp-1 -> OTT -> ReaComp-2
       -> ReaXcomp+Kotelnikov -> ReaComp-3 (v5 only)
       -> LoudMax drive -> brickwall cap at ceiling.

--- v3 CLEAR PEAK | perceived ~+25 dB | ceiling -1.0 dB | distortion risk Low ---
input           in dBFS   raw dBFS   out dBFS       gain  result
whisper           -45.0      -10.0      -10.0      +35.0  under ceiling
normal            -30.0        1.8       -1.0      +29.0  LIMITED (no clip)
shout             -12.0       11.6       -1.0      +11.0  LIMITED (no clip)

--- v4 ULTRA LOUD CLEAR | perceived ~+48 dB | ceiling -0.5 dB | distortion risk Medium ---
input           in dBFS   raw dBFS   out dBFS       gain  result
whisper           -45.0       24.3       -0.5      +44.5  LIMITED (no clip)
normal            -30.0       27.8       -0.5      +29.5  LIMITED (no clip)
shout             -12.0       41.0       -0.5      +11.5  LIMITED (no clip)

--- v5 MAXIMUM LOUDNESS | perceived ~+58 dB | ceiling -0.3 dB | distortion risk High ---
input           in dBFS   raw dBFS   out dBFS       gain  result
whisper           -45.0       34.4       -0.3      +44.7  LIMITED (no clip)
normal            -30.0       40.7       -0.3      +29.7  LIMITED (no clip)
shout             -12.0       56.0       -0.3      +11.7  LIMITED (no clip)

--- v6 (parsed from config-v6-ADVANCED.txt) | perceived not measured | ceiling -0.4 dB | distortion risk Unknown - v6 not yet measured ---
input           in dBFS   raw dBFS   out dBFS       gain  result
whisper           -45.0       34.2       -0.4      +44.6  LIMITED (no clip)
normal            -30.0       37.0       -0.4      +29.6  LIMITED (no clip)
shout             -12.0       50.0       -0.4      +11.6  LIMITED (no clip)

Notes:
- Every output is capped at its preset ceiling, so in this model
  nothing clips digitally. Whisper gains the most; shouts gain
  the least, because the limiter holds them at the ceiling.
- If a preset crackles on your real mic, lower OTT first, then
  raise the LoudMax threshold (e.g. -24 dB -> -21 dB).
  Never raise LoudMax Output above the ceiling.
```

## How to read this

- **v3 whisper stays under the ceiling (-10.0 dB out).** That is expected:
  v3 is the gentle preset (Preamp +12, OTT 10%, LoudMax -9 dB). A whisper
  does not have enough level to reach the limiter. Normal speech and shouts
  do reach it, and are capped at -1.0 dB.
- **v4 / v5 / v6 push everything to the ceiling.** Even a whisper ends up
  at -0.5 / -0.3 / -0.4 dB. That is why they sound so loud — and why they
  also amplify fan and keyboard noise. Noise reduction first, always.
- **Whisper gains the most (+44 to +45 dB), shouts the least (+11 dB).**
  The limiter holds shouts at the ceiling, so their gain is small. This is
  correct behaviour, not a bug: the point is that quiet and loud both end
  up at the same ceiling.
- **v6 row is provisional.** v6 was detected at `../v6/config-v6-ADVANCED.txt`
  (Preamp +20 total, LoudMax -22 dB, ceiling -0.4 dB — parsed from the file).
  Its compressor / OTT stages were NOT parsed; the simulator reused the v5
  chain shape as a placeholder and marked perceived gain "not measured".
  Do not quote v6 numbers as measured until a test-v6.py run confirms them.

## Try it yourself

```
python3 loudness-simulator.py --preset v4
python3 loudness-simulator.py --preset v5 --levels -45 -30 -12
python3 loudness-simulator.py --levels -50 -20
python3 loudness-simulator.py --list
```

This is a gain-staging estimate in dB, not real DSP. The only real test is
Discord Mic Test on your own mic.
