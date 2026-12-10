# Contributing a Community Preset — how to suggest a new open-source preset

This file is for **community presets only** — presets found in a public guide, forum, repo, or Gist, that you want to add to `community/`. For our own presets (v6, Ultimate presets), see `docs/CONTRIBUTING.md`. For the full source list of what is already in `community/`, see `community/SOURCES.md`.

## What counts as a community preset

A community preset is a preset you **did not invent** — you found it in public, it is useful, and it can be shared legally with attribution. Examples that count:

- A mic EQ from a public guide (e.g. equalizer-apo.app microphone / Discord / RNNoise guides).
- A mic boost example from a public forum post (e.g. Tom's Hardware, Reddit r/audio, Discord support threads that are public).
- A config from a public GitHub repo or Gist with an open-source license (MIT, GPL, Apache, CC0, etc.).
- A preset from an open-source tool's own docs or examples (e.g. RNNoise, AutoEq, FreeSeries, Peace).

Examples that do **not** count, and will be rejected:

- A preset from a paid course, a paywalled article, a private Discord server, or a YouTube video with no written config and no license. "I saw it in a video" is not a source.
- A preset copied from another preset pack that does not state a license. If the source does not say it can be shared, assume it cannot.
- A preset you invented yourself. That is not a community preset — submit it as an Ultimate preset under `docs/CONTRIBUTING.md` instead.
- A preset that is just our v3/v4/v5 with different numbers and a different name. That is a duplicate, not a community find.

## Before you suggest — the 3 checks

Do these three checks before opening a PR or issue. If any answer is "no" or "I don't know", do not submit yet.

1. **Is there a public source URL I can link to?** The URL must be a page anyone can open without signing in, that shows the preset config or describes it. A Discord message link that requires joining a server does not count.
2. **Is there a license, or is it a public guide / forum post that is clearly meant to be shared?** Acceptable: an open-source license (MIT, GPL-2.0/3.0, AGPL, Apache-2.0, CC0, CC-BY), or a public guide / forum post whose author published the config for others to use. Not acceptable: "all rights reserved" with no sharing permission, a preset pack sold commercially, or a config with no author and no license.
3. **Is it different from what is already in `community/`?** Check `community/README.md` — the current presets are 01 Clean Voice, 02 Dialogue Clarity, 03 Mic Boost +16 dB, 04 RNNoise Noise-First, 05 Hum Removal 50 Hz, 06 Hum Removal 60 Hz. If your find is the same EQ with the same numbers, it is a duplicate. If it is the same idea with different numbers for a different use (e.g. a 50 Hz hum preset for a different region, a dialogue preset for a different mic type), say what is different in your PR.

## Required files — a community preset suggestion

A community preset folder is not complete until it has all of these:

```
community/NN-kebab-case/
├── config.txt     # Required. Adapted to this repo's format (see below).
└── SOURCE.txt     # Required. Source URL + license, in the format below.
```

And it must be listed in:

- `community/README.md` — one row in the preset table (number, name, source, what it does, loudness).
- `community/SOURCES.md` — one row in the preset sources table (source, URL, license/note, what was used).
- `CHANGELOG.md` — one line under the current version heading.

### `config.txt` — how to adapt it

- Start from the source config, and adapt it to this repo's format only:
  - Add `Device: Microphone` as the first non-comment line, `Device: all` as the last line.
  - Add a header comment with the preset name, the source URL, and what it is for.
  - Keep the source's EQ / Preamp values unchanged unless you state why you changed them (e.g. "source had no Device line, added it" — that is an adaptation, not a change to the EQ).
  - If the source config has VST Plugin lines with `ChunkData` (device-specific binary data), do **not** copy the ChunkData — it will not work on another PC. Instead, comment the VST line out and write the plugin name + settings in plain text, as in `community/04-rnnoise-noise-first/config.txt`.
- Do **not** copy the source's prose (explanations, stories, screenshots, or long descriptions). Short functional EQ settings (4–5 lines: Preamp, Filter, Device) with attribution are the limit. If the source config is longer than ~15 lines, summarise what it does in the header comment and link to the source for the full text, instead of copying it all.
- Test it the same way as any preset: copy it to `C:\Program Files\EqualizerAPO\config\config.txt`, Configurator > Capture devices > tick your mic, Discord Mic Test (whisper / normal / shout). State in your PR whether you live-tested it. A community preset that was not live-tested can still be merged, but it must be labelled "not live-tested" in its header comment and in `community/README.md`.

### `SOURCE.txt` — exact format

Copy this template and fill it in. Do not leave any field blank — if you do not know the license, write `License: Unknown — see PR discussion` and do not submit until the maintainer confirms it is shareable.

```
Source: <author / project / guide name>
URL: <full public URL, anyone can open without signing in>
License: <e.g. MIT / GPL-3.0 / GPLv2 / CC-BY / Public guide — published for others to use>
What was used: <one line — e.g. "Clean voice EQ: HP 90 Hz x2, PK 300 Hz -2 dB, PK 3500 Hz +2 dB, Preamp -2 dB.">
Adapted: <one line — e.g. "Added Device: Microphone wrapper. Original EQ values unchanged.">
Date found: <YYYY-MM-DD>
Found by: <your GitHub username, or "anonymous" if you prefer>
```

Example (from `community/01-clean-voice/SOURCE.txt`):

```
Source: equalizer-apo.app — Equalizer APO Microphone guide
URL: https://equalizer-apo.app/guides/equalizer-apo-microphone/
License: Public guide — published for others to use
What was used: Clean voice EQ: HP 90 Hz x2, PK 300 Hz -2 dB, PK 3500 Hz +2 dB, Preamp -2 dB.
Adapted: Added Device: Microphone wrapper. Original EQ values unchanged.
```

## How to suggest — PR or issue?

- **You have the files ready:** open a pull request against `main`, with the folder, the `community/README.md` row, the `community/SOURCES.md` row, and the `CHANGELOG.md` line. Use the checklist below.
- **You found a source but have not adapted it yet:** open an issue titled `Community preset suggestion: <name>`, with the source URL, license, and one line on why it is useful and different from 01–06. Someone else can adapt it. Do not open an issue with only a URL and no explanation — it will be closed as incomplete.

## PR template checklist (community preset)

Copy this into your PR description:

```markdown
## What this adds
<!-- Community preset NN-kebab-case, source, what it does, why it is different from 01-06. -->

## Source
- URL: <!-- full public URL -->
- License: <!-- MIT / GPL / CC-BY / public guide, etc. -->
- Author / project: <!-- who published it -->

## Checklist
- [ ] Folder named NN-kebab-case, number is the next free number (next is 07), never reused
- [ ] config.txt starts with Device: Microphone, ends with Device: all
- [ ] SOURCE.txt filled in completely, in the format in CONTRIBUTING-COMMUNITY.md
- [ ] Listed in community/README.md table + community/SOURCES.md table + CHANGELOG.md
- [ ] No copyrighted prose copied — short functional EQ settings only, with attribution
- [ ] No VST ChunkData copied — VST lines are commented out with plain-text settings, if any
- [ ] No files moved, renamed, or deleted; old paths unchanged
- [ ] Live test run (or stated as not run): whisper / normal / shout result

## Live test (if run)
<!-- Whisper / normal / shout: loud, clear, distorted, noisy, or too quiet? -->
```

## What happens after you submit

1. The maintainer checks the source URL opens, the license allows sharing with attribution, and the preset is different from 01–06.
2. The maintainer checks `config.txt` parses (Preamp / Filter lines, Device lines) and does not remove the limiter if it is a loud preset (community presets that are gentle EQ-only, like 01/02, do not need a limiter — but a community preset that adds +16 dB Preamp with no limiter will be asked to add a limiter note or be labelled "no limiter, use with LoudMax").
3. If the source asks for removal, or the license does not allow sharing, the preset is removed — even after merging. That is why `SOURCE.txt` is kept: so removal is one folder delete, not a repo rewrite.
4. If your suggestion is a duplicate, a paid preset, or has no usable source, it will be closed with a note saying why, and what would make it acceptable (e.g. "find the author's public post with a license, or submit it as your own Ultimate preset instead").

## A note on licenses (short, practical)

- **MIT / Apache-2.0 / CC0 / CC-BY:** shareable with attribution. Keep the attribution in `SOURCE.txt` and, if the license requires it, keep the original copyright notice in `SOURCE.txt` too.
- **GPL-2.0 / GPL-3.0 / AGPL-3.0:** shareable with attribution, and any adaptation must stay under the same license. Our repo is MIT, so a GPL community preset lives in `community/` with its own `SOURCE.txt` stating GPL — it does not change the license of v1–v5. Do not relicense a GPL preset as MIT.
- **Public guide / forum post, no license stated:** shareable only if the author published the config for others to use (e.g. "here is my config, try it"). Link to the post, name the author, and do not copy their prose. If the author later asks for removal, remove it.
- **Unknown license:** do not submit. Find the license first, or pick a different source.
