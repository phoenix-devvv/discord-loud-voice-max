# Mic Buying Guide — which mic works best with these presets

Built 2026-12-10. This repo's presets can make almost any mic louder, but they
cannot fix the wrong mic. A loud preset on a noisy mic just makes loud noise.
Buy the mic for your room and your voice first, then pick the preset that
matches it.

Rule that beats every purchase: **move the mic to 15 cm from your mouth**
before you buy anything. 60 cm → 15 cm is about +12 dB of clean gain, free.
See `boosters/mic-distance-gain.md`. If you are still too quiet at 15 cm,
then spend money — in this order: distance → preset → interface gain →
hardware booster → new mic.

Prices are deliberately not quoted here. Prices change by country, store, and
sale. Check the manufacturer's page or a current retailer before buying.
Gain figures are manufacturer specs, not prices.

## The three mic types, in plain language

### 1. USB mics — plug straight into the PC

Examples: Blue Yeti, HyperX QuadCast, Elgato Wave 3, Rode NT-USB Mini,
Samson Q2U (USB mode).

- **How they work:** the mic, the preamp, and the analogue-to-digital
  converter are all inside the mic. Windows sees it as a sound device.
- **Good for Discord:** yes. No interface to buy, no phantom power to
  worry about, and the gain knob is on the mic.
- **Limits:** you cannot use an inline hardware booster (Cloudlifter,
  FetHead, Dynamite — see `amplifiers/hardware-boosters.md`). There is no
  XLR and no phantom power. All extra loudness must come from software
  (Equalizer APO presets in this repo) and distance.
- **Watch out for:** the built-in gain knob. If it is already at maximum
  and you are still quiet, the mic is not the problem — distance and the
  preset are. Do not buy a second USB mic hoping for more gain; buy a
  closer mic position first.

### 2. XLR dynamic mics — the Discord workhorse

Examples: Shure SM58, Shure SM7B, Rode PodMic, Samson Q2U (XLR mode).

- **How they work:** they need an audio interface (for example a Focusrite
  Scarlett Solo / 2i2, or a mixer) between the mic and the PC. The interface
  supplies the preamp gain.
- **Good for Discord:** the best choice for most people. Dynamics reject
  room noise, keyboard clicks, and fan hum far better than condensers.
  That is exactly what you want when a preset adds +25 to +58 dB — it
  amplifies whatever the mic hears, so a mic that hears less room noise
  wins.
- **The SM7B trap:** the SM7B is famously quiet. It needs a lot of clean
  interface gain, and many cheap interfaces run out. If you own an SM7B
  and you are quiet at maximum interface gain, you do not need a louder
  preset — you need an inline booster (+25 to +28 dB, see
  `amplifiers/hardware-comparison.md`) or a stronger interface. Adding
  v5 Maximum Loudness on top of a noisy maxed-out interface preamp just
  makes loud hiss.
- **SM58 / PodMic:** much louder than an SM7B for the same interface gain.
  Most people do not need a booster with these at all.

### 3. XLR condenser mics — sensitive, and that is the problem

Examples: Audio-Technica AT2020 (XLR), Rode NT1, Blue Bluebird.

- **How they work:** they need 48V phantom power from the interface, and
  they hear everything — your voice, the fan, the keyboard, the street.
- **Good for Discord:** only in a quiet, treated room. In a normal bedroom
  with a fan on, a condenser + a loud preset is a noise machine.
- **Never put a hardware booster in front of a condenser.** Boosters
  consume the phantom power to run themselves and do not pass it through
  to the mic. See `amplifiers/hardware-boosters.md`, rule 1.
- **If you already own one:** use v3 Clear Peak, keep the mic close
  (15 cm), use a noise gate (ReaGate −45 dB) and ReaFIR/RNNoise first in
  the chain, and do not use v5. A condenser does not need +58 dB — it
  was already loud.

## Budget tiers — what to buy at each level

### Under $50 — fix what you have

- Do not buy a new mic yet. Spend $0: move the mic to 15 cm, use v3
  Clear Peak, set Windows mic input to 100%.
- If you must buy something: a cheap boom arm or desk stand that lets the
  mic sit 15 cm from your mouth beats a new $40 mic at 60 cm.
- A headset mic in this tier is fine for Discord, but it will never sound
  like a desk mic — the capsule is small and it sits far from your mouth
  relative to its size. Pair it with preset 05 Quiet Mic / Whisper only
  in a quiet room, and expect more noise than a desk mic.

### $50–$150 — the sweet spot for Discord

- **Best all-rounder:** a USB mic in this range (HyperX QuadCast,
  Elgato Wave 3, Blue Yeti) or an XLR dynamic (Shure SM58, Rode PodMic)
  + a basic interface. Either path works; pick USB if you want zero
  extra boxes, XLR dynamic if your room is noisy.
- **Samson Q2U is the cheat code in this tier:** it has both USB and XLR,
  so you can start on USB today and move to XLR + interface later without
  buying a second mic.
- Pair with: v3 Clear Peak daily, v4 Ultra Loud Clear when you want more.

### $150+ — only if the room and the chain are already right

- **Shure SM7B:** buy it only if you also budget for an interface with
  strong clean gain and/or an inline booster (+25 to +28 dB). The mic
  alone, on a weak interface, will be quieter than a $100 USB mic.
- **Rode NT1 / AT2020 XLR:** buy only for a quiet room. In a noisy room,
  spend the money on a dynamic mic instead.
- Pair with: v3 Clear Peak after adding a booster (you already have
  +28 dB in hardware — v5 on top will clip), or v4 if you have no booster
  and the interface gain is clean.

## Which preset to pair with each mic

| Mic type | Start here | If still quiet | Do NOT use |
|---|---|---|---|
| USB mic (Yeti / QuadCast / Wave 3) | v3 Clear Peak, mic at 15 cm | v4 Ultra Loud Clear | v5 as a daily preset — it amplifies USB self-noise |
| XLR dynamic, loud (SM58 / PodMic) | v3 Clear Peak | v4 Ultra Loud Clear | Hardware booster — you do not need one |
| XLR dynamic, quiet (SM7B) | Interface gain up, then v3 | Inline booster (+25–28 dB), then v3 | v5 before the booster — it amplifies interface hiss |
| XLR condenser (AT2020 / NT1) | v3 Clear Peak, gate −45 dB | Move mic closer, treat the room | v5, OTT above 30% — noise becomes the voice |
| Headset mic | Preset 05 Quiet Mic / Whisper | v3 Clear Peak | v4 / v5 — headset capsules distort first |
| Laptop built-in mic | Do not use for Discord | Buy any mic above | Any loud preset — it will be loud noise |

## What NOT to buy for Discord loudness

1. **A second mic because the first was "too quiet."** Check distance
   (15 cm), Windows input (100%), Configurator capture tick, and the
   preset first. Most "quiet mic" reports are a 60 cm mic, not a bad mic.
2. **A condenser for a noisy room.** Sensitivity is not loudness. It hears
   the fan at +58 dB too.
3. **A "gaming" mic with no gain control and no spec sheet.** If the
   listing does not say dynamic or condenser, USB or XLR, do not buy it
   for this purpose.
4. **A hardware booster for a USB mic.** It has no XLR input and no
   phantom power. It physically cannot connect. See
   `amplifiers/hardware-boosters.md`.
5. **A cheap interface with weak preamps for an SM7B.** The SM7B + a weak
   interface + a booster costs more than the SM7B + a good interface.
   Budget the chain, not just the mic.
6. **Any mic promising "studio sound" with no pop filter or shock mount
   in the box.** Plosives ("p", "b") at +48 dB will pump the compressor
   on every word. A $10 pop filter is part of the mic purchase.

## Before you buy — 2-minute check

1. Mic at 15 cm, pop filter on.
2. Windows mic input 100%, no Microphone Boost above +20 dB unless needed.
3. Equalizer APO on the capture device, v3 Clear Peak loaded.
4. Discord Mic Test: whisper, normal, shout.
5. If whisper is audible and normal is loud and clear, you do not need a
   new mic. If normal is still quiet with clean sound, you need gain
   (interface / booster). If normal is loud but hissy, you need less
   noise (dynamic mic, closer mic, quieter room) — not a louder mic.

## See also

- `amplifiers/hardware-boosters.md` — when a booster helps, and the
  dynamic/ribbon-only rule
- `amplifiers/hardware-comparison.md` — Cloudlifter vs FetHead vs
  Dynamite vs Klark Teknik CT-1
- `boosters/mic-distance-gain.md` — the free +12 dB
- `docs/QUICK-COMPARE.md` — every preset in one table
- `docs/SAFETY.md` — do not deafen your friends
