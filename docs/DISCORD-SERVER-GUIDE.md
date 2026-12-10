# Discord Server Guide — sharing this repo with an 800-member server

This guide is for the server owner (you). It covers how to share the Discord Loud Voice repo with your members, what channel and roles to set up, what to pin, and how to keep it safe — loud is fun, deafening people is not.

## Who this is for

You run a Discord server with **800 members**. Discord is your main audience. This repo was built for you first, and for your members second. Members will ask the same five questions you asked at the start — "how do I install it, will it make me louder, will it distort, is it safe, which preset?" — so answer them once, in a pinned message, instead of answering them 800 times.

## Step 1 — Share the repo (one link, one message)

Repo link (public, no sign-in needed to read it):

```
https://github.com/phoenix-devvv/discord-loud-voice-max
```

Do not share a ZIP in Discord attachments as the main method — it goes stale the moment v6 is added. Share the repo link, and let members download the current version from GitHub. If a member cannot use GitHub, they can download the repo as a ZIP from the green **Code > Download ZIP** button on the repo page.

## Step 2 — Create a #loud-voice channel

Discord server settings:

1. Create a text channel: **`#loud-voice`** (or `#mic-setup` if you already have a tech channel — do not create two channels for the same thing).
2. Channel topic (copy-paste):
   ```
   Loud mic presets for Discord — Equalizer APO + VST chain. Start with QUICK-START.md, use v3 for daily, v5 for maximum. No Equalizer reinstall needed if you already have it. Ask here before DMing the owner.
   ```
3. Channel permissions:
   - `@everyone`: View Channel, Send Messages, Attach Files, Add Reactions — **on**.
   - `@everyone`: Mention `@everyone` / `@here` — **off**. You do not want 800 people pinged every time someone asks about a preset.
   - Slowmode: **5 seconds** for the first week, so the channel does not become a spam thread. Raise it to 30 seconds if it gets noisy, lower it to off once the pinned FAQ answers most questions.
4. Create a voice channel for testing (optional but recommended): **`🔊 mic-test`** — members join, run Discord Mic Test in their own settings first, then join this channel and ask "am I loud and clear, or distorted?" A second account or a friend in the channel is the only real live test; Discord Mic Test alone is not enough.

## Step 3 — Roles (keep it simple)

Do not create a role per preset. Two roles are enough:

| Role | Who gets it | What it does |
|---|---|---|
| **`Loud Voice`** | Any member who has installed a preset and tested it | Lets you ping only the people who use the presets, e.g. "v6 is out, test it in #loud-voice". Members opt in with a reaction in the pinned message. |
| **`Mic Helper`** | 2–3 trusted members who understand the setup | They answer #loud-voice questions when you are away. Give them Manage Messages in #loud-voice only, not server-wide. |

How to hand out `Loud Voice`: add a reaction (e.g. 🔊) to the pinned announcement below, and use a reaction-role bot you already trust, or hand it out manually for the first 20 members. Do not use an untrusted reaction-role bot that asks for Administrator — that is a bigger risk than a loud mic.

## Step 4 — Copy-paste announcement (post this in #loud-voice and pin it)

Copy the block below exactly, replacing nothing except the repo link if it ever changes. Post it once, pin it, and link to it instead of retyping it.

```markdown
🔊 **LOUD MIC PRESETS — now in #loud-voice**

I built a set of Equalizer APO presets so our voices are loud and clear on Discord, not quiet and muffled.

**Repo (free, open source):**
https://github.com/phoenix-devvv/discord-loud-voice-max

**Start here — 5 minutes:**
1. Read `QUICK-START.md` in the repo.
2. Equalizer APO is already installed on my PC — if you already have it, **do NOT reinstall it**. The installers in this repo skip it if it is already there.
3. Run `SWITCH-PRESET.bat` as admin, pick a preset:
   - **4 — v3 Clear Peak** — daily use, loud + clear (~+25 dB)
   - **11 — v4 Ultra Loud Clear** — louder, still clear (~+48 dB)
   - **12 — v5 Maximum Loudness** — absolute maximum (~+58 dB)
4. Configurator > Capture devices > tick your mic only.
5. Add the DLLs in the Editor from the preset's `VST-SETTINGS.txt`.
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Audio Subsystem Legacy.
7. Discord Mic Test: whisper, normal, shout. All loud, no crackle.

**If it crackles:** OTT 50% → 30% first, then LoudMax -24 dB → -21 dB. Never raise LoudMax Output above -0.3 dB (v5).

**Full guides in the repo:**
- `TROUBLESHOOTING.md` — no effect, distortion, noise, VST won't load
- `FAQ.md` — which preset, can I go louder than v5, will I get banned
- `amplifiers/` — hardware boosters (Cloudlifter / FetHead / Dynamite) and software amps
- `boosters/` — mic distance gain (60 cm → 15 cm = +12 dB free) and gain staging
- `community/` — open-source presets with attribution

**Rules for this channel:**
- Test in Mic Test first, then join 🔊 mic-test and ask a human.
- If someone says you are too loud / it hurts, turn it down — do not argue.
- Do not DM me the same question that is answered in the pinned FAQ below. Ask here so everyone sees the answer.

React with 🔊 below to get the `Loud Voice` role and be pinged when a new preset drops.
```

## Step 5 — Pinned FAQ for members (pin this as a second message)

```markdown
**FAQ — read this before asking**

**Q: Will this get me banned on Discord?**
A: No. This is local audio processing on your own mic. Discord has no rule against Equalizer APO or VSTs.

**Q: Which preset should I use?**
A: Daily: v3 Clear Peak. Louder: v4. Maximum: v5. Streaming/recording: v3 (see docs/STREAMING-OBS-GUIDE.md).

**Q: Can I go louder than v5?**
A: No, not cleanly. v5 already pushes everything to -0.3 dB, 0.3 dB below the 0 dBFS ceiling. Move your mic to 15 cm instead — that is +12 dB free.

**Q: It does nothing / my voice sounds the same.**
A: Configurator > Capture devices > tick your mic. On Windows 11 24H2+, tick LFX/GFX in Troubleshooting Options. Discord Audio Subsystem must be Legacy.

**Q: It crackles / distorts.**
A: OTT down first (v5: 50% → 30%), then LoudMax -24 dB → -21 dB. Never raise LoudMax Output above -0.3 dB.

**Q: Fan / keyboard noise is now loud too.**
A: That is expected — +58 dB amplifies noise too. Use RNNoise first (community/04-rnnoise-noise-first, mic must be 48 kHz, VAD 85%), or move the mic closer.

**Q: Does it work on Mac / Linux / phone?**
A: No. Equalizer APO is Windows only. Linux users: see LinuxAPO in community/SOURCES.md (beta).

**Q: How do I go back to normal?**
A: Configurator > Capture devices > untick your mic, or run SWITCH-PRESET.bat and pick 2 (v1 Balanced), or uninstall Equalizer APO from Windows Settings > Apps.
```

## Step 6 — Safe-use warning (post this, and enforce it)

Loudness is fun until it hurts someone. Post this warning in the same pinned message, and enforce it as a server rule:

> **Safe use:** These presets are very loud by design. Do not use them to deafen people, spam voice channels, or harass members. If someone in voice says you are too loud, distorted, or it hurts, turn it down immediately — switch to v3 Clear Peak or v1 Balanced with `SWITCH-PRESET.bat`. Repeated complaints after a warning are a server moderation issue, not a preset issue. Do not use a loud preset in a channel where people are not expecting it (e.g. a quiet study / AFK channel).

Moderation note for you as owner: the first time a member is reported for being too loud, tell them which preset to switch to and how. The second time, mute them in voice and link the pinned FAQ. Do not ban someone for a preset — ban for behaviour after they were told.

## Step 7 — How to announce a new preset (v6, new amplifier, new community preset)

When a new preset drops, post this template in #loud-voice (do not ping @everyone — ping the `Loud Voice` role only):

```markdown
🔊 **New preset: <name> — <one line, e.g. "v6 Soft Spoken, for quiet mics">**

- Repo: https://github.com/phoenix-devvv/discord-loud-voice-max
- Folder: <e.g. ultimate/presets/10-soft-spoken/>
- Loudness: <~+XX dB>, Best for: <use case>
- Test: <python3 test output, PASS / not run live>
- Switch: SWITCH-PRESET.bat > <number>

Try it in Mic Test first, then in 🔊 mic-test. Tell us: loud / clear / distorted / noisy?
<@&Loud Voice role ID>
```

Replace `<@&Loud Voice role ID>` with the actual role mention (type `@Loud Voice` in Discord and let it autocomplete — do not paste a fake ID).

## What not to do

- Do not share your own Equalizer APO config with your mic name in it and tell members to copy it blindly. The `Device:` line must match **their** mic. Tell them to tick their own mic in Configurator.
- Do not tell members to run an installer as admin without telling them what it does. The installers in this repo skip Equalizer APO if it is already installed — say that in the announcement.
- Do not promise a preset will work on every mic. USB mics, headset mics, XLR mics, and laptop mics all behave differently. The Mic Test is the test.
- Do not create a new channel per preset. One #loud-voice channel, one pinned message, one FAQ. If the channel gets busy, add a forum channel with a "Preset help" tag instead of more text channels.
