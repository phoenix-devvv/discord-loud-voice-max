#!/usr/bin/env python3
"""Gain Calculator - microphone distance + gain staging + preset picker.
Run: python3 gain-calculator.py
No dependencies. Uses inverse square law: change dB = 20*log10(old/new).
"""
import math

def distance_gain(old_cm, new_cm):
    return 20 * math.log10(old_cm / new_cm)

def main():
    print("=== Discord Loud Voice - Gain Calculator ===")
    print()
    print("Distance gain (free, clean):")
    for old, new in [(60, 30), (60, 15), (60, 7.5), (30, 15), (40, 10)]:
        print(f"  {old} cm -> {new} cm: +{distance_gain(old, new):.1f} dB")
    print()
    print("Preset loudness (perceived, over raw mic):")
    presets = [
        ("v1 MAX", 30), ("v2 MAX PLUS", 40), ("v3 CLEAR PEAK", 25),
        ("v4 ULTRA LOUD CLEAR", 48), ("v5 MAXIMUM LOUDNESS", 58),
        ("Cloudlifter CL-1 (hardware)", 25), ("FetHead (hardware)", 27),
        ("Dynamite DM-1 (hardware)", 28),
    ]
    for name, db in presets:
        print(f"  {name:28} ~+{db} dB")
    print()
    print("Example: mic at 60 cm, v5 preset, move to 15 cm")
    print(f"  Distance gain: +{distance_gain(60, 15):.1f} dB")
    print(f"  v5 gain: +58 dB")
    print(f"  Total perceived: ~+70 dB drive, capped at -0.3 dB ceiling")
    print("  -> You can switch v5 -> v3 and still be as loud as v5 was at 60 cm, but cleaner.")
    print()
    print("Preset picker:")
    print("  Daily, loud + clear: v3 Clear Peak")
    print("  Louder, still clear: v4 Ultra Loud Clear")
    print("  Maximum: v5 Maximum Loudness")
    print("  Dynamic mic, quiet at max interface gain: hardware booster + v3")
    print()
    # Self-test
    assert abs(distance_gain(60, 15) - 12.04) < 0.01
    assert abs(distance_gain(60, 30) - 6.02) < 0.01
    print("Self-test: PASS (60->15 cm = +12.0 dB, 60->30 cm = +6.0 dB)")

if __name__ == "__main__":
    main()
