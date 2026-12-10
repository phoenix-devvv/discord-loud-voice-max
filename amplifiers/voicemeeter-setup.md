# Voicemeeter Banana Setup — one mic, many apps

Voicemeeter Banana is a free virtual mixer from VB-Audio. It lets one physical microphone feed Discord, OBS, Zoom, and a recording at the same time, with separate mixes, gain, EQ, compression, and gating in one place. Use it when you need routing, not just loudness — if you only need Discord loud, use an Equalizer APO preset (v3 / v4 / v5) and skip Voicemeeter entirely.

## Before you start — the gain rule

Gain should rise in stages, with the meter confirming each change. The order in this repo is: hardware → Windows → Voicemeeter → app. Do not max all of them at once.

- Physical interface gain first, while speaking at your normal distance (15 cm is the target — see `boosters/mic-distance-gain.md`, 60 cm to 15 cm is +12 dB free).
- Windows mic level **80–100**, sample rate **24-bit / 48 kHz** where supported.
- Voicemeeter Hardware Input 1 gain **+6 to +12 dB** only. Start at +6 dB.
- Normal speech peaks near **-6 dBFS** on the Voicemeeter meter, never over 0 dBFS (clipping).

If your interface gain knob is near minimum, adding software gain also raises the interface's noise. Increase the hardware preamp gradually while speaking at your normal distance first.

## Step 1 — Install Voicemeeter Banana + VB-CABLE

1. Download Voicemeeter Banana from VB-Audio (official site: vb-audio.com — use the official download, not a mirror).
2. Run the installer **as administrator**. It installs a virtual audio driver — Windows will ask you to allow it. Allow it.
3. **Restart the PC.** This is mandatory — the virtual driver does not work properly until after a restart.
4. Install **VB-CABLE** (also from VB-Audio) if you need a second virtual cable, e.g. to send Discord audio to OBS separately from your mic. For the basic setup in this guide (mic → Discord + OBS), Voicemeeter Banana's built-in VAIO output is enough — you do not need VB-CABLE yet. Install it only if you later want a separate Discord-output cable.
5. After restart, check: Windows Sound settings should now list **Voicemeeter Input (VB-Audio Voicemeeter VAIO)** as a playback device and **Voicemeeter Output (VB-Audio Voicemeeter VAIO)** as a recording device. If they are not there, reinstall as admin and restart again.

## Step 2 — Hardware Input 1 = your mic

1. Open **Voicemeeter Banana** (Start menu > Voicemeeter Banana, run as administrator the first time).
2. In the top-left strip, **Hardware Input 1**: click the device name, select your **physical microphone** by name (e.g. your USB mic, headset mic, or interface input). Do **not** select a webcam mic, a laptop mic, or "Default Device" by mistake — pick the exact mic you ticked in Equalizer APO Configurator.
3. Set the strip:
   - **Fader (gain):** start at **+6 dB**. Speak normally. Watch the meter on Hardware Input 1. Raise toward **+12 dB** only if normal speech peaks are still well below -12 dBFS and the sound is clean. If peaks hit 0 dBFS (red), turn it down immediately.
   - **COMP (compressor):** click to turn it on, set the knob to about **3.0** (moderate). This is Voicemeeter's built-in compressor — it pulls quiet words up, like ReaComp in the presets.
   - **GATE:** click to turn it on, set the knob so silence is gated but quiet words are not cut. Start with the gate threshold around **-40 dB** (same as ReaGate in v3/v4/v5). If your word endings get chopped, lower the gate (less aggressive).
   - **EQ:** leave flat for now. Your Equalizer APO preset already does the EQ. Do not add a second EQ curve on top — that is double EQ.
4. **Do not turn on INTELLIPAN / Audibility / etc.** on the mic strip unless you know what they do. Leave them off for a clean Discord voice.

## Step 3 — Routing: B1 = Voicemeeter VAIO

Voicemeeter has two virtual outputs: **B1 (Voicemeeter VAIO)** and **B2 (Voicemeeter AUX VAIO)**. For this setup, use B1 only.

1. On Hardware Input 1, click **B1** so it lights up. This sends your mic to Voicemeeter VAIO.
2. Do **not** click **A1 / A2** on Hardware Input 1 unless you want to hear your own mic in your headphones (monitoring). For most people, monitoring your own mic is distracting and causes feedback if your speakers are on. Leave A1/A2 off on the mic strip.
3. On the **VIRTUAL INPUT** strip (Voicemeeter VAIO, in the middle), click **A1** so it lights up, and set **A1** (top-right, Hardware Out) to your headphones / speakers. This is how you hear Discord / game audio — it comes in on Virtual Input, out on A1 to your ears. Your mic does **not** go through Virtual Input, so you will not hear yourself.
4. Set the **MASTER SECTION** (right side): B1 fader at **0 dB** (unity). Do not boost B1 — the gain is already set on Hardware Input 1.

A quick sanity check: speak. Hardware Input 1 meter should move. B1 / MASTER meter should move at the same level. Virtual Input meter should **not** move when you speak (it moves when Discord / a game plays sound). If Virtual Input moves when you speak, you have routed your mic to the wrong place — check B1 on Hardware Input 1 only.

## Step 4 — Discord Input = Voicemeeter VAIO

1. Discord > User Settings > Voice & Video:
   - **Input Device:** **Voicemeeter Output (VB-Audio Voicemeeter VAIO)** — not your physical mic. This is the most common mistake: if Discord is still set to your physical mic, Voicemeeter does nothing.
   - **Output Device:** your headphones / speakers (or **Voicemeeter Input** if you want Discord audio to go through Voicemeeter for mixing — for the basic setup, direct to headphones is simpler and lower latency).
   - **Input Volume:** 100%.
   - **Input Sensitivity:** turn OFF "Automatically determine input sensitivity", set the slider low.
   - **Noise Suppression:** OFF (Voicemeeter's gate + your Equalizer APO RNNoise/ReaFIR already handle noise — Discord's suppression will fight them).
   - **Echo Cancellation:** OFF.
   - **Automatic Gain Control:** OFF — Discord's AGC will turn you back down if you leave it on.
   - **Audio Subsystem:** Legacy.
2. Discord Mic Test: whisper, normal, shout. All loud, no crackle. If it crackles, turn down Voicemeeter Hardware Input 1 gain first (+12 dB → +6 dB), then check your Equalizer APO preset (OTT down first, see `TROUBLESHOOTING.md`).

## Step 5 — OBS / Zoom / Teams Input = Voicemeeter VAIO (same output, many apps)

- **OBS:** Settings > Audio > Mic/Auxiliary Audio: **Voicemeeter Output (VB-Audio Voicemeeter VAIO)**. Filters on the mic source: **Limiter at -3.0 dB only** as a safety net. Do not add OBS Gain or OBS Compressor — Voicemeeter already did gain + comp. See `docs/STREAMING-OBS-GUIDE.md`, Setup C.
- **Zoom:** Settings > Audio > Microphone: **Voicemeeter Output (VB-Audio Voicemeeter VAIO)**. Volume 100%, "Automatically adjust microphone volume" off, Noise suppression Low.
- **Teams:** Settings > Devices > Microphone: **Voicemeeter Output (VB-Audio Voicemeeter VAIO)**. Noise suppression Low.

One mic, three apps, one gain stage. If you change Hardware Input 1 gain in Voicemeeter, all three apps get louder together — that is the point.

## Step 6 — Windows settings (do this once, leave it)

- Windows Sound > your **physical mic** > Levels: **80–100**. Do not enable additional enhancements during diagnosis.
- Windows Sound > your **physical mic** > Advanced: **24-bit, 48000 Hz** where supported by both the device and Voicemeeter. Set the same sample rate in Voicemeeter (Menu > System Settings / Options > Preferred Main SampleRate: 48000 Hz).
- ASIO buffer (if you use ASIO): **256 samples** as a starting point. Lower = less latency, more CPU; higher = more latency, fewer dropouts.
- In your physical mic's Advanced properties, **disable exclusive control** while troubleshooting. When exclusive mode is on, an application can take direct control of the device, bypass Voicemeeter routing, and force a direct low-gain path.

## Troubleshooting — echo / feedback

### I hear myself (echo)
- **Cause 1 — Monitoring on:** A1/A2 is on for Hardware Input 1 in Voicemeeter, and you are listening on speakers. Fix: turn off A1/A2 on Hardware Input 1. Monitor your mic only with headphones, and only if you need to.
- **Cause 2 — Two inputs in one app:** OBS has both your physical mic **and** Voicemeeter VAIO as inputs. Fix: remove the physical mic from OBS, keep Voicemeeter VAIO only.
- **Cause 3 — Windows "Listen to this device":** Sound > your mic > Listen tab > "Listen to this device" is ticked. Fix: untick it.
- **Cause 4 — Discord Output = Voicemeeter Input, and Voicemeeter is routing it back:** Discord audio goes into Voicemeeter Virtual Input, out on A1 to headphones — that is correct. If it also goes out on B1, Discord hears itself. Fix: on the Virtual Input strip, B1 must be **off**. Only Hardware Input 1 should have B1 on.

### Feedback / squeal
- You are using speakers, not headphones, and your mic hears the speakers. Fix: use headphones for Discord / calls. If you must use speakers, turn the speaker volume down, move the mic away from the speakers, and turn on Voicemeeter's gate more aggressively — but headphones are the real fix.
- Hardware Input 1 gain is too high (+12 dB plus Equalizer APO v5 plus OBS Gain). Fix: turn down the **last** gain you added first. See `boosters/gain-staging.md` — the order is hardware → Windows → Voicemeeter → app, and you fix distortion by turning down the last stage, not by adding another.

### Mic is quiet in Voicemeeter
- Check in order: (1) physical interface gain knob — raise it while speaking at 15 cm; (2) Windows mic level 80–100; (3) Voicemeeter Hardware Input 1 gain +6 dB, then +12 dB only if clean; (4) check you selected the right hardware device in Hardware Input 1 — not a disconnected webcam mic.
- If the interface gain knob is near minimum, adding software gain also raises the interface's noise. Increase the hardware preamp first.
- If you have an interface with a +10 dB preamp option, enable it only after confirming the input does not clip.

### No sound at all in Discord / OBS after switching to Voicemeeter
- Check: Discord/OBS Input is Voicemeeter VAIO, Hardware Input 1 B1 is on, Voicemeeter is running (it must stay open — closing it stops the virtual device), Windows Sound > Voicemeeter VAIO is not muted.
- Restart Voicemeeter as administrator once, then restart Discord/OBS. Voicemeeter's virtual driver needs the app to be running to pass audio.
- If Windows updated overnight, Voicemeeter may need a reinstall as admin + restart. That is a Voicemeeter/Windows driver issue, not a preset issue.

### Crackling / dropouts
- Sample rates do not match: Windows mic, Voicemeeter, and OBS must all be 48 kHz. If one is 44.1 kHz and the others are 48 kHz, you get crackle.
- Buffer too low: raise the ASIO / WDM buffer in Voicemeeter Menu > System Settings. Start at 256, try 512 if it still crackles.
- CPU overload: close other audio apps, or switch Voicemeeter's engine mode. Do not add more VSTs in Voicemeeter on top of your Equalizer APO VST chain — one VST chain per mic, not two.
