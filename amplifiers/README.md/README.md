# Amplifiers & Microphone Boosters


Loudness is not one slider. It is a chain of amplifiers, each adding clean gain in a different place. This folder explains each amplifier, so you can pick the right one instead of just turning up the last one until it distorts.

## The chain, in order

```
Mic -> Hardware booster / interface preamp -> Windows Mic Boost -> Equalizer APO Preamp
  -> Compressor makeup gain -> OTT upward gain -> Limiter drive -> Discord
   (cleanest)                                                        (loudest, most squashed)
```

Gain added early is cleaner than gain added late. A +25 dB hardware booster before the interface is cleaner than +25 dB of digital preamp after it, because the interface noise is not amplified with it.

## Files in this folder

| File | What it covers |
|---|---|
| `software-amplifiers.md` | Equalizer APO, Peace, Voicemeeter Banana, FxSound, NVIDIA Broadcast, OBS — what each does, gain, cost, when to use it |
| `hardware-boosters.md` | Cloudlifter CL-1 (+25 dB), FetHead (+27 dB), Dynamite DM-1 (+28 dB), audio interfaces — for dynamic / ribbon mics, 48V phantom required, NOT for condensers |
| `windows-mic-boost.md` | Windows Levels, Microphone Boost +10 / +20 / +30 dB, 48 kHz, exclusive mode off |

## Quick pick

- **Already have Equalizer APO, want louder now:** use our v4 / v5 presets. No new hardware.
- **Dynamic mic (SM7B, SM58, etc.) and still quiet at max interface gain:** hardware booster, +25 to +28 dB clean gain. See `hardware-boosters.md`.
- **One mic for Discord + OBS + Zoom at once:** Voicemeeter Banana, Hardware Input +6 to +12 dB. See `software-amplifiers.md`.
- **Fan / keyboard noise is the problem, not volume:** RNNoise first, then gain. See `community/04-rnnoise-noise-first/`.
- **Mic is 60 cm away:** move it to 15 cm first — +12 dB free, see `boosters/mic-distance-gain.md`. No amplifier beats distance.
