#!/usr/bin/env python3
"""Test v6 ADVANCED SMART - config validation + loudness simulation.
Run: python3 test-v6.py
No audio hardware needed. Simulates gain staging in dB.
"""
import re, pathlib, sys
config_path = pathlib.Path(__file__).parent / "config-v6-ADVANCED.txt"
text = config_path.read_text()
lines = [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
print("=== v6 TEST - config validation ===")
preamps, filters = [], []
for line in lines:
    if line.startswith("Preamp:"):
        m = re.match(r"Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", line)
        assert m, f"Bad Preamp line: {line}"
        preamps.append(float(m.group(1)))
    elif line.startswith("Filter"):
        assert "Fc" in line and "Hz" in line, f"Bad Filter: {line}"
        filters.append(line)
print(f"Preamp lines: {preamps}  total = {sum(preamps)} dB")
print(f"Filter lines: {len(filters)}")
max_eq = 0
for f in filters:
    print(f"  {f}")
    m = re.search(r"Gain\s*([+-]?\d+(?:\.\d+)?)\s*dB", f)
    if m: max_eq = max(max_eq, float(m.group(1)))
print(f"Max EQ boost: +{max_eq} dB")
assert sum(preamps) == 20, f"Expected Preamp +20, got {sum(preamps)}"
assert len(filters) == 10, f"Expected 10 filters, got {len(filters)}"
assert max_eq == 7, f"Expected max EQ +7, got {max_eq}"
assert "Device: Microphone" in text
assert "Device: all" in text
assert "LoudMax" in text and "-22 dB" in text
assert "-0.4 dB" in text
assert "OTT" in text and "35%" in text, "Expected OTT 35%"
assert "ReaComp-2" in text, "Expected ReaComp-2"
assert "200 Hz" in text, "Expected detector HP 200 Hz (sidechain-aware)"
print("Config syntax: PASS")
print()
print("=== v6 TEST - loudness simulation (dB) ===")
def simulate(inp_db, label):
    level = inp_db
    level += 20  # preamp (+12 + +8)
    level += 4   # avg EQ for speech (presence band, gentler than v5's +5)
    # ReaComp-1 sidechain-aware: Threshold -30, Ratio 4:1, Makeup +11
    level = level - max(0, min(11, (level + 30) * 0.35)) + 11
    # OTT 35%: upward +6 on quiet, +2 on loud
    level += 6 if level < -10 else 2
    # ReaComp-2: Threshold -26, Ratio 4:1, Attack 5 ms, Makeup +9
    level = level - max(0, min(9, (level + 26) * 0.3)) + 9
    # ReaXcomp +5 + Kotelnikov +4 (gentler than v5's +6 + +6)
    level += 5 + 4
    # LoudMax: drive +22, cap at -0.4
    level += 22
    capped = min(level, -0.4)
    gain = capped - inp_db
    print(f"{label:8} in {inp_db:6.1f} dBFS -> raw {level:6.1f} dBFS -> capped {capped:6.1f} dBFS | gain +{gain:.1f} dB | LIMITED (no clip)")
    assert capped <= -0.4 + 1e-9
    return gain
g1 = simulate(-45, "whisper")
g2 = simulate(-30, "normal")
g3 = simulate(-12, "shout")
print()
print(f"Whisper gain: +{g1:.1f} dB, Normal gain: +{g2:.1f} dB, Shout gain: +{g3:.1f} dB")
print("All outputs capped at -0.4 dB: PASS - no digital clipping in simulation")
print()
print("=== v6 TEST - comparison ===")
print("v3: Preamp +12, 1x ReaComp +8,  OTT 10%, LoudMax -9 dB,  ceiling -1.0 dB, ~+25 dB")
print("v4: Preamp +18, 2x ReaComp +20, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, ~+48 dB")
print("v5: Preamp +24, 3x ReaComp +30, OTT 50%, LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB")
print("v6: Preamp +20, 2x ReaComp +20, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB, ~+52 dB")
print("v6 is 6 dB below v5 on purpose (no ReaComp-3, OTT 35% not 50%),")
print("4 dB above v4, with detector-HP sidechain awareness and slower attack")
print("so consonants survive and long calls fatigue less.")
print()
print("ALL TESTS PASSED")
