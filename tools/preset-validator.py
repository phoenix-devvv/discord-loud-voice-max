#!/usr/bin/env python3
"""Preset Validator - validates ANY Equalizer APO config.txt in this repo.

Run from anywhere:
    python3 tools/preset-validator.py            # scans all known presets
    python3 tools/preset-validator.py v6/config-v6-ADVANCED.txt
    python3 tools/preset-validator.py --root <repo-dir>
    python3 tools/preset-validator.py --strict   # warnings become failures

Rules:
  FAIL (hard - breaks CI):
    - missing `Device: Microphone` (non-comment line)
    - missing `Device: all` (non-comment line), or `Device: all` before `Device: Microphone`
    - unparseable `Preamp:` line
    - Preamp total > +24 dB, or < -10 dB
    - Filter line missing Fc or Hz
    - PK filter missing Gain
    - Filter Q present and <= 0 or > 50
    - Filter Fc outside 20-20000 Hz
    - max EQ boost > +12 dB
    - effective limiter Output/Ceiling > -0.1 dB (e.g. -0.05, 0, +1)
  WARNING (soft - passes, but flagged):
    - no limiter ceiling found (Output/Ceiling). Community EQ-only presets
      (01, 02, 05, 06) and the +16 dB boost have no limiter BY DESIGN,
      so this is a warning, not a fail.
    - Output exactly -0.1 dB (at the limit, no headroom margin)
    - max EQ boost > +8 dB
    - Preamp total > +20 dB
    - no Filter lines (preamp-only preset)
    - Preamp total < 0 dB (headroom preset, intentional)
    - no Preamp lines at all

Limiter-ceiling parsing: VST settings in this repo are documented in
comment lines (the Editor writes the real VST lines), so the parser scans
ALL lines for structured patterns only:
  - `LoudMax ... Output -X dB`        (e.g. "LoudMax64.dll - Threshold -22 dB, Output -0.4 dB")
  - `LoudMax ... Output is -X dB`     (v1 wording: "Check LoudMax is last and Output is -0.3 dB")
  - `ReaLimit ... Ceiling -X dB`
Lines containing "above" ("Do NOT raise Output above -1.0 dB") are ignored:
they are instructions, not settings. Effective ceiling = the highest
(least negative) value found, because that is the ceiling the limiter
actually enforces. Exit code: 0 if no FAILs, 1 if any FAIL.
"""
import argparse
import pathlib
import re
import sys

# ---------------------------------------------------------------- rules
MAX_PREAMP_TOTAL = 24.0
MIN_PREAMP_TOTAL = -10.0
WARN_PREAMP_TOTAL = 20.0
MAX_EQ_BOOST = 12.0
WARN_EQ_BOOST = 8.0
MAX_OUTPUT_DB = -0.1  # ceiling must be <= -0.1 dB (more negative is safer)
MAX_Q = 50.0
MIN_FC_HZ = 20.0
MAX_FC_HZ = 20000.0

PREAMP_RE = re.compile(r"^Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)
FILTER_RE = re.compile(r"^Filter\s*\d*\s*:\s*ON\s+(\S+)", re.IGNORECASE)
FC_RE = re.compile(r"Fc\s+(\d+(?:\.\d+)?)\s*Hz", re.IGNORECASE)
GAIN_RE = re.compile(r"Gain\s*([+-]?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)
Q_RE = re.compile(r"\bQ\s+(\d+(?:\.\d+)?)", re.IGNORECASE)
OUTPUT_RE = re.compile(r"Output\s+(-?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)
OUTPUT_IS_RE = re.compile(r"Output\s+is\s+(-?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)
CEILING_RE = re.compile(r"Ceiling\s+(-?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)

# Default scan list, relative to repo root.
DEFAULT_FILES = [
    "config.txt",
    "v2/config-v2-MAX-PLUS.txt",
    "v3/config-v3-CLEAR-PEAK.txt",
    "v4/config-v4-ULTRA-LOUD.txt",
    "v5/config-v5-MAXIMUM-LOUD.txt",
    "v6/config-v6-ADVANCED.txt",
    "ultimate/presets/01-clear-peak/config.txt",
    "ultimate/presets/02-max-loud/config.txt",
    "ultimate/presets/03-broadcast-radio/config.txt",
    "ultimate/presets/04-gaming-shout/config.txt",
    "ultimate/presets/05-quiet-mic-whisper/config.txt",
    "ultimate/presets/06-deep-warm-bass/config.txt",
    "ultimate/presets/07-crisp-studio-air/config.txt",
    "ultimate/presets/08-ultra-loud-clear/config.txt",
    "ultimate/presets/09-maximum-loudness/config.txt",
    "ultimate/presets/10-advanced-smart/config.txt",
    "community/01-clean-voice/config.txt",
    "community/02-dialogue-clarity/config.txt",
    "community/03-mic-boost-16db/config.txt",
    "community/04-rnnoise-noise-first/config.txt",
    "community/05-hum-removal-50hz/config.txt",
    "community/06-hum-removal-60hz/config.txt",
]


def find_ceiling_values(text_lines):
    """Return list of limiter Output/Ceiling values found in structured lines."""
    values = []
    for raw in text_lines:
        line = raw.strip()
        if "above" in line.lower():
            continue  # instruction prose, not a setting
        if "LoudMax" in line:
            m = OUTPUT_RE.search(line)
            if m:
                values.append(float(m.group(1)))
                continue
            m = OUTPUT_IS_RE.search(line)
            if m:
                values.append(float(m.group(1)))
        if "ReaLimit" in line:
            m = CEILING_RE.search(line)
            if m:
                values.append(float(m.group(1)))
    return values


def validate_file(path):
    """Validate one config file. Returns dict with numbers, fails, warnings."""
    result = {
        "path": str(path),
        "preamp_total": None,
        "preamp_lines": [],
        "filter_count": 0,
        "max_eq_boost": None,
        "ceiling": None,
        "ceiling_values": [],
        "fails": [],
        "warnings": [],
    }
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        result["fails"].append("file not found")
        return result
    except OSError as exc:
        result["fails"].append(f"cannot read file: {exc}")
        return result

    raw_lines = text.splitlines()
    # Non-comment lines drive Device / Preamp / Filter checks.
    lines = [ln.strip() for ln in raw_lines if ln.strip() and not ln.strip().startswith("#")]

    # --- Device lines ---
    device_mic_idx = next((i for i, ln in enumerate(lines) if ln.startswith("Device:") and "Microphone" in ln), None)
    device_all_idx = next((i for i, ln in enumerate(lines) if ln.startswith("Device:") and ln.strip() == "Device: all"), None)
    if device_mic_idx is None:
        result["fails"].append("missing 'Device: Microphone'")
    if device_all_idx is None:
        result["fails"].append("missing 'Device: all'")
    elif device_mic_idx is not None and device_all_idx < device_mic_idx:
        result["fails"].append("'Device: all' appears before 'Device: Microphone'")

    # --- Preamp lines ---
    preamps = []
    for ln in lines:
        if ln.startswith("Preamp:"):
            m = PREAMP_RE.match(ln)
            if not m:
                result["fails"].append(f"unparseable Preamp line: {ln}")
            else:
                preamps.append(float(m.group(1)))
    result["preamp_lines"] = preamps
    if preamps:
        total = sum(preamps)
        result["preamp_total"] = total
        if total > MAX_PREAMP_TOTAL:
            result["fails"].append(f"Preamp total +{total:.1f} dB exceeds +{MAX_PREAMP_TOTAL:.0f} dB")
        if total < MIN_PREAMP_TOTAL:
            result["fails"].append(f"Preamp total {total:.1f} dB below {MIN_PREAMP_TOTAL:.0f} dB")
        if total > WARN_PREAMP_TOTAL:
            result["warnings"].append(f"Preamp total +{total:.1f} dB above +{WARN_PREAMP_TOTAL:.0f} dB (very hot)")
        if total < 0:
            result["warnings"].append(f"Preamp total {total:.1f} dB is negative (headroom preset)")
    else:
        result["warnings"].append("no Preamp lines (EQ-only / utility preset)")

    # --- Filter lines ---
    max_boost = None
    filter_count = 0
    for ln in lines:
        if not ln.startswith("Filter"):
            continue
        filter_count += 1
        m_type = FILTER_RE.match(ln)
        if not m_type:
            result["fails"].append(f"unparseable Filter line: {ln}")
            continue
        ftype = m_type.group(1).upper()
        if "Fc" not in ln or "Hz" not in ln:
            result["fails"].append(f"Filter missing Fc/Hz: {ln}")
            continue
        m_fc = FC_RE.search(ln)
        if m_fc:
            fc = float(m_fc.group(1))
            if fc < MIN_FC_HZ or fc > MAX_FC_HZ:
                result["fails"].append(f"Filter Fc {fc} Hz outside {MIN_FC_HZ:.0f}-{MAX_FC_HZ:.0f} Hz: {ln}")
        m_gain = GAIN_RE.search(ln)
        if ftype in ("PK", "PEQ"):
            if not m_gain:
                result["fails"].append(f"PK filter missing Gain: {ln}")
            else:
                g = float(m_gain.group(1))
                if max_boost is None or g > max_boost:
                    max_boost = g
        elif m_gain:
            g = float(m_gain.group(1))
            if max_boost is None or g > max_boost:
                max_boost = g
        m_q = Q_RE.search(ln)
        if m_q:
            q = float(m_q.group(1))
            if q <= 0 or q > MAX_Q:
                result["fails"].append(f"Filter Q {q} outside 0-{MAX_Q:.0f}: {ln}")
    result["filter_count"] = filter_count
    result["max_eq_boost"] = max_boost
    if filter_count == 0:
        result["warnings"].append("no Filter lines (preamp-only preset)")
    if max_boost is not None:
        if max_boost > MAX_EQ_BOOST:
            result["fails"].append(f"max EQ boost +{max_boost:.1f} dB exceeds +{MAX_EQ_BOOST:.0f} dB")
        elif max_boost > WARN_EQ_BOOST:
            result["warnings"].append(f"max EQ boost +{max_boost:.1f} dB above +{WARN_EQ_BOOST:.0f} dB")

    # --- Limiter ceiling (scans ALL lines incl. comments, structured only) ---
    values = find_ceiling_values(raw_lines)
    result["ceiling_values"] = values
    if values:
        ceiling = max(values)  # least negative = enforced ceiling
        result["ceiling"] = ceiling
        if ceiling > MAX_OUTPUT_DB:
            result["fails"].append(
                f"limiter Output/Ceiling {ceiling:.2f} dB is above {MAX_OUTPUT_DB:.1f} dB (no clipping headroom)"
            )
        elif ceiling == MAX_OUTPUT_DB:
            result["warnings"].append("limiter Output exactly -0.1 dB (at the limit, no margin)")
    else:
        result["warnings"].append("no limiter ceiling found (no LoudMax Output / ReaLimit Ceiling)")

    return result


def status_of(result, strict=False):
    if result["fails"]:
        return "FAIL"
    if strict and result["warnings"]:
        return "FAIL (strict: warnings)"
    if result["warnings"]:
        return "PASS (warnings)"
    return "PASS"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate Equalizer APO config.txt presets.")
    parser.add_argument("paths", nargs="*", help="config files to validate (default: all known presets)")
    parser.add_argument("--root", default=None, help="repo root (default: parent of tools/)")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = parser.parse_args(argv)

    if args.root:
        root = pathlib.Path(args.root)
    else:
        root = pathlib.Path(__file__).resolve().parent.parent

    if args.paths:
        targets = [pathlib.Path(p) if pathlib.Path(p).is_absolute() else root / p for p in args.paths]
    else:
        targets = [root / rel for rel in DEFAULT_FILES]

    print("=== Preset Validator ===")
    print(f"Repo root: {root}")
    print(f"Files checked: {len(targets)}")
    print()
    n_pass = n_warn = n_fail = 0
    for target in targets:
        try:
            rel = target.relative_to(root)
        except ValueError:
            rel = target
        r = validate_file(target)
        status = status_of(r, strict=args.strict)
        if status == "FAIL" or status.startswith("FAIL"):
            n_fail += 1
        elif status.startswith("PASS (warnings)"):
            n_warn += 1
        else:
            n_pass += 1
        pre = f"{r['preamp_total']:+.0f} dB" if r["preamp_total"] is not None else "n/a"
        flt = str(r["filter_count"])
        eq = f"+{r['max_eq_boost']:.0f} dB" if r["max_eq_boost"] is not None else "n/a"
        ceil = f"{r['ceiling']:.2f} dB" if r["ceiling"] is not None else "none"
        print(f"[{status}] {rel}")
        print(f"    Preamp total: {pre} | Filters: {flt} | Max EQ: {eq} | Limiter ceiling: {ceil}")
        for f in r["fails"]:
            print(f"    FAIL: {f}")
        for w in r["warnings"]:
            print(f"    warn: {w}")
    print()
    print(f"Summary: {n_pass} PASS clean, {n_warn} PASS with warnings, {n_fail} FAIL, out of {len(targets)} files")
    if n_fail:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
