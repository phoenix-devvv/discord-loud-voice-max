# Hardware Boosters — inline mic preamps

For dynamic and passive ribbon mics that are too quiet even at max interface gain — classic example: Shure SM7B. These are small boxes / barrels that sit between the mic and the interface, use the interface's 48V phantom power to run, and add fixed clean gain before the signal ever reaches your interface preamp.

## Comparison — verified by search, 2026-12-10

| Booster | Gain | Form | Phantom | Best for |
|---|---|---|---|---|
| **Cloud Microphones Cloudlifter CL-1** | +25 dB | Box, needs 2 XLR cables | 48V required, blocks it from the mic | Category leader, most popular, best-selling |
| **Triton Audio FetHead** | +27 dB | Barrel, plugs straight into mic or interface | 48V required, standard model blocks it from the mic | Compact, lower cost, no extra cable |
| **sE Electronics Dynamite DM-1** | +28 dB | Barrel, plugs straight into mic | 48V required | Most inline gain of the three, smallest |

Sources: Cloudlifter +25 dB, FetHead +27 dB, Dynamite +28 dB, all require 48V phantom power — kettnercreative.com inline preamp guide. Inline preamps add 20-30 dB clean gain in exchange for phantom power.

## Rules — read before buying

1. **Dynamic / ribbon mics ONLY.** Do NOT put one in front of a condenser mic. The booster consumes the phantom power to run its own circuit, and most models do not pass it through to power a condenser.
2. **Phantom power ON at the interface.** Counterintuitive for a dynamic mic, but the booster needs it. The booster shields the mic from it.
3. **It is fixed gain, no knob.** +25 / +27 / +28 dB, always on. If that is too much, turn your interface gain DOWN by the same amount — that is the point, you get cleaner gain at a lower interface setting.
4. **USB mics cannot use one.** No XLR, no phantom power. USB mic loudness must be software (Equalizer APO / v3-v5) + distance.
5. **Prices change.** Do not trust a price in a guide from 2023. Check the manufacturer's page / current retailer before buying. Gain figures above are specs, not prices.

## When do you need one?

- Your dynamic mic is at max interface gain and still quiet in Discord, AND
- You have already moved the mic to 15 cm (see `boosters/mic-distance-gain.md`), AND
- You have already tried v5 Maximum Loudness and it distorts because you are amplifying interface noise.

If any of those is not true, fix that first — a hardware booster will not fix distance or a noisy room, it will amplify them too.

## Chain with a hardware booster

```
Dynamic mic -> Cloudlifter / FetHead / DM-1 (+25 to +28 dB) -> Interface (gain DOWN 20 dB)
  -> Windows 100% -> Equalizer APO v3 Clear Peak (not v5, you already have +28 dB) -> Discord
```

Start with v3 Clear Peak after adding a hardware booster, not v5. You already added +28 dB in hardware — v5 on top of that will clip.
