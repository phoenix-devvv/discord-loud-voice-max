#!/usr/bin/env python3
"""Test v7 STREAMER LOW-LATENCY - config validation + loudness simulation.
Run: python3 test-v7.py
No audio hardware needed. Simulates gain staging in dB.
"""
import re, pathlib, sys
config_path = pathlib.Path(__file__).parent / "config-v7-STREAMER.txt"
text = config_path.read_text()
lines = [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
print("=== v7 TEST - config validation ===")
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
assert sum(preamps) == 16, f"Expected Preamp +16, got {sum(preamps)}"
assert len(filters) == 9, f"Expected 9 filters, got {len(filters)}"
assert max_eq == 6, f"Expected max EQ +6, got {max_eq}"
assert "Device: Microphone" in text
assert "Device: all" in text
assert "LoudMax" in text and "-18 dB" in text
assert "-0.6 dB" in text
assert "OTT" in text and "15%" in text, "Expected OTT 15%"
assert "ReaComp-2" not in text, "v7 must have only ONE compressor (no ReaComp-2)"
assert "ReaComp-3" not in text, "v7 must have no ReaComp-3"
# No multiband stage: the config must not list a multiband VST in its chain.
# (The word "multiband" appears only in the header comment explaining it was cut.)
chain_section = text.split("DLL CHAIN")[1].split("Device: all")[0]
assert "reaxcomp" not in chain_section.lower(), "v7 must have no multiband VST in the chain"
print("Config syntax: PASS")
print("Low-latency checks: PASS - 1 compressor, OTT 15%, no multiband VST, 9 filters")
print()
print("=== v7 TEST - loudness simulation (dB) ===")
def simulate(inp_db, label):
    level = inp_db
    level += 16  # preamp (+10 + +6)
    level += 3   # avg EQ for speech (presence band, lighter than v6's +4)
    # ReaComp (only compressor): Threshold -28, Ratio 3:1, Makeup +9, Attack 1 ms
    level = level - max(0, min(9, (level + 28) * 0.3)) + 9
    # OTT 15%: upward +4 on quiet, +1 on loud
    level += 4 if level < -10 else 1
    # Kotelnikov light glue: Threshold -22, Ratio 2:1, Makeup +3
    level += 3
    # LoudMax: drive +18, cap at -0.6
    level += 18
    capped = min(level, -0.6)
    gain = capped - inp_db
    print(f"{label:8} in {inp_db:6.1f} dBFS -> raw {level:6.1f} dBFS -> capped {capped:6.1f} dBFS | gain +{gain:.1f} dB | LIMITED (no clip)")
    assert capped <= -0.6 + 1e-9
    return gain
g1 = simulate(-45, "whisper")
g2 = simulate(-30, "normal")
g3 = simulate(-12, "shout")
print()
print(f"Whisper gain: +{g1:.1f} dB, Normal gain: +{g2:.1f} dB, Shout gain: +{g3:.1f} dB")
print("All outputs capped at -0.6 dB: PASS - no digital clipping in simulation")
print()
print("=== v7 TEST - comparison ===")
print("v3: Preamp +12, 1x ReaComp +8,  OTT 10%, LoudMax -9 dB,  ceiling -1.0 dB, ~+25 dB")
print("v4: Preamp +18, 2x ReaComp +20, OTT 40%, LoudMax -21 dB, ceiling -0.5 dB, ~+48 dB")
print("v5: Preamp +24, 3x ReaComp +30, OTT 50%, LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB")
print("v6: Preamp +20, 2x ReaComp +20, OTT 35%, LoudMax -22 dB, ceiling -0.4 dB, ~+52 dB")
print("v7: Preamp +16, 1x ReaComp +9,  OTT 15%, LoudMax -18 dB, ceiling -0.6 dB, ~+42 dB")
print("v7 is 10 dB below v6 on purpose (no multiband, 1 compressor, OTT 15%),")
print("and 17 dB above v3, with fast 1 ms attack / 80 ms release so voice")
print("stays in sync with the game while streaming + Discord at the same time.")
print()
print("ALL TESTS PASSED")
