# Changelog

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
