# Changelog

## v7 — 2026-12-10 — STREAMER LOW-LATENCY
- New preset v7 / 11 Streamer Low-Latency: 1x ReaComp (Attack 1 ms, Release 80 ms, +9 dB makeup), OTT 15% only, NO multiband stage, light Kotelnikov glue 2:1 +3 dB, LoudMax -18 dB / -0.6 dB, Preamp +16 dB, EQ +6 dB, 9 filters. ~+42 dB perceived, low CPU, low latency.
- Built for streaming on OBS + Discord at the same time, on one PC, for hours. 8 VSTs instead of 10.
- Test: test-v7.py passed, all outputs capped at -0.6 dB, no clip in simulation. Preset validator: v7 passes clean (Preamp +16 dB, 9 filters, max EQ +6 dB, ceiling -0.60 dB).
- SWITCH-PRESET.ps1/.bat: options 13 (v6) and 14 (v7) added; option 4 FIXED — it pointed to v3\config-v3-CLEAR-PEAK.txt, which does not exist on GitHub, and now points to ultimate\presets\01-clear-peak\config.txt (same v3 Clear Peak preset). Switcher now 1-14, auto-backup and option 0 restore unchanged.
- GitHub: v7/ + ultimate/presets/11-streamer-low-latency/ to be uploaded (not yet uploaded at time of writing).

## v6 — 2026-12-10 — ADVANCED SMART
- New preset v6 / 10 Advanced Smart: 2x ReaComp (+20 dB makeup), OTT 35%, LoudMax -22 dB / -0.4 dB, Preamp +20 dB, EQ +7 dB, detector HP 200 Hz (sidechain-aware), no ReaComp-3. ~+52 dB perceived — 6 dB below v5 by design, 4 dB above v4, less squashed.
- New: tools/preset-validator.py (22 configs checked: 11 PASS clean, 11 PASS with warnings, 0 FAIL), tools/VALIDATION-REPORT.md, tools/ADVANCED-TOOLS.md, .github/workflows/test-presets.yml (CI runs all preset tests on every push), docs/CHANGELOG-V6.md.
- Test: test-v6.py passed, all outputs capped at -0.4 dB, no clip in simulation.
- GitHub: v6/ commits 39309fe, 3404af0, 25ad039, 3d73046, a66d225, afdc8f1.

## v5 — 2026-12-10 — MAXIMUM LOUDNESS
- New preset v5 / 09 Maximum Loudness: 3x ReaComp (+30 dB makeup), OTT 50%, LoudMax -24 dB / -0.3 dB, Preamp +24 dB, EQ +8 dB, exciter +4 dB at 8 kHz. ~+58 dB perceived, physical maximum.
- New: ReaComp-3 maximizer stage, harmonic exciter.
- Installer now skips Equalizer APO if already installed, skips ReaPlugs if already installed.
- Test: test-v5.py passed, all outputs capped at -0.3 dB, no clip in simulation.
- GitHub: v5/ commits 268a85a5, 7fc8c4b, 9547fb1.

## v4 — 2026-12-10 — ULTRA LOUD CLEAR
- New preset v4 / 08 Ultra Loud Clear: 2x ReaComp (+20 dB makeup), OTT 40%, LoudMax -21 dB / -0.5 dB, Preamp +18 dB, EQ +7 dB. ~+48 dB perceived.
- Test: test-v4.py passed, all outputs capped at -0.5 dB.
- GitHub: v4/ commits 119dfdc, ed86f42, 753d91d. DLL downloads tested: ReaPlugs 1.1 MB, LoudMax 667 KB, TDR Nova 17.5 MB, OTT 8.0 MB, all OK.

## Ultimate Pack — 2026-12-10
- 7 presets organised: 01 Clear Peak, 02 Max Loud, 03 Broadcast Radio, 04 Gaming Shout, 05 Quiet Mic / Whisper, 06 Deep Warm Bass, 07 Crisp Studio Air.
- Menu installer 1-7, VST master settings, preset guide.
- GitHub: ultimate/ 10 commits, 19 files verified.

## v3 — 2026-12-10 — CLEAR PEAK
- Recommended daily preset: Preamp +12 dB, ReaComp 3:1 +8 dB, OTT 10%, LoudMax -9 dB / -1.0 dB, ReaGate -45 dB, de-esser. ~+25 dB, clear.
- Reused as Ultimate 01 Clear Peak.

## v2 — 2026-12-10 — MAX PLUS
- Preamp +24 dB, ReaComp 8:1 +15 dB, OTT 30%, LoudMax -18 dB / -0.1 dB, ReaLimit -0.1 dB. ~+40 dB, most squashed.
- GitHub: v2/ commits b6e5b42, fa3eb56.

## v1 — 2026-12-10 — MAX
- Initial preset: Preamp +18 dB, peak EQ +6 dB at 2.5 kHz, ReaComp + ReaXcomp + LoudMax -0.3 dB. ~+30 dB.
- GitHub: repo created, commit ac56215, 6 files.

## Useful additions — 2026-12-10
- SWITCH-PRESET.ps1/.bat — switch any preset 1-12 in 10 seconds, no reinstall, auto-backup.
- QUICK-START.md — 5-minute setup.
- TROUBLESHOOTING.md — no effect, distortion, noise, esses, VST load failures.
- FAQ.md — which preset, can I go louder than v5, ban risk, Mac/Linux, uninstall.
- CHANGELOG.md — this file.
- LICENSE — MIT.
- Root README updated with full preset index and comparison table.
