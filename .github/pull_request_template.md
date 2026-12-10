## What does this PR add / fix?

<!-- One or two sentences. Link any related issue: Fixes #123 -->

## Checklist

- [ ] Preset test passed: `python3 vN/test-vN.py` (or `python3 tools/preset-validator.py` for a config-only change)
- [ ] `python3 tools/run-all-tests.py` — RESULT: PASS (paste the summary line)
- [ ] New preset is one folder with `config.txt` + `VST-SETTINGS.txt` (or `SOURCE.txt` for a community preset) — see `docs/CONTRIBUTING.md`
- [ ] Preset number not reused (next Ultimate is 12, next community is 07)
- [ ] **No Equalizer APO reinstall:** no installer in this PR downloads or installs Equalizer APO unconditionally — new installers skip it if already installed
- [ ] Community preset (if any) keeps its `SOURCE.txt` with origin URL + licence — no copied guide prose, no copied VST ChunkData
- [ ] No existing files moved, renamed, or deleted (old paths stay for backward compatibility)
- [ ] Root README / CHANGELOG updated only if this adds a user-facing preset or tool

## Test output

<!-- Paste the PASS lines, e.g.:
test-v6.py: ALL TESTS PASSED
preset-validator.py: 11 PASS clean, 11 PASS with warnings, 0 FAIL
-->

## Screenshots / Mic Test (if a preset changed)

<!-- Discord Mic Test result: whisper / normal / shout — loud? clear? distorted? -->
