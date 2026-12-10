# PRESET GUIDE — How to choose, test, and fix it

## How to choose in 10 seconds

- **Don't know?** Use **01 Clear Peak**. It works for 90% of people.
- **Want loudest, don't care if squashed?** Use **02 Max Loud**.
- **Hosting / talking a lot?** Use **03 Broadcast Radio**.
- **Gaming and shouting?** Use **04 Gaming Shout**.
- **Mic is very quiet / far away?** Use **05 Quiet Mic / Whisper** — quiet room only.
- **Deep voice?** Use **06 Deep Warm Bass**.
- **Recording / streaming?** Use **07 Crisp Studio Air**.

## Loudness levels

- Medium: LoudMax -8 dB
- Loud: LoudMax -12 dB
- Max: LoudMax -15 dB
Output always -1.0 dB (except 02, which is -0.1 dB by design).

## Test checklist — do this for any preset

1. Discord > Voice & Video > Mic Test
2. Whisper — should be audible, not silent
3. Normal talk — should be loud and clear, no crackle
4. Shout / laugh — should stay loud, not distort or cut out
5. Say "ssss" / "shhh" — should not pierce or hiss
6. Stay silent 3 seconds — should be silent, no fan / hiss
7. Ask a friend: "Loud and clear, or too loud / distorted?"

## Fix it — troubleshooting table

| Problem | Fix in order |
|---|---|
| Crackles on loud words | Lower first Preamp by 2 dB. Then lower Windows Mic Boost. Never raise LoudMax Output. |
| Hisses / esses pierce | Lower TDR Nova de-esser threshold to -24 dB, raise ratio to 4:1. |
| Fan / keyboard loud | ReaFIR profile again in silence, raise ReaGate to -40 dB, lower OTT Depth. |
| Quiet words cut off | Lower ReaGate to -50 dB. |
| Sounds squashed / pumping | Lower ReaComp ratio by 1, raise Attack to 8-10 ms, lower OTT Depth. |
| Sounds thin | Lower HP filter to 70 Hz, raise 120 Hz band to +3 dB, use 06 Deep Warm. |
| Sounds muddy / boomy | Lower 120-180 Hz bands by 2 dB, raise HP to 90 Hz. |
| Discord turns you down | AGC must be OFF. Audio Subsystem must be Legacy, not Experimental. |
| No effect at all | Equalizer APO installed on Capture device? Configurator > Capture > tick mic only. On Win 11 24H2+, tick LFX/GFX in Troubleshooting. Restart Discord. |
| Mic not in Configurator | Use Voicemeeter fallback below. |

## Voicemeeter fallback — if Equalizer APO can't attach to your mic

1. Install Voicemeeter Banana (free, vb-audio.com) + VB-CABLE
2. Mic → Voicemeeter Hardware Input 1, gain +12 dB, compressor ON
3. Discord Input Device = "Voicemeeter Output (VB-Audio)"
4. Use the same EQ / compressor values from your chosen preset, in Voicemeeter's built-in EQ / comp.

## Mic distance — free loudness

Move mic from 60 cm to 15 cm from your mouth = ~+12 dB louder, no extra noise. This is the cleanest gain there is. Do this before raising any slider.

## Discord settings — all presets

- Input Device: your mic (same one ticked in Configurator)
- Input Volume: 100%
- Input Sensitivity: Auto OFF, slider low
- Noise Suppression: OFF
- Echo Cancellation: OFF
- Automatic Gain Control: OFF
- Audio Subsystem: Legacy
