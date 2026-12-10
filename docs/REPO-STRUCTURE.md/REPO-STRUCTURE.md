# Repo Structure — organised for scalability

This repo started as one preset, then grew to v1-v5, 9 Ultimate presets, 6 community presets, and now amplifiers / boosters / tools. This file is the map, so new presets, amplifiers, and tools have a home and do not break old links.

## Current layout (2026-12-10, 29 commits before this change)

```
discord-loud-voice-max/
├── README.md                    # Main index, preset table v1-v5
├── QUICK-START.md               # 5-minute setup
├── TROUBLESHOOTING.md           # No effect, distortion, noise, VST won't load
├── FAQ.md                       # Which preset, louder than v5, ban risk, uninstall
├── CHANGELOG.md                 # v1-v5 + useful additions + community
├── LICENSE                      # MIT
├── SWITCH-PRESET.bat / .ps1     # Switch any preset 1-12 in 10 sec, no reinstall
├── INSTALL-LOUD-VOICE.bat/.ps1 # v1 installer (legacy, kept for compatibility)
├── config.txt                   # v1 MAX preset (root, legacy path)
├── Discord-Loud-Balanced.txt    # v1 Balanced fallback
├── VST-CHAIN-SETTINGS.txt       # v1 VST settings
│
├── v2/                          # v2 MAX PLUS, ~+40 dB
├── v3/                          # v3 CLEAR PEAK, ~+25 dB (also ultimate/01)
├── v4/                          # v4 ULTRA LOUD CLEAR, ~+48 dB (also ultimate/08)
├── v5/                          # v5 MAXIMUM LOUDNESS, ~+58 dB (also ultimate/09)
│   └── config-*.txt, VST-*.txt, INSTALL-*.ps1/.bat, test-*.py, README-*.md
│
├── ultimate/                    # Ultimate Pack, 9 presets
│   ├── README.md, PRESET-GUIDE.md, INSTALL-ULTIMATE.ps1/.bat
│   ├── dll-chain/VST-MASTER-SETTINGS.md
│   └── presets/01-clear-peak ... 09-maximum-loudness/
│       └── config.txt, VST-SETTINGS.txt
│
├── community/                   # Open-source presets, with attribution
│   ├── README.md, SOURCES.md
│   └── 01-clean-voice ... 06-hum-removal-60hz/
│       └── config.txt, SOURCE.txt
│
├── amplifiers/                  # NEW — amplifiers & mic boosters
│   ├── README.md
│   ├── software-amplifiers.md  # Equalizer APO, Peace, Voicemeeter, FxSound, etc.
│   ├── hardware-boosters.md    # Cloudlifter, FetHead, Dynamite, interfaces
│   └── windows-mic-boost.md    # Windows Levels, Microphone Boost, 48 kHz
│
├── boosters/                    # NEW — how loudness actually works
│   ├── README.md
│   ├── mic-distance-gain.md    # Inverse square law, 60 cm -> 15 cm = +12 dB
│   └── gain-staging.md         # Order: hardware -> Windows -> APO -> compressor -> limiter
│
├── tools/                       # NEW — runnable tools
│   ├── README.md
│   └── gain-calculator.py      # python3 gain-calculator.py — distance + gain math
│
└── docs/
    └── REPO-STRUCTURE.md       # This file
```

## Rules for adding new things (scalability)

1. **Do not move old files.** v1 root files, v2/, v3/, v4/, v5/, ultimate/, community/ stay where they are — links, Discord messages, and YouTube descriptions already point to them. New presets go in `presets/` (future) or `ultimate/presets/NN-name/` with the next number.
2. **One preset = one folder, two files minimum.** `config.txt` + `VST-SETTINGS.txt` (or `SOURCE.txt` for community presets). No loose configs in root after v1.
3. **Every preset gets a test.** Copy `v5/test-v5.py`, change the numbers, run `python3 test-*.py`. It must pass before upload.
4. **No reinstalls in new installers.** Check if Equalizer APO / ReaPlugs already exist, skip if present. The user already has Equalizer APO installed — do NOT repeatedly install it.
5. **New amplifier / booster = new file in amplifiers/ or boosters/, + one line in its README.md index + one line in CHANGELOG.md.**
6. **Attribution for community work.** Every community preset keeps its `SOURCE.txt` with URL + license. Do not remove it.
7. **Naming:** folders `NN-kebab-case`, files `kebab-case.md` / `config.txt`. Preset numbers keep increasing, never reuse a number.
8. **Root README is the index only.** Details live in the subfolder READMEs. Root README links to them, it does not duplicate them.

## Future moves (not done yet, to avoid breaking links)

- Move v2-v5 into `presets/v2/` etc. with GitHub redirects / a note in the old folders — only when the repo gets a proper release tag.
- Add `presets/` as the canonical home for all new presets from v6 onward.
- Add GitHub Actions to run `test-v*.py` on every push (needs a workflow file, not yet added).
