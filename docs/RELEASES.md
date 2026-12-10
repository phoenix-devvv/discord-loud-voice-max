# Releases — how versioning and GitHub releases work

This repo has never had a formal release. Presets were pushed straight to
`main` (v1 to v6, 36+ commits). This file defines releases from now on, so
users can download one tested zip instead of guessing which commit to use.

## Versioning

Releases use `vMAJOR.MINOR` (no patch number unless a release needs a fix).

| Version | What it means | Example |
|---|---|---|
| MAJOR bump | A new preset generation lands (a new `vN/` folder) | v5.0, v6.0 |
| MINOR bump | New presets added to Ultimate / community, new tools, new guides — no new generation | v5.1, v6.1 |
| PATCH (only if needed) | A fix to a released preset that does not change its loudness target | v6.0.1 — only if a released config had a syntax error |

### Release history (retroactive — these tags do not exist yet, create them)

| Tag | Contents | Status |
|---|---|---|
| v1.0 | v1 MAX + Balanced fallback | In repo, untagged |
| v2.0 | v2 MAX PLUS | In repo, untagged |
| v3.0 | v3 CLEAR PEAK + Ultimate Pack 01-07 | In repo, untagged |
| v4.0 | v4 ULTRA LOUD CLEAR + Ultimate 08 | In repo, untagged |
| v5.0 | v5 MAXIMUM LOUDNESS + Ultimate 09 + SWITCH-PRESET + guides | In repo, untagged |
| v5.1 | Community presets 01-06 + amplifiers / boosters / tools | In repo, untagged |
| v6.0 | v6 ADVANCED SMART (Preamp +20, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB, ~+52 dB) | In repo as `v6/`, test-v6.py passes, tag when uploaded |

Do NOT retag old commits just to fill history. Tag the next release from
`main` as it stands, and note in its release notes which earlier generations
it contains.

## What goes in a release

Every release ships the same two things:

1. **A preset zip** — named `discord-loud-voice-<tag>.zip`, containing:
   - `vN/` — the new generation's folder (config, VST settings, installer, test, README)
   - `ultimate/presets/` — all Ultimate presets 01-09 (so the zip works alone)
   - `QUICK-START.md`, `TROUBLESHOOTING.md`, `FAQ.md`, `CHANGELOG.md`
   - `SWITCH-PRESET.bat` / `.ps1`
   - `tools/preset-builder.html`, `tools/loudness-simulator.py`
   - `docs/SAFETY.md`
   - Do NOT include: `community/` presets without their `SOURCE.txt` files,
     any DLL / installer `.exe` (link to official pages instead), or a
     user's own `config.txt` backup.
2. **Release notes** — copied from `CHANGELOG.md` for that version, plus:
   - Perceived loudness and ceiling for the new preset
   - Test result: which `test-vN.py` passed, and its whisper / normal / shout gains
   - "Equalizer APO is already installed — do NOT reinstall it" if the release
     notes are read by existing users (the v5 installer already skips it)

## How to tag a release on GitHub (web UI, no git needed)

1. Open the repo > **Releases** (right sidebar) > **Draft a new release**.
2. **Choose a tag** > type `v6.0` > **Create new tag on publish**, target `main`.
3. **Release title:** `v6.0 — ADVANCED SMART` (same pattern as the preset README title).
4. **Description:** paste the CHANGELOG entry for that version + the test result.
5. **Attach the zip:** build it locally first (see below), drag it into the
   "Attach binaries" box.
6. Tick **Set as the latest release**. Publish.

CLI equivalent (only if you use git locally):

```
git tag -a v6.0 -m "v6.0 - ADVANCED SMART"
git push origin v6.0
```

Then create the release from the tag on the Releases page and attach the zip.

## Building the release zip (locally, before uploading)

From the repo root on Windows (PowerShell):

```powershell
Compress-Archive -Path v6, ultimate, QUICK-START.md, TROUBLESHOOTING.md, FAQ.md, CHANGELOG.md, SWITCH-PRESET.bat, SWITCH-PRESET.ps1, tools, docs/SAFETY.md -DestinationPath discord-loud-voice-v6.0.zip
```

From Linux / Mac:

```bash
zip -r discord-loud-voice-v6.0.zip v6 ultimate QUICK-START.md TROUBLESHOOTING.md FAQ.md CHANGELOG.md SWITCH-PRESET.bat SWITCH-PRESET.ps1 tools docs/SAFETY.md
```

Check the zip before attaching: unzip it to an empty folder and confirm
`v6/config-v6-ADVANCED.txt` opens and `tools/preset-builder.html` opens in
a browser offline.

## Release checklist (do all of these before publishing)

- [ ] New preset's `test-vN.py` passes (`python3 test-vN.py`, exit 0)
- [ ] `tools/loudness-simulator.py --preset vN` agrees with the test on gains and ceiling
- [ ] `CHANGELOG.md` has an entry for this version
- [ ] Root `README.md` preset table lists the new preset
- [ ] Installer skips Equalizer APO if already installed (never reinstall it)
- [ ] No DLLs, `.exe` installers, or license keys in the zip
- [ ] Community presets in the zip still have their `SOURCE.txt` files
- [ ] `docs/SAFETY.md` is in the zip
- [ ] Zip tested: unzipped fresh, config opens, builder page opens offline
- [ ] Tag created on `main`, release notes pasted, zip attached, set as latest
