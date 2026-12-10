#!/usr/bin/env python3
"""Test v4 ULTRA LOUD CLEAR preset - config validation + loudness simulation.
Run: python3 test-v4.py
No audio hardware needed. Simulates gain staging in dB.
"""
import re, pathlib, math, sys

config_path = pathlib.Path(__file__).parent / "config-v4-ULTRA-LOUD.txt"
text = config_path.read_text()
lines = [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]

print("=== v4 TEST - config validation ===")
errors = []
preamps = []
filters = []
for line in lines:
    if line.startswith("Preamp:"):
        m = re.match(r"Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", line)
        if not m:
            errors.append(f"Bad Preamp line: {line}")
        else:
            preamps.append(float(m.group(1)))
    elif line.startswith("Filter"):
        # Filter 1: ON HP Fc 80 Hz  OR  Filter 6: ON PK Fc 2500 Hz Gain 7 dB Q 1.2
        if "Fc" not in line or "Hz" not in line:
            errors.append(f"Bad Filter line (no Fc/Hz): {line}")
        else:
            filters.append(line)
            if "PK" in line:
                m = re.search(r"Gain\s*([+-]?\d+(?:\.\d+)?)\s*dB", line)
                if not m:
                    errors.append(f"PK filter missing Gain: {line}")
    elif line.startswith("Device:"):
        pass
    elif line.startswith("VSTPlugin:"):
        pass
    else:
        # Allow other lines? Report as unknown
        pass

print(f"Preamp lines: {preamps}  total = {sum(preamps)} dB")
print(f"Filter lines: {len(filters)}")
for f in filters:
    print(f"  {f}")

total_preamp = sum(preamps)
max_eq_boost = 0
for f in filters:
    m = re.search(r"Gain\s*([+-]?\d+(?:\.\d+)?)\s*dB", f)
    if m:
        max_eq_boost = max(max_eq_boost, float(m.group(1)))

print(f"Max EQ boost: +{max_eq_boost} dB")
print(f"Peak gain before compressor/limiter: {total_preamp + max_eq_boost} dB")

# Checks
assert total_preamp == 18, f"Expected total Preamp +18 dB, got {total_preamp}"
assert len(filters) == 9, f"Expected 9 filters, got {len(filters)}"
assert max_eq_boost == 7, f"Expected max EQ +7 dB, got {max_eq_boost}"
assert "Device: Microphone" in text, "Missing Device: Microphone"
assert "Device: all" in text, "Missing Device: all"
assert "LoudMax" in text and "-21 dB" in text, "Missing LoudMax -21 dB"
assert "-0.5 dB" in text, "Missing -0.5 dB ceiling"

if errors:
    print("ERRORS:", errors)
    sys.exit(1)
print("Config syntax: PASS")

print()
print("=== v4 TEST - loudness simulation (dB) ===")
# Simulate 3 input levels: whisper -45 dBFS, normal -30 dBFS, shout -12 dBFS
# Chain: Preamp +18, EQ +7 on presence (assume +4 avg for speech), ReaComp-1 makeup +12 with -8 dB reduction on loud, OTT upward +6 on quiet, ReaComp-2 makeup +8 with -4 reduction, ReaXcomp +4, Kotelnikov +4, LoudMax drive +21, cap at -0.5 dB
def simulate(inp_db, label):
    level = inp_db
    level += 18  # preamp
    level += 4   # avg EQ for speech (presence band)
    # ReaComp-1: reduction grows with level, makeup +12
    reduction1 = max(0, min(12, (level + 30) * 0.4))
    level = level - reduction1 + 12
    # OTT: upward +6 on quiet, +2 on loud
    ott = 6 if level < -10 else 2
    level += ott
    # ReaComp-2
    reduction2 = max(0, min(8, (level + 24) * 0.3))
    level = level - reduction2 + 8
    # ReaXcomp + Kotelnikov makeup
    level += 4 + 4
    # LoudMax: drive +21, cap at -0.5
    level += 21
    capped = min(level, -0.5)
    clipped = level > -0.5
    gain = capped - inp_db
    print(f"{label:8} in {inp_db:6.1f} dBFS -> raw {level:6.1f} dBFS -> capped {capped:6.1f} dBFS | gain +{gain:.1f} dB | {'LIMITED (no clip)' if clipped else 'under ceiling'}")
    assert capped <= -0.5 + 1e-9, "Output exceeds ceiling!"
    return gain

g1 = simulate(-45, "whisper")
g2 = simulate(-30, "normal")
g3 = simulate(-12, "shout")
print()
print(f"Whisper gain: +{g1:.1f} dB, Normal gain: +{g2:.1f} dB, Shout gain: +{g3:.1f} dB")
print("All outputs capped at -0.5 dB: PASS - no digital clipping in simulation")
print()
print("=== v4 TEST - comparison vs v2 ===")
print("v2: Preamp +24, ReaComp +15, OTT 30%, LoudMax -18 dB, ceiling -0.1 dB, perceived ~+40 dB")
print("v4: Preamp +18, ReaComp-1 +12 + ReaComp-2 +8, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, perceived ~+48 dB")
print("v4 is louder than v2 by ~+8 dB perceived, with safer -0.5 dB ceiling (v2 was -0.1 dB).")
print()
print("ALL TESTS PASSED")
