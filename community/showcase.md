# Showcase — share your Mic Test results

Built 2026-12-10. This repo is better when members share what actually
worked for them — same preset, different mic, different room, different
result. Use this page to post your setup so the next person with your mic
does not have to guess.

How to contribute a showcase entry: copy the template below, fill it in,
and open a GitHub issue or pull request adding your row to the table.
See `community/CONTRIBUTING-COMMUNITY.md` for the contribution rules.
Do not post anyone else's results, and do not post audio that identifies
someone without their permission.

## What to measure before you post

Do a Discord Mic Test (Voice & Video > Mic Test) and a friend check.
"Friends say I'm loud and clear" is a valid result — you do not need a
measurement mic. If you do measure, say how: Windows Sound level meter,
OBS meter, Audacity recording, or a phone dB app (least accurate, say so).

Measure two numbers if you can:

- **Before:** your mic with no preset (Equalizer APO off — untick the mic
  in Configurator, or `SWITCH-PRESET.bat` > 0 to restore backup, then
  Mic Test). Note the rough level: "quiet, friends turn me up" is fine.
- **After:** the same test with the preset on. Note the rough level:
  "loud and clear at normal speaking volume" is fine.

Do not invent precise dB numbers you did not measure. "About +25 dB
louder" is only honest if you measured it. The preset's *simulated*
gain (v3 ~+25 dB, v4 ~+48 dB, v5 ~+58 dB — from `test-v4.py` /
`test-v5.py` / `test-v6.py`, which are gain-staging simulations, not
live mic recordings) is not your measured result.

## Template — copy this

```markdown
### Your name / Discord handle
- **Preset:** v3 Clear Peak (or v4 / v5 / Ultimate 03, etc.)
- **Mic:** (model, USB or XLR + interface)
- **Distance:** (cm from mouth, e.g. 15 cm)
- **Windows:** mic input __%, Microphone Boost __ dB, sample rate __ kHz
- **Equalizer APO:** Configurator capture ticked? LFX/GFX on? (Windows 11 24H2+)
- **Discord:** Input Volume __%, AGC OFF / ON, Noise Suppression OFF / ON,
  Audio Subsystem Legacy / Experimental
- **Room:** (quiet bedroom / fan on / keyboard clicks / street noise)
- **Before:** (what friends heard with no preset)
- **After:** (what friends heard with the preset)
- **Problems found:** (crackle on shouts? esses pierce? noise between words?)
- **Fix that worked:** (e.g. OTT 50% → 30%, gate −40 dB, moved mic to 15 cm)
- **Would you recommend this preset for this mic?** Yes / No, and one line why
```

## Showcase table — add your row

| Member | Preset | Mic | Distance | Before → After | Verdict |
|---|---|---|---|---|---|
| _Example 1 — see below_ | v3 Clear Peak | USB mic | 15 cm | Quiet → loud and clear | Recommended |
| _Example 2 — see below_ | v4 Ultra Loud Clear | XLR dynamic | 15 cm | Quiet → very loud, clear | Recommended, with a warning |
| _Example 3 — see below_ | v5 Maximum Loudness | USB mic | 15 cm | Very quiet → loud, some hiss | Only for short bursts |

## Example entries — FICTIONAL, clearly labelled as examples

These three entries are **made-up examples** to show the format. They are
not real members and not measured results. Their preset numbers are real
(v3 ~+25 dB, v4 ~+48 dB, v5 ~+58 dB, from the repo's own test scripts),
but the mics, rooms, and verdicts below are illustrative only. Do not
quote them as evidence that a preset works on your mic — post your own
entry instead.

### Example 1 — "Maya" (fictional example)

- **Preset:** v3 Clear Peak (SWITCH-PRESET 4)
- **Mic:** HyperX QuadCast, USB
- **Distance:** 15 cm, pop filter on, boom arm
- **Windows:** mic input 100%, Microphone Boost 0 dB, 48 kHz
- **Equalizer APO:** Configurator capture ticked, LFX/GFX on (Windows 11 24H2)
- **Discord:** Input Volume 100%, AGC OFF, Noise Suppression OFF, Legacy
- **Room:** quiet bedroom, fan off
- **Before:** friends said "you're quiet, turn your mic up"
- **After:** friends said "loud and clear, normal volume now"
- **Problems found:** none
- **Fix that worked:** none needed — distance + v3 was enough
- **Would you recommend this preset for this mic?** Yes — v3 is the
  daily preset for a USB mic in a quiet room.

### Example 2 — "Dev" (fictional example)

- **Preset:** v4 Ultra Loud Clear (SWITCH-PRESET 11)
- **Mic:** Shure SM58, XLR + Focusrite Scarlett Solo
- **Distance:** 15 cm
- **Windows:** mic input 100%, Microphone Boost 0 dB, 48 kHz
- **Equalizer APO:** Configurator capture ticked
- **Discord:** Input Volume 100%, AGC OFF, Noise Suppression OFF, Legacy
- **Room:** bedroom with a fan on low, keyboard clicks audible
- **Before:** quiet even at high interface gain
- **After:** very loud and clear; fan is audible between words but
  friends do not mind it
- **Problems found:** fan noise swells between words (OTT 40% lifting
  quiet sounds)
- **Fix that worked:** ReaGate −45 dB, and turning the fan to low.
  OTT left at 40%.
- **Would you recommend this preset for this mic?** Yes, with a warning
  — v4 is loud, and it will show your room noise. Gate first.

### Example 3 — "Alex" (fictional example)

- **Preset:** v5 Maximum Loudness (SWITCH-PRESET 12)
- **Mic:** Blue Yeti, USB, gain knob at 50%
- **Distance:** 15 cm
- **Windows:** mic input 100%, Microphone Boost 0 dB, 48 kHz
- **Equalizer APO:** Configurator capture ticked
- **Discord:** Input Volume 100%, AGC OFF, Noise Suppression OFF, Legacy
- **Room:** noisy — fan on high, street noise
- **Before:** very quiet, friends constantly ask "what did you say?"
- **After:** loud, but with audible hiss between words and a slightly
  squashed sound on shouts
- **Problems found:** hiss (v5 amplifies USB self-noise + room noise);
  shouts crackle slightly
- **Fix that worked:** OTT 50% → 30% first, then LoudMax −24 dB →
  −21 dB. Still hissy — the real fix would be a dynamic mic or a
  quieter room, not a louder preset.
- **Would you recommend this preset for this mic?** No as a daily
  preset — v5 on a USB mic in a noisy room is a short-burst preset
  only. v3 or v4 would be better here.

## What makes a good showcase entry

- **Honest about the room.** "Quiet bedroom" and "fan on high" are
  both useful. A preset that works in a quiet room and fails in a noisy
  one is not a bad preset — it is a preset with a known limit.
- **Honest about the fix.** If you had to lower OTT or move the mic,
  say so. The fix is often more useful than the preset name.
- **One preset per entry.** If you tried v3, then v4, then v5, post
  three short entries, not one merged one.
- **No "it just works" without the settings.** The settings *are* the
  entry. Preset + mic + distance + Windows + Discord, or it cannot be
  reproduced.

## See also

- `community/CONTRIBUTING-COMMUNITY.md` — how to contribute
- `community/SOURCES.md` — attribution rules for community presets
- `docs/DISCORD-SERVER-GUIDE.md` — sharing the repo with your server
- `docs/QUICK-COMPARE.md` — pick a preset before you test it
- `docs/SAFETY.md` — do not deafen your friends while testing
