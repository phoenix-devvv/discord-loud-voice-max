# Windows Mic Boost — the first amplifier

Before Equalizer APO, before any VST, Windows itself has a mic amplifier. Use it first, in the right order, or every later stage amplifies its noise.

## Steps

1. Right-click speaker icon > Sound settings > More sound settings > Recording tab.
2. Double-click your mic > Levels tab.
3. **Microphone:** 100% (or 80-100 if 100% clips on loud words).
4. **Microphone Boost:** start **+10.0 dB**. Test in Discord Mic Test.
   - Still too quiet? Try **+20.0 dB**.
   - Avoid +30 dB unless you have to — that is where hiss becomes loud.
5. Advanced tab: set **24-bit, 48000 Hz** if your mic supports it. RNNoise requires 48 kHz only.
6. Untick "Allow applications to take exclusive control of this device" while troubleshooting Voicemeeter / Equalizer APO — exclusive mode can bypass them.

## Why order matters

```
Hardware booster (+25 dB, cleanest)
  -> Interface preamp knob (clean)
  -> Windows Mic Boost (+10 to +20 dB, medium)
  -> Equalizer APO Preamp (+12 to +24 dB, digital)
  -> Compressor makeup (+6 to +14 dB, squashes dynamics)
  -> Limiter drive (pushes everything to ceiling)
```

Each stage amplifies the noise of the stages before it. So:
- Set hardware / interface gain first, while speaking at your normal distance.
- Then Windows Boost, in +10 dB steps.
- Then Equalizer APO preset. Do not max all three at once.

## If Microphone Boost is missing

Some USB mics and laptop mics do not expose a Boost slider — the driver hides it. That is normal. Use Equalizer APO Preamp instead, and move the mic closer (see `boosters/mic-distance-gain.md`).
