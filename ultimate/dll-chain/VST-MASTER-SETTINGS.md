# VST MASTER SETTINGS — All DLLs, all presets

Use 64-bit VST2 only. Add in Configuration Editor > + > Plugins > VST Plugin, in the order listed per preset.

## Downloads — official only

| DLL | File | Download |
|---|---|---|
| Equalizer APO | EqualizerAPO-x64-1.4.2.exe | https://sourceforge.net/projects/equalizerapo/files/ |
| ReaPlugs | reaplugs236_x64.exe | https://www.reaper.fm/reaplugs/ |
| LoudMax | LoudMax64.dll | https://loudmax.blogspot.com |
| TDR Nova | TDR Nova.dll | https://www.tokyodawn.net/tdr-nova/ |
| TDR Kotelnikov | TDR Kotelnikov.dll | https://www.tokyodawn.net/tdr-kotelnikov/ |
| OTT | OTT.dll | https://xferrecords.com/freeware |
| RNNoise | Noise Suppression DLL | werman / GitHub, 48 kHz only |

ReaPlugs includes: ReaFIR, ReaGate, ReaComp, ReaXcomp, ReaLimit, ReaEQ.
Install to C:\Program Files\VSTPlugins\

## Master chain order (all presets)

1. ReaFIR - Subtract, noise profile from silence
2. ReaGate - Threshold -40 to -50 dB per preset, Attack 5 ms, Release 120-150 ms
3. TDR Nova - HP 80 Hz, presence dynamic +2-3 dB at 3 kHz, de-esser 6500-7000 Hz 3:1-4:1
4. ReaComp - see table below
5. OTT - Depth per preset, Time 100%
6. ReaXcomp - 2:1 to 4:1, Threshold -24 dB
7. TDR Kotelnikov - only 02, Threshold -18 dB, Ratio 4:1, Makeup +4 dB (optional others)
8. LoudMax - Threshold per preset, Output -1.0 dB (02: -0.1 dB), Link ON, ISP ON
9. ReaLimit - Ceiling -1.0 dB (02: -0.1 dB), Brickwall ON

## ReaComp per preset

| Preset | Threshold | Ratio | Attack | Release | Makeup |
|---|---|---|---|---|---|
| 01 Clear Peak | -24 dB | 3:1 | 5 ms | 150 ms | +8 dB |
| 02 Max Loud | -36 dB | 8:1 | 1 ms | 80 ms | +15 dB |
| 03 Broadcast | -22 dB | 4:1 | 8 ms | 180 ms | +9 dB |
| 04 Gaming Shout | -28 dB | 6:1 | 1 ms | 100 ms | +12 dB |
| 05 Quiet Mic | -36 dB | 8:1 | 2 ms | 120 ms | +15 dB |
| 06 Deep Warm | -24 dB | 3:1 | 8 ms | 180 ms | +8 dB |
| 07 Crisp Studio | -20 dB | 2:1 | 10 ms | 200 ms | +6 dB |

Knee 6 dB, Pre-comp 5 ms, RMS 5 ms (01/03/06/07) or 1 ms (02/04/05), Detector Main L+R, Auto makeup OFF.

## OTT per preset

| Preset | Depth |
|---|---|
| 01 Clear Peak | 10% |
| 02 Max Loud | 30% |
| 03 Broadcast | OFF |
| 04 Gaming Shout | 15% |
| 05 Quiet Mic | 25% |
| 06 Deep Warm | OFF |
| 07 Crisp Studio | OFF |

If OTT VST2 is unavailable, skip it — do not use VST3 in Equalizer APO.

## LoudMax per preset

| Preset | Threshold | Output |
|---|---|---|
| 01 Clear Peak | -9 dB | -1.0 dB |
| 02 Max Loud | -18 dB | -0.1 dB |
| 03 Broadcast | -10 dB | -1.0 dB |
| 04 Gaming Shout | -12 dB | -1.0 dB |
| 05 Quiet Mic | -15 dB | -1.0 dB |
| 06 Deep Warm | -9 dB | -1.0 dB |
| 07 Crisp Studio | -8 dB | -1.0 dB |

Link ON, ISP ON for all.
