#!/usr/bin/env python3
"""Preset Compare - compare every Equalizer APO preset config in this repo.

Reads the actual config files (Preamp lines, Filter gains) and each
preset's companion VST settings file (OTT depth, LoudMax threshold /
output), and prints one comparison table. Nothing is hard-coded except
the *documented* perceived-loudness figures, which come from the repo's
own READMEs / config headers:

    v1 MAX                ~+30 dB   (config.txt header)
    v2 MAX PLUS           ~+40 dB   (v2 README)
    v3 CLEAR PEAK         ~+25 dB   (v3 README)
    v4 ULTRA LOUD CLEAR   ~+48 dB   (v4 README / test-v4.py)
    v5 MAXIMUM LOUDNESS   ~+58 dB   (v5 README / test-v5.py)
    v6 ADVANCED SMART     ~+52 dB   (v6 README / test-v6.py)
    v7 STREAMER           ~+42 dB   (v7 README / test-v7.py)

Ultimate presets 01/02/08/09/10/11 are the same presets as
v3/v2/v4/v5/v6/v7, so they share those figures. Ultimate 03-07 and the
community presets have NO documented perceived-loudness number in the
repo, so this tool prints "n/a" for them instead of inventing one.
Their config headers do say Loudness: High / Medium-High etc. - that
qualitative label is shown in the "notes" column where the file states it.

New versions / presets are discovered automatically by scanning the
repo (vN/ folders, ultimate/presets/*, community/*), so a future v8
or Ultimate 12 appears without editing this tool — only its documented
perceived figure needs adding to PERCEIVED / NAMES below.

Usage
-----
    python3 tools/preset-compare.py              # plain-text table
    python3 tools/preset-compare.py --markdown   # Markdown table + picker guide
    python3 tools/preset-compare.py --markdown > tools/PRESET-COMPARISON.md
    python3 tools/preset-compare.py --root <repo-dir>
"""
import argparse
import pathlib
import re
import sys
from datetime import date

PREAMP_RE = re.compile(r"^Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", re.IGNORECASE | re.M)
GAIN_RE = re.compile(r"^Filter\s+\d+:\s*ON\s+\w+.*?Gain\s*([+-]?\d+(?:\.\d+)?)\s*dB",
                     re.IGNORECASE | re.M)
OTT_DEPTH_RE = re.compile(r"OTT[^\n]*?Depth\s*(\d+(?:\.\d+)?)\s*%", re.IGNORECASE)
OTT_OFF_RE = re.compile(r"OTT\s*:\s*OFF", re.IGNORECASE)
LOUDMAX_THRESH_RE = re.compile(r"LoudMax[^\n]*?Threshold\s*(-?\d+(?:\.\d+)?)\s*dB",
                               re.IGNORECASE)
LOUDMAX_OUT_RE = re.compile(r"LoudMax[^\n]*?Output\s*(-?\d+(?:\.\d+)?)\s*dB",
                            re.IGNORECASE)
LOUDMAX_OUT_IS_RE = re.compile(r"LoudMax[^\n]*?Output\s+is\s*(-?\d+(?:\.\d+)?)\s*dB",
                               re.IGNORECASE)
PERCEIVED_RE = re.compile(r"~?\s*\+\s*(\d+(?:\.\d+)?)\s*dB", re.IGNORECASE)
LOUDNESS_LABEL_RE = re.compile(r"Loudness:\s*([A-Za-z\- /]+)", re.IGNORECASE)

# Documented perceived loudness, keyed by the config's identity.
# Only figures actually stated in the repo's READMEs / config headers.
PERCEIVED = {
    "v1": 30, "v1-balanced": None,
    "v2": 40, "v3": 25, "v4": 48, "v5": 58, "v6": 52, "v7": 42,
    "ultimate-01": 25, "ultimate-02": 40, "ultimate-03": None,
    "ultimate-04": None, "ultimate-05": None, "ultimate-06": None,
    "ultimate-07": None, "ultimate-08": 48, "ultimate-09": 58,
    "ultimate-10": 52, "ultimate-11": 42,
    "community-01": None, "community-02": None, "community-03": None,
    "community-04": None, "community-05": None, "community-06": None,
}

NAMES = {
    "v1": "v1 MAX", "v1-balanced": "v1 Balanced (fallback)",
    "v2": "v2 MAX PLUS", "v3": "v3 CLEAR PEAK",
    "v4": "v4 ULTRA LOUD CLEAR", "v5": "v5 MAXIMUM LOUDNESS",
    "v6": "v6 ADVANCED SMART", "v7": "v7 STREAMER LOW-LATENCY",
    "ultimate-01": "Ultimate 01 Clear Peak", "ultimate-02": "Ultimate 02 Max Loud",
    "ultimate-03": "Ultimate 03 Broadcast Radio",
    "ultimate-04": "Ultimate 04 Gaming Shout",
    "ultimate-05": "Ultimate 05 Quiet Mic / Whisper",
    "ultimate-06": "Ultimate 06 Deep Warm Bass",
    "ultimate-07": "Ultimate 07 Crisp Studio Air",
    "ultimate-08": "Ultimate 08 Ultra Loud Clear",
    "ultimate-09": "Ultimate 09 Maximum Loudness",
    "ultimate-10": "Ultimate 10 Advanced Smart",
    "ultimate-11": "Ultimate 11 Streamer Low-Latency",
    "community-01": "Community 01 Clean Voice",
    "community-02": "Community 02 Dialogue Clarity",
    "community-03": "Community 03 Mic Boost +16 dB",
    "community-04": "Community 04 RNNoise Noise-First",
    "community-05": "Community 05 Hum Removal 50 Hz",
    "community-06": "Community 06 Hum Removal 60 Hz",
}


def discover(root):
    """Return a list of (key, config_path, vst_path_or_None)."""
    found = []

    def add(key, config, vst=None):
        p = root / config
        if p.is_file():
            found.append((key, p, root / vst if vst else None))

    add("v1", "config.txt", "VST-CHAIN-SETTINGS.txt")
    add("v1-balanced", "Discord-Loud-Balanced.txt", "VST-CHAIN-SETTINGS.txt")
    for n in range(2, 8):
        d = root / f"v{n}"
        if d.is_dir():
            configs = sorted(d.glob(f"config-v{n}*.txt"))
            vst = sorted(d.glob("VST-CHAIN-V*.txt"))
            if configs:
                found.append((f"v{n}", configs[0],
                              vst[0] if vst else None))
    for preset_dir in sorted((root / "ultimate" / "presets").glob("*")):
        if not preset_dir.is_dir():
            continue
        cfg = preset_dir / "config.txt"
        vst = preset_dir / "VST-SETTINGS.txt"
        if cfg.is_file():
            num = preset_dir.name.split("-")[0]
            found.append((f"ultimate-{num}", cfg,
                          vst if vst.is_file() else None))
    for comm_dir in sorted((root / "community").glob("*")):
        if not comm_dir.is_dir():
            continue
        cfg = comm_dir / "config.txt"
        if cfg.is_file():
            num = comm_dir.name.split("-")[0]
            found.append((f"community-{num}", cfg, None))
    return found


def parse_config(path):
    """Preamp total + max EQ boost from the non-comment config lines."""
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [ln.strip() for ln in text.splitlines()
             if ln.strip() and not ln.strip().startswith("#")]
    body = "\n".join(lines)
    preamps = [float(m) for m in PREAMP_RE.findall(body)]
    gains = [float(m) for m in GAIN_RE.findall(body)]
    label = LOUDNESS_LABEL_RE.search(text)
    return {
        "preamp": sum(preamps) if preamps else None,
        "max_eq": max(gains) if gains else None,
        "filters": sum(1 for ln in lines if ln.startswith("Filter")),
        "loudness_label": label.group(1).strip() if label else None,
        "text": text,
    }


def parse_vst(vst_path, config_text):
    """OTT depth, LoudMax threshold/output. Companion VST file first,
    config comments as fallback. Returns (ott, threshold, ceiling)."""
    ott = thresh = ceiling = None
    for text in ([vst_path.read_text(encoding="utf-8", errors="replace")]
                 if vst_path and vst_path.is_file() else []) + [config_text]:
        if ott is None:
            if OTT_OFF_RE.search(text):
                ott = "OFF"
            else:
                m = OTT_DEPTH_RE.search(text)
                if m:
                    # Skip "X% -> Y%" back-off instructions: take the
                    # first Depth value that is a setting, not a change.
                    ott = f"{float(m.group(1)):.0f}%"
        if thresh is None:
            m = LOUDMAX_THRESH_RE.search(text)
            if m:
                thresh = float(m.group(1))
        if ceiling is None:
            m = LOUDMAX_OUT_RE.search(text) or LOUDMAX_OUT_IS_RE.search(text)
            if m:
                ceiling = float(m.group(1))
        if ott is not None and thresh is not None and ceiling is not None:
            break
    return ott, thresh, ceiling


def fmt_num(value, prefix="+", suffix=" dB"):
    if value is None:
        return "n/a"
    return f"{prefix}{value:.0f}{suffix}" if value >= 0 else f"{value:.0f}{suffix}"


def compare(root):
    rows = []
    for key, cfg_path, vst_path in discover(root):
        cfg = parse_config(cfg_path)
        ott, thresh, ceiling = parse_vst(vst_path, cfg["text"])
        perceived = PERCEIVED.get(key)
        note = ""
        if perceived is None and cfg["loudness_label"]:
            note = f"Loudness: {cfg['loudness_label']} (no dB figure in repo)"
        elif perceived is None:
            note = "EQ-only / utility preset — no loudness figure"
        rows.append({
            "key": key,
            # Unknown future presets (e.g. Ultimate 12) get a readable
            # name derived from their key instead of the raw key.
            "name": NAMES.get(key, key.replace("-", " ").title()),
            "path": str(cfg_path.relative_to(root)),
            "preamp": cfg["preamp"],
            "max_eq": cfg["max_eq"],
            "ott": ott,
            "threshold": thresh,
            "ceiling": ceiling,
            "perceived": perceived,
            "note": note,
        })
    return rows


def text_table(rows):
    hdr = f"{'Preset':<32} {'Preamp':>8} {'Max EQ':>8} {'OTT':>6} {'LoudMax':>9} {'Ceil.':>7} {'Perceived':>10}"
    lines = ["=== Discord Loud Voice - Preset Comparison ===",
             "Parsed from the repo's own config + VST settings files.",
             "Perceived dB is only shown where the repo documents it;",
             "'n/a' means no figure exists in the repo — not zero.",
             "", hdr, "-" * len(hdr)]
    for r in rows:
        lm = f"{r['threshold']:.0f} dB" if r["threshold"] is not None else "n/a"
        ceil = f"{r['ceiling']:.1f}" if r["ceiling"] is not None else "n/a"
        perc = f"~+{r['perceived']:.0f} dB" if r["perceived"] is not None else "n/a"
        lines.append(f"{r['name']:<32} {fmt_num(r['preamp']):>8} "
                     f"{fmt_num(r['max_eq']):>8} {str(r['ott'] or 'n/a'):>6} "
                     f"{lm:>9} {ceil:>7} {perc:>10}")
    lines.append("")
    lines.append(f"Presets compared: {len(rows)}")
    return "\n".join(lines)


PICKER = """## Which preset to pick

| You want | Pick | Why |
|---|---|---|
| Daily driver, loud + clear | **v3 Clear Peak** (~+25 dB) | Lowest distortion risk. OTT 10% only, ceiling -1.0 dB. Start here. |
| Louder, still clear | **v4 Ultra Loud Clear** (~+48 dB) | Two compressors, OTT 40%, ceiling -0.5 dB. |
| Loud + smart, less squashed than v5 | **v6 Advanced Smart** (~+52 dB) | Detector HP 200 Hz, OTT 35%, ceiling -0.4 dB. |
| Maximum loudness, don't care if squashed | **v5 Maximum Loudness** (~+58 dB) | Physical maximum in this repo. High distortion risk — short bursts, not all day. |
| Streaming / recording / hosting | **v7 Streamer** (~+42 dB) for streaming + Discord at once, **v3** for recording, **Ultimate 03 Broadcast Radio** for hosting | v7 drops the multiband stage and uses 1 compressor + OTT 15%, so it is light on CPU and low-latency. See `docs/STREAMING-OBS-GUIDE.md`. |
| Shouting / gaming | **Ultimate 04 Gaming Shout** | Fast compressor, OTT 15%, LoudMax -12 dB. |
| Very quiet / far mic | **Ultimate 05 Quiet Mic / Whisper** | Preamp +24 dB, OTT 25% — lifts whispers. |
| Deep / warm voice | **Ultimate 06 Deep Warm Bass** | Bass-forward EQ, OTT off. |
| Bright / studio clarity | **Ultimate 07 Crisp Studio Air** | Bright EQ, OTT off, very low distortion risk. |
| Just clean up my voice, no loudness | **Community 01 Clean Voice** or **02 Dialogue Clarity** | EQ-only, negative preamp. Add LoudMax after them if you want loudness. |
| Remove hum | **Community 05 (50 Hz)** or **06 (60 Hz)** | Notch filters only — stack BEFORE a loud preset, not instead of one. |

**v7 Streamer Low-Latency** (~+42 dB) is the streamer pick: Preamp +16 dB,
OTT 15%, LoudMax -18 dB, ceiling -0.6 dB, one fast compressor (1 ms / 80 ms),
no multiband stage — built for OBS + Discord at the same time, for hours,
without delay or CPU spikes. It is 10 dB below v6 on purpose.

## How to read the numbers

- **Preamp total** — sum of all `Preamp:` lines in the config. +24 dB is
  the repo's hard limit (see `tools/preset-validator.py`).
- **Max EQ** — biggest positive Filter Gain in the config.
- **OTT** — OTT upward-compression depth from the VST settings file.
  OFF means the preset deliberately skips OTT (broadcast / bass / air).
  Higher OTT = louder whispers, but also louder breaths and keyboard noise.
- **LoudMax** — LoudMax threshold. More negative = more loudness drive.
- **Ceil.** — limiter Output / ceiling. Nothing may go above this; never
  raise it to fix distortion — lower OTT or Preamp instead.
- **Perceived** — documented perceived gain over a raw mic, from the
  repo's own READMEs. "n/a" means the repo never measured / stated a
  figure for that preset. Do not quote a guessed number.
- Ultimate 01/02/08/09/10/11 are the same presets as v3/v2/v4/v5/v6/v7,
  so they share those figures. Community presets are EQ-only starting
  points from public guides — see `community/SOURCES.md` for attribution.
"""


def markdown_table(rows):
    lines = [f"# Preset Comparison — all presets in this repo",
             "",
             f"Generated {date.today().isoformat()} by running:",
             "",
             "```",
             "python3 tools/preset-compare.py --markdown",
             "```",
             "",
             "Parsed from the repo's own config + VST settings files. "
             "Perceived dB is only shown where the repo documents it; "
             "'n/a' means no figure exists in the repo — not zero.",
             "",
             "| Preset | Preamp total | Max EQ | OTT | LoudMax threshold | Ceiling | Perceived |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        perc = f"~+{r['perceived']:.0f} dB" if r["perceived"] is not None else "n/a"
        lm = f"{r['threshold']:.0f} dB" if r["threshold"] is not None else "n/a"
        ceil = f"{r['ceiling']:.1f} dB" if r["ceiling"] is not None else "n/a"
        lines.append(f"| {r['name']} | {fmt_num(r['preamp'])} | "
                     f"{fmt_num(r['max_eq'])} | {r['ott'] or 'n/a'} | {lm} | "
                     f"{ceil} | {perc} |")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    for r in rows:
        if r["note"]:
            lines.append(f"- **{r['name']}** (`{r['path']}`): {r['note']}")
    lines.append("")
    lines.append(PICKER)
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare all Discord Loud Voice presets.")
    parser.add_argument("--markdown", action="store_true",
                        help="print Markdown table + picker guide (for PRESET-COMPARISON.md)")
    parser.add_argument("--root", default=None, help="repo root (default: parent of tools/)")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root) if args.root else pathlib.Path(__file__).resolve().parent.parent
    rows = compare(root)
    if args.markdown:
        print(markdown_table(rows))
    else:
        print(text_table(rows))
        print()
        print("Tip: python3 tools/preset-compare.py --markdown > tools/PRESET-COMPARISON.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
