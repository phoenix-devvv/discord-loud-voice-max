# Troubleshooting

## No effect at all — voice sounds the same
1. Configurator > Capture devices — did you tick your mic? Playback tab does NOT affect your mic.
2. Windows 11 24H2+: Configurator > Troubleshooting Options > tick **LFX/GFX**, restart.
3. Discord Audio Subsystem must be **Legacy**, not Experimental. Experimental bypasses Equalizer APO.
4. Check you copied the config to `C:\Program Files\EqualizerAPO\config\config.txt` and that the file starts with `Device: Microphone`.
5. Restart PC once after first install, then restart Discord.

## Crackling / distortion
- Lower OTT first: v5 50% → 30%, v4 40% → 25%, v2 30% → 20%.
- Then lower LoudMax drive: v5 -24 dB → -21 dB, v4 -21 dB → -18 dB.
- Then lower first Preamp by 2 dB.
- Never raise LoudMax Output above -0.3 dB (v5) / -0.5 dB (v4) / -1.0 dB (v3). That causes clipping.
- If only shouts crackle, use preset 04 Gaming Shout or v5 with ReaComp-2 attack 1 ms.

## Background noise / fan / hiss is now loud
- That is expected: +58 dB amplifies noise too. Do noise reduction FIRST in the chain.
- ReaFIR: capture a 5-second silence profile, mode Subtract.
- Or RNNoise (48 kHz only).
- ReaGate: Threshold -40 dB (v5) / -45 dB (v3/v4). If it cuts your quiet words, raise to -35 dB.
- Lower OTT: OTT amplifies quiet noise the most.

## Esses / "ssss" pierces
- TDR Nova de-esser: Threshold -21 dB → -24 dB, Ratio 4:1, 6500 Hz.
- Or lower EQ at 6500 Hz from +5 dB to +2 dB.

## Discord turns me down / I get quieter over time
- Discord Automatic Gain Control is ON. Turn it OFF: Voice & Video > Automatic Gain Control OFF.
- Also turn OFF Noise Suppression and Echo Cancellation — they fight the preset.

## Friends say I am too loud / it hurts
- Switch to a lower preset: `SWITCH-PRESET.bat` > 4 (Clear Peak) or 1 (v1 Balanced).
- Or lower LoudMax Threshold by 3 dB. Do not just turn Discord Input Volume down — that also lowers clarity.

## VST does not load / "failed to load"
- Use 64-bit **VST2** only. VST3 will not load in Equalizer APO 1.4.2.
- DLL must be in `C:\Program Files\VSTPlugins\`, not Downloads.
- ReaPlugs DLLs are named `reacomp-standalone.dll`, `reaxcomp-standalone.dll`, etc. — use the `-standalone` versions.
- Restart the Configuration Editor after copying new DLLs.

## Mic is quiet in Windows but loud in Discord (or vice versa)
- Windows: Settings > Sound > mic > Input volume 100%. Old Sound panel > Recording > mic > Levels > Microphone Boost +20 to +30 dB if present.
- Move mic from 60 cm to 15 cm from your mouth — about +12 dB cleaner gain, free.
- Check the `Device:` line in config.txt matches your mic name. If your mic has a different name, change `Device: Microphone` to `Device: <your mic name>`.

## Equalizer APO asks to install again / Configurator shows nothing
- Do NOT reinstall repeatedly. If it is already installed, run Configurator from Start menu, not the installer.
- If Configurator is empty, restart PC once. If still empty, reinstall ONCE as admin, then stop.
