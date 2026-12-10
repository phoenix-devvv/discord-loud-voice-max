# Contributing — Discord Loud Voice

Thanks for helping make this repo louder, clearer, and easier to use. This file is the rulebook. If a contribution does not follow it, it will be asked to change before it is merged — not because the idea is bad, but because a loud-mic repo that breaks people's audio is worse than no contribution at all.

## What you can contribute

| Type | Examples | Where it goes |
|---|---|---|
| New preset | A new Equalizer APO voice preset, e.g. a soft-spoken / podcast / shouting preset | `ultimate/presets/NN-kebab-case/` (next free number) |
| New version | A v6 preset that is measurably different from v1–v5, not just +2 dB louder | `v6/` — only with maintainer agreement first, see below |
| Amplifier guide | A new amplifier or booster method, e.g. a new interface, a new VST, a new routing trick | `amplifiers/<kebab-case>.md` |
| Booster guide | A new gain / distance / staging method | `boosters/<kebab-case>.md` |
| Tool | A runnable Python tool, no dependencies beyond the standard library | `tools/<kebab-case>.py` + one row in `tools/README.md` |
| Community preset | An open-source preset found in a public guide, forum, or repo, with attribution | `community/NN-kebab-case/` — see `community/CONTRIBUTING-COMMUNITY.md` |
| Docs / guides | A new guide, a fix to an existing guide, a translation note | `docs/<kebab-case>.md` |
| Bug fix | A wrong dB value, a broken link, a typo in a config that would clip | The file it fixes, plus one line in `CHANGELOG.md` |

Do not contribute: a preset that is only a louder copy of v5 (v5 is already the physical maximum — see `v5/README-V5.md`), a preset with no test, a preset that removes the limiter, or any file that reinstalls Equalizer APO.

## Golden rules (all contributions)

1. **Do not move old files.** `v1` root files, `v2/`, `v3/`, `v4/`, `v5/`, `ultimate/`, `community/`, `amplifiers/`, `boosters/`, `tools/`, `docs/` stay where they are. Links, Discord messages, and pinned posts already point to them. New work is additive only.
2. **Do not reinstall Equalizer APO.** The user already has Equalizer APO 1.4.2 installed, and has explicitly asked not to reinstall it repeatedly. Any new installer must check first and skip if it is already present:
   - Equalizer APO: skip if `C:\Program Files\EqualizerAPO\Editor.exe` exists.
   - ReaPlugs: skip if `C:\Program Files\VSTPlugins\ReaPlugs\reacomp-standalone.dll` exists.
   - Never run an installer silently without telling the user what it is about to do, and never download from a mirror site — official pages only.
3. **No preset without a limiter.** Every voice preset must end in a brickwall limiter (LoudMax and/or ReaLimit) with its Output / Ceiling stated in the file. Digital audio clips at 0 dBFS. A preset without a limiter is a distortion preset, and it will be rejected.
4. **Attribution is mandatory for community work.** Every community preset keeps its `SOURCE.txt` with source URL + license. See `community/CONTRIBUTING-COMMUNITY.md`. Do not copy anyone's prose — short functional EQ settings (4–5 lines) with attribution only.
5. **Root README is the index only.** Details live in subfolder READMEs. If you add a file, add one link/row to the relevant folder README, not a full copy in the root README.

## Folder and file naming

- Folders: `NN-kebab-case` — two-digit number, then a kebab-case slug, all lowercase, hyphens only, no spaces, no underscores. Example: `10-soft-spoken`, `11-podcast-warm`.
- Numbers keep increasing and are never reused. Check the folder first: Ultimate presets are currently 01–09, community presets are currently 01–06. The next Ultimate preset is 10, the next community preset is 07. If two people pick the same number, the maintainer renumbers the later one.
- Files: `kebab-case.md` for guides, `config.txt` for the preset itself, `VST-SETTINGS.txt` for its DLL settings, `SOURCE.txt` for a community preset's attribution, `test-<name>.py` for its test.
- No loose config files in the repo root after v1. A preset is a folder, not a stray file.

## Required files — new preset (Ultimate / v6)

A new preset folder is not complete until it has all of these:

```
ultimate/presets/NN-kebab-case/
├── config.txt            # Required. Starts with Device: Microphone, ends with Device: all.
├── VST-SETTINGS.txt      # Required. Every VST in order, with exact knob values.
└── (test file lives in vN/ or tools/ — see Test requirement below)
```

And the preset must be listed in:

- `ultimate/README.md` — one row in the preset table (name, loudness, best for).
- `CHANGELOG.md` — one entry under a new version heading, with date.
- `SWITCH-PRESET.ps1` — one new entry in the `$presets` list, so users can switch to it in 10 seconds. Keep the numbering in the switcher in the same order as the preset table.

### `config.txt` — what must be in it

- A header comment: preset name, date, what makes it different from the nearest existing preset, loudness (perceived dB), clarity, distortion risk.
- `Device: Microphone` as the first non-comment line, `Device: all` as the last line, so the preset never boosts headphones/speakers.
- `Preamp:` lines with explicit dB values (e.g. `Preamp: 12 dB`, not `Preamp: +12` without a unit — Equalizer APO accepts both, but this repo uses the `12 dB` form).
- `Filter` lines with `Fc`, `Gain`, and `Q` where applicable.
- A commented VST chain in order, matching `VST-SETTINGS.txt` exactly (same plugin names, same order).
- A test section at the bottom: what to say in Discord Mic Test, and what to turn down first if it distorts (OTT first, then LoudMax Threshold, then Preamp — never raise LoudMax Output above its ceiling).

### `VST-SETTINGS.txt` — what must be in it

- Every VST stage in order, numbered, with Threshold, Ratio, Attack, Release, Makeup / Depth / Output as applicable.
- The LoudMax stage must state Threshold, Output, Link ON, ISP ON.
- The final ReaLimit stage must state Ceiling and Brickwall ON, with Ceiling equal to the LoudMax Output.
- A "Gain math" paragraph: add up Preamp + max EQ + each makeup + LoudMax drive, state the capped output, and state the perceived gain. Example from v5: `Preamp +24 + EQ max +8 + ReaComp-1 +14 + OTT ~+8 + ReaComp-2 +10 + ReaXcomp +6 + Kotelnikov +6 + ReaComp-3 +6 + LoudMax +24 = +106 dB drive, capped at -0.3 dB. Perceived: ~+58 dB.`
- A "If it distorts" paragraph with the exact first fix (OTT Depth down first).

### New version (`v6/`) — extra requirement

A new `vN/` folder is only justified if it is measurably different from v1–v5. Before starting one, open an issue / discussion stating:

- What is new (a new effect, a new chain order, a new use case — not just "louder", because v5 is already the physical maximum at -0.3 dB).
- The expected perceived gain and the test result you expect.
- Which existing preset it replaces or sits next to.

A `vN/` folder must contain: `config-vN-<NAME>.txt`, `VST-CHAIN-VN-SETTINGS.txt`, `README-VN.md`, `INSTALL-VN-<NAME>.ps1` + `.bat` (with the skip-if-installed check), and `test-vN.py` (passing). It must also be added as `ultimate/presets/NN-<name>/` with `config.txt` + `VST-SETTINGS.txt`, exactly as v4 and v5 were.

## Required files — new amplifier or booster guide

```
amplifiers/<kebab-case>.md    # or boosters/<kebab-case>.md
```

- A comparison table if it compares products/methods: name, gain, cost/license, best for, watch out.
- Every gain figure must have a source: a manufacturer spec, a linked guide, or a measurement you ran yourself and describe (mic, distance, meter). Do not state a price as a current fact — prices change; say "check the manufacturer's page" and, if you quote a price, date it.
- A "When do you need this?" section, and a "When do you NOT need this?" section. A booster that is recommended to everyone is recommended to no one.
- One row in `amplifiers/README.md` or `boosters/README.md`, and one line in `CHANGELOG.md`.

## Required files — new tool

```
tools/<kebab-case>.py
```

- Python 3, standard library only. No `pip install` step.
- Must run with `python3 <tool>.py` and print a clear result, with a self-test at the end that prints `PASS` or fails loudly (exit code non-zero on failure).
- One row in `tools/README.md`, one line in `CHANGELOG.md`.

## Required files — community preset

See `community/CONTRIBUTING-COMMUNITY.md` for the full rule. Short version: source URL + license are required, `SOURCE.txt` is required, no copyrighted prose copying, short functional EQ settings only.

## Test requirement (presets and tools — no exceptions)

1. Copy the nearest existing test — `v5/test-v5.py` for a preset, `tools/gain-calculator.py` for a tool — and change the numbers to match your new file. Do not write a test that always passes.
2. The test must check, at minimum:
   - Config syntax: every `Preamp:` line parses, total Preamp equals the value stated in the README, every `Filter` line has `Fc` and `Hz`, max EQ boost equals the value stated in the README.
   - `Device: Microphone` is present, `Device: all` is present.
   - LoudMax Threshold and Output / Ceiling are present and match `VST-SETTINGS.txt`.
   - Loudness simulation: whisper (-45 dBFS), normal (-30 dBFS), and shout (-12 dBFS) inputs are all capped at or below the stated ceiling, with no output above it.
3. Run it: `python3 test-<name>.py`. Paste the full output in your PR description. If it does not say `ALL TESTS PASSED` (or equivalent), do not submit.
4. A simulation is not a live mic test. State in the PR whether you also ran a Discord Mic Test, and what it sounded like (loud / clear / distorted / noisy / too quiet). If you did not run a live test, say so plainly — the preset can still be merged as untested-live, but it must be labelled that way in its README.

## How to submit (PR template checklist)

Open a pull request against `main` with this checklist filled in. Copy it into the PR description:

```markdown
## What this adds
<!-- One sentence: preset / guide / tool / fix, and where it lives. -->

## Checklist
- [ ] Folder named NN-kebab-case, number is the next free number, never reused
- [ ] config.txt starts with Device: Microphone, ends with Device: all
- [ ] VST-SETTINGS.txt lists every VST in order, with exact knob values
- [ ] LoudMax + ReaLimit ceiling stated and matching (Output = Ceiling)
- [ ] Test copied and updated, run with python3, output pasted below, PASS
- [ ] Discord Mic Test run (or stated as not run): whisper / normal / shout result
- [ ] Listed in the folder README table + CHANGELOG.md + SWITCH-PRESET.ps1 (presets only)
- [ ] SOURCE.txt with source URL + license (community presets only)
- [ ] No Equalizer APO reinstall: installer checks and skips if already installed
- [ ] No files moved, renamed, or deleted; old paths unchanged
- [ ] No copyrighted prose copied; no prices stated as current facts without a date

## Test output
<!-- Paste the full python3 test output here. -->

## Live test (if run)
<!-- Whisper / normal / shout: loud, clear, distorted, noisy, or too quiet? -->
```

## Review — what the maintainer checks

1. Does the test pass, and do its numbers match the README?
2. Does the preset end in a limiter at the stated ceiling, and is the ceiling at or below -0.3 dB?
3. Is it actually different from the nearest existing preset? If it is v5 with +2 dB Preamp, it will be rejected with a note to use v5 + mic distance instead (see `boosters/mic-distance-gain.md` — 60 cm to 15 cm is +12 dB free).
4. Is attribution complete for community work?
5. Did anything move, get renamed, or get deleted? If yes, the PR is asked to revert that part.

## Code of conduct (short)

Be practical, be honest about what you tested, and do not deafen people. If a preset hurts listeners' ears, say so and turn it down — loudness that hurts is not a better preset. Do not submit presets designed to harass, spam, or evade Discord moderation. The safe-use warning in `docs/DISCORD-SERVER-GUIDE.md` applies to contributors too.
