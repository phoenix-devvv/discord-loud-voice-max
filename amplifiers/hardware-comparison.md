# Hardware Booster Comparison — Cloudlifter vs FetHead vs Dynamite vs Klark Teknik

Built 2026-12-10. Inline boosters are small boxes or barrels that sit
between a dynamic (or passive ribbon) mic and your interface, use the
interface's 48V phantom power to run, and add fixed clean gain before the
signal ever reaches your interface preamp. They exist for one problem:
a quiet dynamic mic (the classic case is the Shure SM7B) at maximum
interface gain, still too quiet in Discord, with the interface preamp
hissing.

If that is not your problem, do not buy one. Distance (15 cm, about
+12 dB free) and v3 Clear Peak fix most quiet-mic reports. See
`amplifiers/hardware-boosters.md` for the when-do-you-need-one checklist,
and `docs/MIC-BUYING-GUIDE.md` for which mics need a booster at all.

Prices are deliberately not quoted. Prices change by country, store, and
sale. The gain figures below are manufacturer specs. Check the
manufacturer's page or a current retailer before buying.

## The important correction first: sE DM1 = Dynamite DM-1

"sE DM1" and "sE Electronics Dynamite DM-1" are **the same product** —
the Dynamite DM-1 is sE Electronics' inline booster, and "DM-1" is its
model name. Some shops list it as "sE DM1". If you see both names in a
comparison, they are not two different boosters to choose between.
This file compares four distinct products: Cloudlifter CL-1, FetHead,
Dynamite DM-1 (sE DM1), and Klark Teknik CT-1.

## Comparison table

|  | Cloudlifter CL-1 | Triton Audio FetHead | sE Dynamite DM-1 | Klark Teknik CT-1 |
|---|---|---|---|---|
| **Gain** | +25 dB | +27 dB | +28 dB | +25 dB |
| **Form** | Box, needs 2 XLR cables | Barrel, plugs straight into mic or interface | Barrel, plugs straight into mic | Barrel, plugs straight into mic |
| **Phantom** | 48V required, blocked from mic | 48V required, standard model blocks it from mic | 48V required | 48V required |
| **Best for** | Most popular, best-selling, category leader | Compact, lower cost, no extra cable | Most inline gain, smallest | Cheapest of the four, same +25 dB as Cloudlifter |
| **Noise** | Very low (EIN is excellent on all four — the differences are small) | Very low | Very low | EIN >120 dB at +25 dB gain, THD+N <0.02% @ 1 kHz |
| **Max input** | High — handles loud dynamics | High | High | −15 dBu |
| **Size / weight** | Largest of the four | Small barrel | Smallest barrel | 24 × 25 × 78 mm, 0.1 kg |

Sources for the gain figures: Cloudlifter +25 dB, FetHead +27 dB,
Dynamite DM-1 +28 dB (see `amplifiers/hardware-boosters.md`, verified
2026-12-10); Klark Teknik CT-1 up to +25 dB, 48V phantom, frequency
response 10 Hz–20 kHz (±1 dB), max output +10 dBu (Klark Teknik
product page and quick-start guide, checked 2026-12-10).

## Which one to buy first

**Buy the Klark Teknik CT-1 first if:** you want the cheapest working
answer and you do not care about brand. +25 dB is the same gain as the
Cloudlifter, it plugs straight into the mic, and it costs the least of
the four. The trade-off is build polish and resale value, not gain.

**Buy the FetHead if:** you want a barrel (no extra cable), +27 dB
(2 dB more than the Cloudlifter / CT-1), and a mid price. It is the
best gain-per-dollar barrel after the CT-1. Note: the *standard*
FetHead blocks phantom power from the mic — that is what you want for
a dynamic mic. FetHead also sells a phantom-pass-through version for
ribbon mics; do not buy that one for a dynamic mic by mistake.

**Buy the Dynamite DM-1 if:** you want the most gain in the smallest
package. +28 dB is 3 dB more than the Cloudlifter / CT-1 — that is a
real, audible difference on an SM7B. It is also the smallest of the
four, so it hides behind the mic.

**Buy the Cloudlifter CL-1 if:** you want the category leader, the one
every guide and forum recommends, the easiest to resell, and you do not
mind a box plus two XLR cables. It is +25 dB — the same gain as the
CT-1, at the highest price. You are paying for reputation, build, and
support, not for extra decibels.

**Short version:** CT-1 for budget, FetHead for value, DM-1 for maximum
gain, Cloudlifter for the safe default everyone recognises.

## What they all share — the rules

These rules apply to all four. They are in `amplifiers/hardware-boosters.md`
too; they matter enough to repeat.

1. **Dynamic / passive ribbon mics ONLY.** Do NOT put one in front of a
   condenser mic. The booster consumes the 48V phantom power to run its
   own circuit and does not pass it through to power a condenser.
2. **Phantom power ON at the interface.** Counterintuitive for a dynamic
   mic, but the booster needs it. The booster shields the mic from it.
3. **Fixed gain, no knob.** +25 / +27 / +28 dB, always on. If that is
   too much, turn your interface gain DOWN by the same amount — that is
   the point. You get cleaner gain at a lower interface setting.
4. **USB mics cannot use one.** No XLR, no phantom power.
5. **One booster per mic.** Do not chain two boosters. +25 dB + +27 dB
   is not "extra clean gain" — it is a clipped, noisy mess. If one
   booster is not enough, your interface gain is the problem, not the
   booster.

## Chain after adding a booster

```
Dynamic mic -> booster (+25 to +28 dB) -> Interface (gain DOWN ~20 dB)
  -> Windows 100% -> Equalizer APO v3 Clear Peak -> Discord
```

Start with **v3 Clear Peak** after adding a booster, not v5. You already
added +25 to +28 dB in hardware — v5 Maximum Loudness on top of that
will clip. If v3 is now too loud (it often is), lower the interface gain
further before touching the preset. The booster bought you headroom;
spend it on cleanliness, not on more loudness.

## When a booster will NOT help

- **Your mic is far away (60 cm).** A booster amplifies the room as
  much as your voice. Move to 15 cm first.
- **Your room is noisy.** Fan, keyboard, street — the booster makes all
  of it +25 dB louder too. Fix the room or switch to a dynamic mic.
- **Your mic is a condenser.** See rule 1. It will not work, and you
  risk damaging nothing but your patience — the mic simply will not get
  power.
- **Your interface preamp is already clean and loud enough.** If v3
  Clear Peak already makes you loud and clear, a booster adds nothing
  except a box to lose.
- **You are on USB.** No XLR, no phantom, no booster. Software +
  distance is the whole answer.

## See also

- `amplifiers/hardware-boosters.md` — the full booster guide
- `docs/MIC-BUYING-GUIDE.md` — SM7B trap, budget tiers, mic pairing
- `boosters/gain-staging.md` — where the booster sits in the gain chain
- `docs/QUICK-COMPARE.md` — which preset to use after adding a booster
