# Safety — hearing, Discord etiquette, and when to stop

These presets make your voice very loud on purpose. Loudness that hurts
people is not a better preset. Read this before you go live with v4, v5,
or v6.

## Hearing safety — for you and for everyone listening

- **Loudness adds up.** Your voice at -0.3 dB into someone's headphones at
  full volume is physically loud for them. You cannot feel how loud you are
  to them — your own headphones do not play your mic back at full level.
- **Ringing, pain, or muffled hearing after a call means you (or they) were
  too loud.** Ringing that lasts more than a few minutes after you stop is
  a warning sign. Turn it down and take a break. If ringing keeps coming
  back, stop using Maximum presets and see a doctor — do not keep testing
  louder settings.
- **Long sessions at maximum are the worst case.** v5 Maximum (~+58 dB) and
  v4 Ultra Loud (~+48 dB) are for short bursts — a loud call, a hype moment,
  a game. They are not all-day presets. For an all-day call, use v3 Clear
  Peak (~+25 dB) or v6 Advanced Smart (~+52 dB but less squashed).
- **Children and people with hearing aids / sensitivity:** do not use v4/v5
  around them without asking first. Their safe level is lower than yours.
- **Your own ears:** do not monitor your own mic at full volume in
  headphones while testing. Use Discord Mic Test at low headphone volume,
  or record 10 seconds and listen back quietly.

## Discord etiquette — do not deafen people

- **Ask first.** "I'm testing a loud mic preset — tell me if it's too loud"
  takes five seconds and saves you from being muted, kicked, or blocked.
- **One complaint is enough.** If one person says "too loud" or "it hurts",
  turn it down immediately. Do not argue, do not test them again at the
  same level, do not say "but it's the preset".
- **Do not use Maximum presets to shout over people.** Loudness is not an
  argument. If you are using v5 to win a voice chat, you are the problem
  the preset was not built for.
- **No jump scares.** Do not join a quiet channel on v5 and shout. People
  wear headphones. A sudden shout at -0.3 dB can hurt.
- **Mute when you are not speaking** in large servers, especially on v4/v5.
  Your preset amplifies breathing, keyboard, and background noise too.
- **Servers can mute / ban you for this.** Discord has no rule against
  Equalizer APO or VSTs, but server moderators can mute anyone who is too
  loud. That is their call, not a bug in the preset.

## How to turn down FAST (memorise this before going live)

Fastest to slowest — pick the first one you can do in the moment:

1. **Discord mute** (your mute keybind or the mic button). Instant silence.
   Use this if someone says it hurts.
2. **Discord Input Volume slider** — drag it from 100% down to 50%.
   Works in seconds, no restart, no files.
3. **SWITCH-PRESET.bat** (run as admin) — pick **2** (v1 Balanced) or **4**
   (v3 Clear Peak). Live in under 2 seconds, no restart.
4. **Configurator** — untick your mic under Capture devices. Equalizer APO
   stops processing it entirely. Restart Discord after.
5. **Nuclear option** — delete `C:\Program Files\EqualizerAPO\config\config.txt`
   and restore the backup (`config.txt.backup-*.txt` in the same folder),
   or uninstall Equalizer APO from Windows Settings > Apps.

## When to stop using Maximum presets (v4 / v5)

Stop using v4/v5 and switch to v3 (or v6) if ANY of these are true:

- Your ears ring after a call, or your friends' ears ring.
- People leave the voice channel when you join, or ask you to turn down
  more than once in a week.
- Your voice crackles / distorts even after turning OTT down to 30% and
  LoudMax to -21 dB — your mic or room cannot take that much gain.
- You have a headache after long calls at maximum.
- You are in a quiet, serious, or work call. Maximum presets are for loud
  fun, not for meetings, study groups, or talking to strangers.

## What this repo will not help you do

- Deafen, harass, or spam people with loud audio.
- Bypass a server mute or ban.
- Make a broken mic, a bad cable, or a noisy room sound good by adding
  more gain. Fix the mic, the cable, or the distance first
  (see `boosters/mic-distance-gain.md` — 60 cm to 15 cm is +12 dB free).
