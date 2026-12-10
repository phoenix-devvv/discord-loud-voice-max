# Discord Announcements — v6 + v7

Generated 2026-12-10 by running:

```
python3 tools/discord-announce.py --version v6
python3 tools/discord-announce.py --version v7
```

Copy-paste each message into #loud-voice on the Discord server. Both are real releases — v6 ~+52 dB, v7 ~+42 dB. Do not post an announcement for a version that has no config in the repo: `discord-announce.py` prints a DRAFT warning with [TODO] placeholders for those (checked with --version v8).

## v6 — ADVANCED SMART

```
@everyone  **NEW PRESET: V6 ADVANCED SMART** — Loud + smart, less squashed than v5.

**~+52 dB perceived** — Preamp +20 dB, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB.
Get it here: https://github.com/phoenix-devvv/discord-loud-voice-max/tree/main/v6

**What it is**
Loud + smart, less squashed than v5. Full settings + installer in the link above — chain: ReaFIR > ReaGate > TDR Nova > ReaComp > OTT > ReaXcomp > Kotelnikov > LoudMax > ReaLimit, tuned for this preset.

**Install (5 min, Equalizer APO already installed — do NOT reinstall it)**
1. Download the `v6` folder from the link
2. Right-click the installer `.bat` > Run as administrator
3. Restart your PC
4. Configurator > Capture devices > tick your mic ONLY
5. Configuration Editor > add the VSTs in the order in `VST-CHAIN-SETTINGS.txt`
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all loud, no crackle

**If it crackles:** lower OTT first, then raise the LoudMax threshold (e.g. -24 dB -> -21 dB). Never raise the Output above -0.4 dB.

**Too loud for your friends?** Turn it down fast: Discord mute > Input Volume down > run `SWITCH-PRESET.bat` and pick v3 Clear Peak. Don't deafen the voice channel — ask first, one complaint = turn it down.

Questions / feedback in #loud-voice — tell us: loud? clear? distorted? noisy?

```

## v7 — STREAMER LOW-LATENCY

```
@everyone  **NEW PRESET: V7 STREAMER LOW-LATENCY** — Loud + fast + light — for streaming on OBS and talking on Discord at the same time, for hours, without delay or CPU spikes.

**~+42 dB perceived** — Preamp +16 dB, OTT 15%, LoudMax -18 dB, ceiling -0.6 dB.
Get it here: https://github.com/phoenix-devvv/discord-loud-voice-max/tree/main/v7

**What it is**
Loud + fast + light — for streaming on OBS and talking on Discord at the same time, for hours, without delay or CPU spikes. Full settings + installer in the link above — chain: ReaFIR > ReaGate > TDR Nova > ReaComp > OTT > Kotelnikov > LoudMax > ReaLimit, tuned for this preset.

**Install (5 min, Equalizer APO already installed — do NOT reinstall it)**
1. Download the `v7` folder from the link
2. Right-click the installer `.bat` > Run as administrator
3. Restart your PC
4. Configurator > Capture devices > tick your mic ONLY
5. Configuration Editor > add the VSTs in the order in `VST-CHAIN-SETTINGS.txt`
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all loud, no crackle

**If it crackles:** lower OTT first, then raise the LoudMax threshold (e.g. -24 dB -> -21 dB). Never raise the Output above -0.6 dB.

**Too loud for your friends?** Turn it down fast: Discord mute > Input Volume down > run `SWITCH-PRESET.bat` and pick v3 Clear Peak. Don't deafen the voice channel — ask first, one complaint = turn it down.

Questions / feedback in #loud-voice — tell us: loud? clear? distorted? noisy?

```
