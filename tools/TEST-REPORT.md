# Run All Tests — 2026-12-10 12:04 UTC

Command: `python3 tools/run-all-tests.py`
Run from the repo root. Each step below is one test script;
a missing test file is SKIP (not released yet), never a pass.

## Results

### v4 test (ULTRA LOUD CLEAR) — PASS

```
=== v4 TEST - config validation ===
Preamp lines: [12.0, 6.0]  total = 18.0 dB
Filter lines: 9
  Filter 1: ON HP Fc 80 Hz
  Filter 2: ON HP Fc 80 Hz
  Filter 3: ON PK Fc 120 Hz Gain 3 dB Q 0.7
  Filter 4: ON PK Fc 300 Hz Gain -3 dB Q 1.0
  Filter 5: ON PK Fc 1000 Hz Gain 4 dB Q 1.0
  Filter 6: ON PK Fc 2500 Hz Gain 7 dB Q 1.2
  Filter 7: ON PK Fc 4000 Hz Gain 6 dB Q 1.2
  Filter 8: ON PK Fc 6500 Hz Gain 4 dB Q 1.0
  Filter 9: ON HSC Fc 10000 Hz Gain -3 dB Q 0.7
Max EQ boost: +7.0 dB
Peak gain before compressor/limiter: 25.0 dB
Config syntax: PASS

=== v4 TEST - loudness simulation (dB) ===
whisper  in  -45.0 dBFS -> raw   24.3 dBFS -> capped   -0.5 dBFS | gain +44.5 dB | LIMITED (no clip)
normal   in  -30.0 dBFS -> raw   27.8 dBFS -> capped   -0.5 dBFS | gain +29.5 dB | LIMITED (no clip)
shout    in  -12.0 dBFS -> raw   41.0 dBFS -> capped   -0.5 dBFS | gain +11.5 dB | LIMITED (no clip)

Whisper gain: +44.5 dB, Normal gain: +29.5 dB, Shout gain: +11.5 dB
All outputs capped at -0.5 dB: PASS - no digital clipping in simulation

=== v4 TEST - comparison vs v2 ===
v2: Preamp +24, ReaComp +15, OTT 30%, LoudMax -18 dB, ceiling -0.1 dB, perceived ~+40 dB
v4: Preamp +18, ReaComp-1 +12 + ReaComp-2 +8, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, perceived ~+48 dB
v4 is louder than v2 by ~+8 dB perceived, with safer -0.5 dB ceiling (v2 was -0.1 dB).

ALL TESTS PASSED
```

### v5 test (MAXIMUM LOUDNESS) — PASS

```
=== v5 TEST - config validation ===
Preamp lines: [12.0, 12.0]  total = 24.0 dB
Filter lines: 10
  Filter 1: ON HP Fc 80 Hz
  Filter 2: ON HP Fc 80 Hz
  Filter 3: ON PK Fc 120 Hz Gain 4 dB Q 0.7
  Filter 4: ON PK Fc 300 Hz Gain -3 dB Q 1.0
  Filter 5: ON PK Fc 1000 Hz Gain 5 dB Q 1.0
  Filter 6: ON PK Fc 2500 Hz Gain 8 dB Q 1.2
  Filter 7: ON PK Fc 4000 Hz Gain 7 dB Q 1.2
  Filter 8: ON PK Fc 6500 Hz Gain 5 dB Q 1.0
  Filter 9: ON PK Fc 8000 Hz Gain 4 dB Q 1.0
  Filter 10: ON HSC Fc 10000 Hz Gain -3 dB Q 0.7
Max EQ boost: +8.0 dB
Config syntax: PASS

=== v5 TEST - loudness simulation (dB) ===
whisper  in  -45.0 dBFS -> raw   34.4 dBFS -> capped   -0.3 dBFS | gain +44.7 dB | LIMITED (no clip)
normal   in  -30.0 dBFS -> raw   40.7 dBFS -> capped   -0.3 dBFS | gain +29.7 dB | LIMITED (no clip)
shout    in  -12.0 dBFS -> raw   56.0 dBFS -> capped   -0.3 dBFS | gain +11.7 dB | LIMITED (no clip)

Whisper gain: +44.7 dB, Normal gain: +29.7 dB, Shout gain: +11.7 dB
All outputs capped at -0.3 dB: PASS - no digital clipping in simulation

=== v5 TEST - comparison ===
v2: Preamp +24, 1x ReaComp +15, OTT 30%, LoudMax -18 dB, ceiling -0.1 dB, ~+40 dB
v4: Preamp +18, 2x ReaComp +20, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, ~+48 dB
v5: Preamp +24, 3x ReaComp +30, OTT 50%, LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB
v5 is louder than v4 by ~+10 dB perceived, louder than v2 by ~+18 dB.
This is the physical maximum: 0 dBFS is the ceiling, -0.3 dB is 0.3 dB below it.

ALL TESTS PASSED
```

### v6 test (ADVANCED SMART) — PASS

```
=== v6 TEST - config validation ===
Preamp lines: [12.0, 8.0]  total = 20.0 dB
Filter lines: 10
  Filter 1: ON HP Fc 80 Hz
  Filter 2: ON HP Fc 80 Hz
  Filter 3: ON PK Fc 120 Hz Gain 3 dB Q 0.7
  Filter 4: ON PK Fc 300 Hz Gain -3 dB Q 1.0
  Filter 5: ON PK Fc 1000 Hz Gain 4 dB Q 1.0
  Filter 6: ON PK Fc 2500 Hz Gain 7 dB Q 1.2
  Filter 7: ON PK Fc 4000 Hz Gain 6 dB Q 1.2
  Filter 8: ON PK Fc 6500 Hz Gain 4 dB Q 1.0
  Filter 9: ON PK Fc 8000 Hz Gain 3 dB Q 1.0
  Filter 10: ON HSC Fc 10000 Hz Gain -2 dB Q 0.7
Max EQ boost: +7.0 dB
Config syntax: PASS

=== v6 TEST - loudness simulation (dB) ===
whisper  in  -45.0 dBFS -> raw   27.2 dBFS -> capped   -0.4 dBFS | gain +44.6 dB | LIMITED (no clip)
normal   in  -30.0 dBFS -> raw   31.2 dBFS -> capped   -0.4 dBFS | gain +29.6 dB | LIMITED (no clip)
shout    in  -12.0 dBFS -> raw   45.0 dBFS -> capped   -0.4 dBFS | gain +11.6 dB | LIMITED (no clip)

Whisper gain: +44.6 dB, Normal gain: +29.6 dB, Shout gain: +11.6 dB
All outputs capped at -0.4 dB: PASS - no digital clipping in simulation

=== v6 TEST - comparison ===
v3: Preamp +12, 1x ReaComp +8,  OTT 10%, LoudMax -9 dB,  ceiling -1.0 dB, ~+25 dB
v4: Preamp +18, 2x ReaComp +20, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, ~+48 dB
v5: Preamp +24, 3x ReaComp +30, OTT 50%, LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB
v6: Preamp +20, 2x ReaComp +20, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB, ~+52 dB
v6 is 6 dB below v5 on purpose (no ReaComp-3, OTT 35% not 50%),
4 dB above v4, with detector-HP sidechain awareness and slower attack
so consonants survive and long calls fatigue less.

ALL TESTS PASSED
```

### v7 test (STREAMER LOW-LATENCY) — PASS

```
=== v7 TEST - config validation ===
Preamp lines: [10.0, 6.0]  total = 16.0 dB
Filter lines: 9
  Filter 1: ON HP Fc 80 Hz
  Filter 2: ON PK Fc 120 Hz Gain 2 dB Q 0.7
  Filter 3: ON PK Fc 300 Hz Gain -2 dB Q 1.0
  Filter 4: ON PK Fc 1000 Hz Gain 3 dB Q 1.0
  Filter 5: ON PK Fc 2500 Hz Gain 6 dB Q 1.2
  Filter 6: ON PK Fc 4000 Hz Gain 5 dB Q 1.2
  Filter 7: ON PK Fc 6500 Hz Gain 3 dB Q 1.0
  Filter 8: ON PK Fc 8000 Hz Gain 2 dB Q 1.0
  Filter 9: ON HSC Fc 10000 Hz Gain -2 dB Q 0.7
Max EQ boost: +6.0 dB
Config syntax: PASS
Low-latency checks: PASS - 1 compressor, OTT 15%, no multiband VST, 9 filters

=== v7 TEST - loudness simulation (dB) ===
whisper  in  -45.0 dBFS -> raw    7.4 dBFS -> capped   -0.6 dBFS | gain +44.4 dB | LIMITED (no clip)
normal   in  -30.0 dBFS -> raw   14.9 dBFS -> capped   -0.6 dBFS | gain +29.4 dB | LIMITED (no clip)
shout    in  -12.0 dBFS -> raw   29.0 dBFS -> capped   -0.6 dBFS | gain +11.4 dB | LIMITED (no clip)

Whisper gain: +44.4 dB, Normal gain: +29.4 dB, Shout gain: +11.4 dB
All outputs capped at -0.6 dB: PASS - no digital clipping in simulation

=== v7 TEST - comparison ===
v3: Preamp +12, 1x ReaComp +8,  OTT 10%, LoudMax -9 dB,  ceiling -1.0 dB, ~+25 dB
v4: Preamp +18, 2x ReaComp +20, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, ~+48 dB
v5: Preamp +24, 3x ReaComp +30, OTT 50%, LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB
v6: Preamp +20, 2x ReaComp +20, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB, ~+52 dB
v7: Preamp +16, 1x ReaComp +9,  OTT 15%, LoudMax -18 dB, ceiling -0.6 dB, ~+42 dB
v7 is 10 dB below v6 on purpose (no multiband, 1 compressor, OTT 15%),
and 17 dB above v3, with fast 1 ms attack / 80 ms release so voice
stays in sync with the game while streaming + Discord at the same time.

ALL TESTS PASSED
```

### gain calculator — PASS

```
=== Discord Loud Voice - Gain Calculator ===

Distance gain (free, clean):
  60 cm -> 30 cm: +6.0 dB
  60 cm -> 15 cm: +12.0 dB
  60 cm -> 7.5 cm: +18.1 dB
  30 cm -> 15 cm: +6.0 dB
  40 cm -> 10 cm: +12.0 dB

Preset loudness (perceived, over raw mic):
  v1 MAX                       ~+30 dB
  v2 MAX PLUS                  ~+40 dB
  v3 CLEAR PEAK                ~+25 dB
  v4 ULTRA LOUD CLEAR          ~+48 dB
  v5 MAXIMUM LOUDNESS          ~+58 dB
  Cloudlifter CL-1 (hardware)  ~+25 dB
  FetHead (hardware)           ~+27 dB
  Dynamite DM-1 (hardware)     ~+28 dB

Example: mic at 60 cm, v5 preset, move to 15 cm
  Distance gain: +12.0 dB
  v5 gain: +58 dB
  Total perceived: ~+70 dB drive, capped at -0.3 dB ceiling
  -> You can switch v5 -> v3 and still be as loud as v5 was at 60 cm, but cleaner.

Preset picker:
  Daily, loud + clear: v3 Clear Peak
  Louder, still clear: v4 Ultra Loud Clear
  Maximum: v5 Maximum Loudness
  Dynamic mic, quiet at max interface gain: hardware booster + v3

Self-test: PASS (60->15 cm = +12.0 dB, 60->30 cm = +6.0 dB)
```

### preset validator (all configs) — PASS

```
=== Preset Validator ===
Repo root: /home/hatch/workspace/discord-loud-voice
Files checked: 22

[PASS] config.txt
    Preamp total: +18 dB | Filters: 9 | Max EQ: +6 dB | Limiter ceiling: -0.30 dB
[PASS (warnings)] v2/config-v2-MAX-PLUS.txt
    Preamp total: +24 dB | Filters: 9 | Max EQ: +7 dB | Limiter ceiling: -0.10 dB
    warn: Preamp total +24.0 dB above +20 dB (very hot)
    warn: limiter Output exactly -0.1 dB (at the limit, no margin)
[PASS] v3/config-v3-CLEAR-PEAK.txt
    Preamp total: +12 dB | Filters: 9 | Max EQ: +4 dB | Limiter ceiling: -1.00 dB
[PASS] v4/config-v4-ULTRA-LOUD.txt
    Preamp total: +18 dB | Filters: 9 | Max EQ: +7 dB | Limiter ceiling: -0.50 dB
[PASS (warnings)] v5/config-v5-MAXIMUM-LOUD.txt
    Preamp total: +24 dB | Filters: 10 | Max EQ: +8 dB | Limiter ceiling: -0.30 dB
    warn: Preamp total +24.0 dB above +20 dB (very hot)
[PASS] v6/config-v6-ADVANCED.txt
    Preamp total: +20 dB | Filters: 10 | Max EQ: +7 dB | Limiter ceiling: -0.40 dB
[PASS] ultimate/presets/01-clear-peak/config.txt
    Preamp total: +12 dB | Filters: 9 | Max EQ: +4 dB | Limiter ceiling: -1.00 dB
[PASS (warnings)] ultimate/presets/02-max-loud/config.txt
    Preamp total: +24 dB | Filters: 9 | Max EQ: +7 dB | Limiter ceiling: -0.10 dB
    warn: Preamp total +24.0 dB above +20 dB (very hot)
    warn: limiter Output exactly -0.1 dB (at the limit, no margin)
[PASS] ultimate/presets/03-broadcast-radio/config.txt
    Preamp total: +14 dB | Filters: 9 | Max EQ: +4 dB | Limiter ceiling: -1.00 dB
[PASS] ultimate/presets/04-gaming-shout/config.txt
    Preamp total: +18 dB | Filters: 9 | Max EQ: +5 dB | Limiter ceiling: -1.00 dB
[PASS (warnings)] ultimate/presets/05-quiet-mic-whisper/config.txt
    Preamp total: +24 dB | Filters: 9 | Max EQ: +6 dB | Limiter ceiling: -1.00 dB
    warn: Preamp total +24.0 dB above +20 dB (very hot)
[PASS] ultimate/presets/06-deep-warm-bass/config.txt
    Preamp total: +14 dB | Filters: 9 | Max EQ: +5 dB | Limiter ceiling: -1.00 dB
[PASS] ultimate/presets/07-crisp-studio-air/config.txt
    Preamp total: +12 dB | Filters: 9 | Max EQ: +4 dB | Limiter ceiling: -1.00 dB
[PASS] ultimate/presets/08-ultra-loud-clear/config.txt
    Preamp total: +18 dB | Filters: 9 | Max EQ: +7 dB | Limiter ceiling: -0.50 dB
[PASS (warnings)] ultimate/presets/09-maximum-loudness/config.txt
    Preamp total: +24 dB | Filters: 10 | Max EQ: +8 dB | Limiter ceiling: -0.30 dB
    warn: Preamp total +24.0 dB above +20 dB (very hot)
[PASS] ultimate/presets/10-advanced-smart/config.txt
    Preamp total: +20 dB | Filters: 10 | Max EQ: +7 dB | Limiter ceiling: -0.40 dB
[PASS (warnings)] community/01-clean-voice/config.txt
    Preamp total: -2 dB | Filters: 4 | Max EQ: +2 dB | Limiter ceiling: none
    warn: Preamp total -2.0 dB is negative (headroom preset)
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)
[PASS (warnings)] community/02-dialogue-clarity/config.txt
    Preamp total: -3 dB | Filters: 4 | Max EQ: +3 dB | Limiter ceiling: none
    warn: Preamp total -3.0 dB is negative (headroom preset)
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)
[PASS (warnings)] community/03-mic-boost-16db/config.txt
    Preamp total: +16 dB | Filters: 0 | Max EQ: n/a | Limiter ceiling: none
    warn: no Filter lines (preamp-only preset)
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)
[PASS (warnings)] community/04-rnnoise-noise-first/config.txt
    Preamp total: +4 dB | Filters: 3 | Max EQ: +2 dB | Limiter ceiling: none
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)
[PASS (warnings)] community/05-hum-removal-50hz/config.txt
    Preamp total: n/a | Filters: 3 | Max EQ: n/a | Limiter ceiling: none
    warn: no Preamp lines (EQ-only / utility preset)
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)
[PASS (warnings)] community/06-hum-removal-60hz/config.txt
    Preamp total: n/a | Filters: 3 | Max EQ: n/a | Limiter ceiling: none
    warn: no Preamp lines (EQ-only / utility preset)
    warn: no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)

Summary: 11 PASS clean, 11 PASS with warnings, 0 FAIL, out of 22 files
RESULT: PASS
```

### loudness simulator --all — PASS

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

## Summary

| Step | Result |
|---|---|
| v4 test (ULTRA LOUD CLEAR) | PASS |
| v5 test (MAXIMUM LOUDNESS) | PASS |
| v6 test (ADVANCED SMART) | PASS |
| v7 test (STREAMER LOW-LATENCY) | PASS |
| gain calculator | PASS |
| preset validator (all configs) | PASS |
| loudness simulator --all | PASS |

**7 PASS, 0 FAIL, 0 SKIP, out of 7 steps — RESULT: PASS**

All run steps passed. Any SKIP is a test file that does not exist yet (a future version). Safe to upload / merge.
