# OBS Filters — the v3 Clear Peak chain, in OBS

This mirrors the repo's v3 CLEAR PEAK preset (`v3/`) inside OBS Studio,
for streaming / recording. It does NOT make Discord louder — OBS filters
only affect OBS sources. For Discord loudness, use Equalizer APO with the
v3 config. Use this file when you want the same voice in your stream /
recording as you have in Discord.

## Important differences from Equalizer APO

- OBS filters run per-source, in OBS only. Discord never sees them.
- OBS has no built-in parametric EQ filter and no OTT / LoudMax. The full
  mirror needs VST 2.x Plugin filters (ReaPlugs, OTT, LoudMax) — same DLLs
  as the Equalizer APO chain, loaded inside OBS instead.
- Two versions below: (A) OBS-native only, no VSTs — close to v3, 5 minutes
  to set up. (B) Full mirror with VSTs — exact v3, needs the DLLs installed.

## Setup first

1. OBS > Settings > Audio > Sample Rate: **48 kHz**. (RNNoise needs 48 kHz.)
2. Select your mic source > right-click > **Filters**.
3. Add filters in the order below, top to bottom. Order matters — same as v3.
4. Keep your mic source's volume fader at 0 dB. Do the gain in the filters,
   not on the fader, or you will clip twice.

## (A) OBS-native only — no VSTs

| # | Filter (OBS name) | Settings | Mirrors in v3 |
|---|---|---|---|
| 1 | Noise Suppression | Method: **RNNoise** | ReaFIR / RNNoise, Stage 0. Same RNNoise library, built into OBS. If RNNoise is missing (old OBS), use Speex, Suppression level -30 dB. |
| 2 | Noise Gate | Close Threshold: **-45 dB**, Open Threshold: **-38 dB**, Attack: 25 ms, Hold: 200 ms, Release: 150 ms | ReaGate, Stage 1, Threshold -45 dB. Silence in pauses. |
| 3 | Gain | **+8 dB** | v3 first Preamp, +8 dB before EQ. |
| 4 | Gain | **+4 dB** | v3 second Preamp, +4 dB after EQ. (Two Gain filters, one after the EQ step — if you skip version B's VST EQ, put this one right after the first Gain.) |
| 5 | Compressor | Ratio: **3:1**, Threshold: **-24 dB**, Attack: **5 ms**, Release: **150 ms**, Output Gain: **+8 dB** | ReaComp, Stage 3, 3:1, -24 dB, 5 ms, 150 ms, +8 dB makeup. Exact same numbers. |
| 6 | Limiter | Threshold: **-1.0 dB**, Release: 60 ms | LoudMax + ReaLimit, Stages 6-7, ceiling -1.0 dB. Nothing goes over -1.0 dB. |

Result: loud, clear, ~+25 dB perceived like v3, without the presence EQ
and OTT lift. If that is loud enough, stop here — this is the version most
people should use in OBS.

## (B) Full mirror — with VST 2.x Plugin filters

Do (A) first, then insert the VST filters in these positions. Use 64-bit
VST2 DLLs only — OBS's VST 2.x Plugin filter does not load VST3.

| # | Filter | Settings | Mirrors in v3 |
|---|---|---|---|
| 1 | Noise Suppression (RNNoise) | Method: RNNoise | Stage 0 |
| 2 | Noise Gate | Close -45 dB, Open -38 dB, Attack 25 ms, Hold 200 ms, Release 150 ms | Stage 1, ReaGate |
| 3 | Gain | +8 dB | First Preamp |
| 4 | VST 2.x Plugin — ReaEQ | Copy v3's 9 filters from `v3/config-v3-CLEAR-PEAK.txt`: HP 80 Hz x2, PK 120 Hz +2 dB, PK 300 Hz -2 dB, PK 1000 Hz +2 dB, PK 2500 Hz +4 dB, PK 4000 Hz +3 dB, PK 6500 Hz +2 dB, HSC 10000 Hz -1 dB | Stage 2, EQ |
| 5 | Gain | +4 dB | Second Preamp |
| 6 | VST 2.x Plugin — TDR Nova | HP 80 Hz, Bell 3000 Hz +2 dB dynamic (Threshold -24 dB, Ratio 2:1), Bell 6500 Hz de-esser (Threshold -21 dB, Ratio 4:1), High Shelf 10000 Hz -1 dB | Stage 2, TDR Nova |
| 7 | VST 2.x Plugin — ReaComp | Threshold -24 dB, Ratio 3:1, Knee 6 dB, Attack 5 ms, Release 150 ms, Makeup +8 dB | Stage 3, ReaComp |
| 8 | VST 2.x Plugin — OTT | Depth **10%**, Time 100%, Upward 100%, Downward 100% | Stage 4, OTT 10% only. Bypass if harsh. |
| 9 | VST 2.x Plugin — ReaXcomp | Threshold -24 dB per band, Ratio 2:1, Attack 10 ms, Release 150 ms, Makeup +2 dB per band | Stage 5, ReaXcomp |
| 10 | VST 2.x Plugin — LoudMax | Threshold **-9 dB**, Output **-1.0 dB**, Link ON, ISP ON | Stage 6, LoudMax |
| 11 | Limiter (OBS native) | Threshold **-1.0 dB**, Release 60 ms | Stage 7, ReaLimit ceiling -1.0 dB. Use OBS's Limiter here instead of a second VST — same ceiling, less CPU. |

## Test it in OBS

1. Speak normally, whisper, shout — watch the mic meter. Normal peaks
   should sit near -12 to -6 dBFS, never pinned at 0 dBFS.
2. Record 10 seconds, listen back: loud and clear, no crackle, no hiss.
3. If it crackles: OTT 10% -> bypass first, then LoudMax -9 dB -> -6 dB.
   Never raise the Limiter threshold above -1.0 dB.
4. If it is too quiet in the recording but fine in Discord: your OBS mic
   source volume is down, or you added the filters to the wrong source.
   Filters are per-source — check you opened Filters on the mic, not on
   the scene.

## If you want v4 / v5 loudness in OBS

Same layout, different numbers — copy them from `v4/` / `v5/` instead of
`v3/`: v4 is Compressor 5:1 -30 dB +12 dB makeup, OTT 40%, LoudMax -21 dB,
ceiling -0.5 dB; v5 is three compressors, OTT 50%, LoudMax -24 dB, ceiling
-0.3 dB. Read `docs/SAFETY.md` first — v5 in a stream is very loud for
headphone listeners, and OBS has no Discord-style volume protection for
your viewers.
