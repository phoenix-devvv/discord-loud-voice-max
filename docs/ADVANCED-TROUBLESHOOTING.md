# Advanced Troubleshooting — beyond the basics

Built 2026-12-10. This is the deep guide. Start with `TROUBLESHOOTING.md`
for the common fixes (no effect, crackling, noise, esses, Discord AGC,
VST not loading). Come here when the basic fixes did not work, or when the
symptom is weird: robot voice, pumping, clipping *despite* a limiter, or
Equalizer APO silently doing nothing on Windows 11.

Do not reinstall Equalizer APO repeatedly. If it is already installed, run
Configurator from the Start menu. One clean reinstall as admin, once, is
the limit — after that the problem is configuration, not installation.

## 1. Robot voice / metallic / underwater sound

**What it sounds like:** your voice is intelligible but robotic, warbly,
or like a bad phone call. Friends say you sound like a robot.

**Most likely causes, in order:**

1. **Sample-rate mismatch.** Your mic is running at 44.1 kHz in one place
   and 48 kHz in another. RNNoise only works at 48 kHz, and resampling
   mid-chain can sound metallic.
   - Fix: set everything to 48 kHz — Windows Sound > mic > Advanced >
     Default Format 48000 Hz (DVD Quality or Studio Quality), Discord
     uses the Windows setting, and Equalizer APO follows the device.
   - If you use Voicemeeter, set its sample rate to 48 kHz too
     (Menu > System Settings > Preferred Main SampleRate 48000 Hz).
2. **RNNoise at the wrong sample rate.** If RNNoise is in the chain and
   the device is at 44.1 kHz, it will sound wrong or do nothing. Either
   move the device to 48 kHz or remove RNNoise and use ReaFIR instead.
   See `community/04-rnnoise-noise-first/`.
3. **Two noise suppressions fighting.** Discord Noise Suppression ON +
   RNNoise + ReaFIR all at once = over-processed, robotic voice. Turn
   Discord Noise Suppression OFF (Voice & Video). Keep only one
   suppressor in the Equalizer APO chain.
4. **OTT too high on a quiet voice.** OTT 50% (v5) lifts quiet sounds
   aggressively, including the gaps between words. That warble is OTT,
   not your mic. Drop to v4 (OTT 40%) or v3 (OTT 10%) and retest.

**Test:** switch to `SWITCH-PRESET.bat` > 4 (v3 Clear Peak). If the robot
voice disappears, it was OTT / double suppression, not the mic. If it
stays, it is sample rate.

## 2. Pumping / breathing — volume goes up and down on its own

**What it sounds like:** your voice gets louder and quieter in waves,
background noise swells up between words, bass notes make the whole mic
duck.

**Cause:** the compressor is reacting to something that is not your voice
— a bass thump, a desk knock, a plosive, or room rumble below 200 Hz.

**Fixes, in order:**

1. **Use v6 Advanced Smart.** Its ReaComp-1 has a detector high-pass at
   200 Hz, so bass thumps do not trigger the compressor. This is the
   main reason v6 exists.
2. **Raise the high-pass filter.** HP 80 Hz → 100 Hz in the config. If
   you have a deep voice, stop at 100 Hz — higher will thin your voice.
3. **Slow the compressor attack.** ReaComp-2 attack 1 ms → 5 ms (v6
   already does this). Fast attack + low threshold = pumping on every
   syllable.
4. **Lower OTT.** OTT is the biggest pumper in the chain. v5 50% → 30%,
   v4 40% → 25%. If pumping survives that, the problem is the room
   (desk knocks, fan vibration through the desk) — move the mic off the
   desk onto a boom arm.
5. **Check the gate.** A gate that opens and closes on every word
   (threshold too high) sounds like pumping. Lower ReaGate to −50 dB
   and retest.

## 3. Clipping despite the limiter — "but LoudMax is on!"

**What it sounds like:** crackle and harsh distortion on loud words,
even though LoudMax / ReaLimit are in the chain and the output is set
to −0.3 / −0.5 / −1.0 dB.

**Why a limiter does not save you:**

- **The clip happens before the limiter.** If the Preamp (+24 dB) and
  EQ (+8 dB) push the signal past 0 dBFS *inside* the chain, the
  waveform is already squared off before LoudMax sees it. A limiter
  can only cap what arrives — it cannot un-clip a signal that clipped
  earlier. Fix: lower the *first* Preamp by 2 dB, not the limiter.
- **Inter-sample peaks (ISP).** The samples can be under 0 dBFS while
  the reconstructed analogue waveform peaks over it. That is what ISP
  detection is for. Make sure LoudMax has ISP ON (all presets in this
  repo do) and never raise LoudMax Output above the preset ceiling:
  v3 −1.0 dB, v4 −0.5 dB, v5 −0.3 dB, v6 −0.4 dB.
- **Two limiters disagreeing.** LoudMax at −0.1 dB (v2 / preset 02)
  followed by ReaLimit at −0.1 dB leaves no headroom for ISP. If v2
  clips, switch to v4 — its two limiters sit at −0.5 dB with ISP ON.
- **Discord is clipping, not you.** Discord Input Volume 100% + a
  hot preset + Discord's own processing can clip at Discord's end.
  Test: record in Audacity / OBS with the same preset. If the recording
  is clean and Discord is not, the clip is in Discord — lower LoudMax
  threshold by 3 dB (v5 −24 → −21 dB) and retest in Discord.

**Order of fixes (do not skip ahead):** first Preamp −2 dB → OTT
down 10% → LoudMax threshold up 3 dB → switch to a gentler preset
(v5 → v6 → v4 → v3). Never raise Output. Never add more Preamp to
"fix" clipping.

## 4. VST not loading — the deep version

`TROUBLESHOOTING.md` covers the basics: 64-bit VST2 only, DLLs in
`C:\Program Files\VSTPlugins\`, use the `-standalone` ReaPlugs DLLs,
restart the Editor after copying DLLs.

**If it still will not load:**

1. **VST3 vs VST2.** Equalizer APO 1.4.2 loads VST2 only. A `.vst3`
   file, or a VST2 DLL from a VST3-only installer, will fail silently.
   Download the VST2 build explicitly from the vendor's page.
   LoudMax, TDR Nova, and OTT all ship VST2 builds — use those.
2. **32-bit vs 64-bit.** A 32-bit DLL on 64-bit Equalizer APO will not
   load. The file name rarely says which it is — download the 64-bit
   build from the vendor, not from a random mirror.
3. **Blocked DLLs.** Windows marks DLLs downloaded from the internet as
   blocked. Right-click the DLL > Properties > tick **Unblock** >
   Apply. Do this for every DLL, then restart the Editor.
4. **Wrong folder, right name.** The Editor looks where you point it.
   If you browsed to Downloads once, it remembers Downloads. Put the
   DLLs in `C:\Program Files\VSTPlugins\` and browse there fresh.
5. **One bad DLL poisons the list.** If the Editor freezes or a preset
   stops loading after you add a VST, remove the last DLL you added and
   restart the Editor. Add VSTs one at a time, in the order in the
   preset's `VST-SETTINGS.txt`, testing after each one.
6. **ReaPlugs naming.** Use `reacomp-standalone.dll`,
   `reaxcomp-standalone.dll`, `reafir-standalone.dll` — not the
   non-standalone versions, which expect a Reaper host.

## 5. Equalizer APO not applying on Windows 11 24H2+

**Symptom:** Configurator shows the mic ticked, the config looks right,
Discord Mic Test sounds exactly like raw mic. No error anywhere.

1. **LFX/GFX.** Configurator > Troubleshooting Options > tick **LFX/GFX**
   (on Windows 11 24H2+ this is often required). Restart the PC.
2. **Wrong tab.** You ticked the mic under **Playback** devices. Mic is
   a **Capture** device. Configurator > Capture devices > tick your mic
   only. Untick anything you do not use.
3. **Exclusive mode.** Some apps take exclusive control of the mic and
   bypass APO. Windows Sound > mic > Advanced > untick "Allow
   applications to take exclusive control of this device". Restart
   Discord.
4. **Discord Experimental subsystem.** Voice & Video > Audio Subsystem
   must be **Legacy**. Experimental bypasses Equalizer APO entirely.
   This is the single most common cause of "no effect in Discord but
   works in Audacity".
5. **Two mics with the same name.** USB headsets often expose two
   devices ("Headset" and "Headphones"). Tick the one Discord actually
   uses — check Discord's Input Device name first, then tick that exact
   name in Configurator.
6. **Config file location.** The live config is
   `C:\Program Files\EqualizerAPO\config\config.txt`. If you edited a
   copy in Downloads, nothing changed. `SWITCH-PRESET.bat` copies to
   the right place and backs up the old file.

## 6. Discord picks the wrong device / keeps switching

- Set Discord Input Device to the **named mic**, never "Default".
- Set Windows Sound > Input to the same mic.
- If you use Voicemeeter, Discord Input must be "Voicemeeter Output
  (VB-Audio)" — and nothing else in the chain may also boost. See
  section 7.
- Disable unused mics in Windows Sound > Recording (right-click >
  Disable). Windows and Discord stop "helpfully" switching to a
  webcam mic mid-call.
- After any Windows update, re-check: updates sometimes reset the
  default input and untick Configurator devices.

## 7. Double-processing — Discord + OBS + Voicemeeter all boosting

**Symptom:** everything is loud, then suddenly quiet, then loud again.
Or: loud in Discord, distorted in OBS, fine in Audacity. Each app
sounds different.

**Cause:** you have three gain stages stacked and they fight. Example:
Equalizer APO v5 (+58 dB) → Voicemeeter Hardware Input +12 dB →
OBS Gain filter +10 dB → Discord AGC ON. That is not +58 dB, it is
chaos — each stage clips, gates, or auto-gains the last one.

**Audit (do this once, write it down):**

| Stage | Where | Should it boost? |
|---|---|---|
| Equalizer APO preset | Mic capture | Yes — pick ONE preset |
| Voicemeeter input gain | Hardware Input 1 | Only if APO cannot attach to the mic; otherwise 0 dB |
| OBS filters | OBS only | Only affects OBS/stream, never Discord — see `amplifiers/obs-filters.md` |
| Discord AGC / Noise Suppression / Echo Cancellation | Discord | All OFF, always |
| Windows Microphone Boost | Windows Sound | Only if the mic is still quiet at 100% input; +20 dB max |

**Rule:** one loudness stage per path. Discord path = Equalizer APO
only. OBS path = OBS filters only (or APO, not both). If you use
Voicemeeter as a router, its gain stays at 0 dB unless APO cannot
attach to the mic at all — then Voicemeeter *is* the loudness stage
and APO must be off that device.

## 8. Reset to clean in 2 minutes

When nothing makes sense any more, stop tuning and reset:

1. `SWITCH-PRESET.bat` > **0** — restore the last backup. If that
   does not help, pick **2** (v1 Balanced, Preamp +10 dB).
2. Discord: Input Volume 100%, AGC OFF, Noise Suppression OFF, Echo
   Cancellation OFF, Audio Subsystem Legacy, Input Device = your mic.
3. Windows: mic input 100%, Microphone Boost 0 dB, exclusive mode off.
4. Configurator: Capture devices, tick your mic only.
5. Mic Test. If Balanced sounds clean, the mic and the install are
   fine — the problem was the preset or the chain. Re-apply your
   chosen preset one step at a time from its `VST-SETTINGS.txt`.
6. If Balanced still sounds wrong, the problem is before Equalizer
   APO: the mic, the cable, the interface, or Windows. Untick the mic
   in Configurator (APO fully off) and Mic Test raw. If raw is wrong,
   no preset will fix it.

## 9. When to stop tuning and ask

- You have changed three things at once and cannot say which one
  helped. Reset (section 8) and change one thing at a time.
- The same preset worked yesterday and broke today. That is a Windows
  update, a Discord update, or a device switch — not the preset.
  Check sections 5 and 6 first.
- Friends say "too loud" and you keep turning it up. See
  `docs/SAFETY.md`. Loudness is not a competition; if one person
  complains, turn down first and ask questions later.

## See also

- `TROUBLESHOOTING.md` — the basic fixes
- `ultimate/PRESET-GUIDE.md` — the per-preset fix table
- `docs/SAFETY.md` — hearing safety and the turn-down ladder
- `amplifiers/voicemeeter-setup.md` — Voicemeeter without double-processing
- `docs/QUICK-COMPARE.md` — which preset to fall back to
