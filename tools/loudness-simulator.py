#!/usr/bin/env python3
"""Loudness Simulator - Discord Loud Voice presets v3 / v4 / v5 (v6 if present).

What it does
------------
Takes an input level in dBFS (whisper / normal speech / shout) and runs it
through a preset's gain chain in dB, in the same order as the real chain:

    Preamp -> EQ (average speech boost) -> ReaComp(s) makeup
    -> OTT upward lift -> ReaXcomp + Kotelnikov makeup
    -> LoudMax drive -> brickwall cap at the preset ceiling

What it is NOT
--------------
A real DSP simulation. It does not process audio. It is a gain-staging
estimate in dB, using the same model as the repo's test-v4.py / test-v5.py
scripts. It proves the chain caps at the ceiling (no digital clipping in
the model) and shows how much quieter inputs gain the most. The only real
test is Discord Mic Test on your own mic.

Preset numbers (from the repo's own configs, 2026-12-10)
--------------------------------------------------------
v3 CLEAR PEAK:   Preamp +12, EQ avg +2, ReaComp 3:1 +8, OTT 10%,
                 ReaXcomp +2, LoudMax -9 dB, ceiling -1.0 dB, ~+25 dB perceived
v4 ULTRA LOUD:   Preamp +18, EQ avg +4, ReaComp-1 +12 + ReaComp-2 +8,
                 OTT 40%, ReaXcomp +4 + Kotelnikov +4, LoudMax -21 dB,
                 ceiling -0.5 dB, ~+48 dB perceived
v5 MAXIMUM:      Preamp +24, EQ avg +5, ReaComp-1 +14 + ReaComp-2 +10
                 + ReaComp-3 +6, OTT 50%, ReaXcomp +6 + Kotelnikov +6,
                 LoudMax -24 dB, ceiling -0.3 dB, ~+58 dB perceived

v6: if a v6 config exists at ../v6/config-v6*.txt it is parsed for its
Preamp total and LoudMax threshold / output and added as a preset.
If no v6 exists (the case today), v6 is listed as "not released" and
only v3 / v4 / v5 are simulated.

Usage
-----
    python3 loudness-simulator.py                  # table for all presets
    python3 loudness-simulator.py --preset v4      # v4 only
    python3 loudness-simulator.py --preset v5 --levels -45 -30 -12
    python3 loudness-simulator.py --levels -50 -20
    python3 loudness-simulator.py --preset v3 --levels -45
"""
import argparse
import pathlib
import re
import sys

# ---------------------------------------------------------------------------
# Preset definitions. "comp" is a list of (reduction_cap_dB, makeup_dB,
# reduction_factor) per ReaComp stage. Reduction grows with level, capped
# per stage. The factors match the repo's own test scripts: test-v4.py /
# test-v5.py use 0.4 for the first compressor and 0.3 for later stages.
# "stages" is the real chain order - OTT sits BETWEEN ReaComp-1 and
# ReaComp-2, and ReaXcomp + Kotelnikov sit between ReaComp-2 and
# ReaComp-3 (v5). Order matters because each reduction depends on the
# level at that point. "ott" is (quiet_lift_dB, loud_lift_dB) for the
# OTT depth of that preset. "extra" is ReaXcomp + Kotelnikov makeup
# combined. "drive" is -LoudMax threshold. "ceiling" is the LoudMax /
# ReaLimit output ceiling.
# ---------------------------------------------------------------------------
PRESETS = {
    "v3": {
        "name": "v3 CLEAR PEAK",
        "preamp": 12,
        "eq_avg": 2,
        "comp": [(12, 8, 0.4)],
        "comp_thresholds": [-24],
        "stages": ["comp0", "ott", "extra"],
        "ott": (2, 1),
        "extra": 2,
        "drive": 9,
        "ceiling": -1.0,
        "perceived": 25,
        "risk": "Low",
    },
    "v4": {
        "name": "v4 ULTRA LOUD CLEAR",
        "preamp": 18,
        "eq_avg": 4,
        "comp": [(12, 12, 0.4), (8, 8, 0.3)],
        "comp_thresholds": [-30, -24],
        "stages": ["comp0", "ott", "comp1", "extra"],
        "ott": (6, 2),
        "extra": 8,
        "drive": 21,
        "ceiling": -0.5,
        "perceived": 48,
        "risk": "Medium",
    },
    "v5": {
        "name": "v5 MAXIMUM LOUDNESS",
        "preamp": 24,
        "eq_avg": 5,
        "comp": [(14, 14, 0.4), (10, 10, 0.3), (6, 6, 0.3)],
        "comp_thresholds": [-32, -26, -20],
        "stages": ["comp0", "ott", "comp1", "extra", "comp2"],
        "ott": (8, 3),
        "extra": 12,
        "drive": 24,
        "ceiling": -0.3,
        "perceived": 58,
        "risk": "High",
    },
}

DEFAULT_LEVELS = [-45.0, -30.0, -12.0]
LEVEL_NAMES = {-45.0: "whisper", -30.0: "normal", -12.0: "shout"}


def label_for(level):
    """Best-effort label for a level; unknown levels get a generic label."""
    if level in LEVEL_NAMES:
        return LEVEL_NAMES[level]
    if level <= -40:
        return "whisper-like"
    if level <= -20:
        return "normal-like"
    return "shout-like"


def detect_v6():
    """Parse ../v6/config-v6*.txt if it exists. Returns a preset dict or None.

    Only Preamp total, LoudMax threshold and Output are read from the file.
    Everything else falls back to the v5 chain shape, and the preset is
    clearly marked as parsed-from-file so a wrong parse is visible.
    """
    v6_dir = pathlib.Path(__file__).resolve().parent.parent / "v6"
    if not v6_dir.is_dir():
        return None
    configs = sorted(v6_dir.glob("config-v6*.txt"))
    if not configs:
        return None
    text = configs[0].read_text(errors="ignore")
    preamps = [float(m) for m in re.findall(r"Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", text)]
    loudmax = re.search(r"LoudMax.*?Threshold\s*(-?\d+(?:\.\d+)?)\s*dB", text, re.S)
    output = re.search(r"Output\s*(-?\d+(?:\.\d+)?)\s*dB", text)
    if not preamps:
        return None
    preset = dict(PRESETS["v5"])
    preset["name"] = "v6 (parsed from %s)" % configs[0].name
    preset["preamp"] = int(sum(preamps))
    if loudmax:
        preset["drive"] = int(-float(loudmax.group(1)))
    if output:
        preset["ceiling"] = float(output.group(1))
    preset["perceived"] = None  # unknown until v6 is measured
    preset["risk"] = "Unknown - v6 not yet measured"
    return preset


def simulate(preset_key, preset, inp_db):
    """Run one input level through one preset's gain chain.

    Returns (raw_db, capped_db, gain_db, limited_bool).
    """
    level = inp_db
    level += preset["preamp"]
    level += preset["eq_avg"]
    for stage in preset["stages"]:
        if stage == "ott":
            ott_quiet, ott_loud = preset["ott"]
            level += ott_quiet if level < -10 else ott_loud
        elif stage == "extra":
            level += preset["extra"]
        elif stage.startswith("comp"):
            idx = int(stage[4:])
            cap, makeup, factor = preset["comp"][idx]
            threshold = preset["comp_thresholds"][idx]
            # Thresholds are negative dB (e.g. -32), so the amount over
            # threshold is (level - threshold), e.g. -16 - (-32) = +16 dB.
            # Same formula as the repo's test-v4.py / test-v5.py.
            reduction = max(0.0, min(float(cap), (level - threshold) * factor))
            level = level - reduction + makeup
        else:
            raise ValueError("unknown stage: %r" % stage)
    level += preset["drive"]
    raw = level
    capped = min(raw, preset["ceiling"])
    limited = raw > preset["ceiling"]
    gain = capped - inp_db
    return raw, capped, gain, limited


def print_table(available, preset_keys, levels):
    print("=== Discord Loud Voice - Loudness Simulator ===")
    print("Model: gain-staging estimate in dB, not real DSP.")
    print("Chain: Preamp -> EQ -> ReaComp-1 -> OTT -> ReaComp-2")
    print("       -> ReaXcomp+Kotelnikov -> ReaComp-3 (v5 only)")
    print("       -> LoudMax drive -> brickwall cap at ceiling.")
    print()
    for key in preset_keys:
        preset = available[key]
        perceived = ("~+%d dB" % preset["perceived"]) if preset["perceived"] else "not measured"
        print("--- %s | perceived %s | ceiling %.1f dB | distortion risk %s ---"
              % (preset["name"], perceived, preset["ceiling"], preset["risk"]))
        print("%-12s %10s %10s %10s %10s  %s" % (
            "input", "in dBFS", "raw dBFS", "out dBFS", "gain", "result"))
        for level in levels:
            raw, capped, gain, limited = simulate(key, preset, level)
            result = "LIMITED (no clip)" if limited else "under ceiling"
            print("%-12s %10.1f %10.1f %10.1f %+10.1f  %s" % (
                label_for(level), level, raw, capped, gain, result))
        print()
    print("Notes:")
    print("- Every output is capped at its preset ceiling, so in this model")
    print("  nothing clips digitally. Whisper gains the most; shouts gain")
    print("  the least, because the limiter holds them at the ceiling.")
    print("- If a preset crackles on your real mic, lower OTT first, then")
    print("  raise the LoudMax threshold (e.g. -24 dB -> -21 dB).")
    print("  Never raise LoudMax Output above the ceiling.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Simulate Discord Loud Voice presets (v3/v4/v5, v6 if present).")
    parser.add_argument("--preset", choices=["v3", "v4", "v5", "v6"],
                        help="Simulate one preset only (default: all).")
    parser.add_argument("--levels", type=float, nargs="+", default=DEFAULT_LEVELS,
                        help="Input levels in dBFS, e.g. --levels -45 -30 -12 "
                             "(default: -45 -30 -12).")
    parser.add_argument("--list", action="store_true",
                        help="List available presets and exit.")
    parser.add_argument("--all", action="store_true",
                        help="Simulate all available presets (the default).")
    args = parser.parse_args(argv)

    v6 = detect_v6()
    available = dict(PRESETS)
    if v6 is not None:
        available["v6"] = v6

    if args.list:
        for key, preset in available.items():
            perceived = ("~+%d dB" % preset["perceived"]) if preset["perceived"] else "not measured"
            print("%s: %s | perceived %s | ceiling %.1f dB | risk %s" % (
                key, preset["name"], perceived, preset["ceiling"], preset["risk"]))
        if v6 is None:
            print("v6: not released yet - no ../v6/config-v6*.txt found")
        return 0

    if args.preset:
        if args.preset == "v6" and v6 is None:
            print("v6 is not released yet: no ../v6/config-v6*.txt found.", file=sys.stderr)
            print("Available presets: v3, v4, v5.", file=sys.stderr)
            return 2
        keys = [args.preset]
    else:
        keys = [k for k in ("v3", "v4", "v5", "v6") if k in available]

    for level in args.levels:
        if level >= 0 or level < -80:
            print("Level %.1f dBFS is outside the sane range (-80 to 0). "
                  "Use e.g. -45 (whisper), -30 (normal), -12 (shout)." % level,
                  file=sys.stderr)
            return 2

    print_table(available, keys, args.levels)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
