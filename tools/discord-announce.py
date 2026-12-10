#!/usr/bin/env python3
"""Discord Announce - generate a copy-paste Discord announcement for a
new preset release, for the 800-member Discord server.

The announcement is plain Discord Markdown (bold, code blocks, no embeds
— it works when pasted straight into a channel). It always includes:
the version, what changed, the loudness, the ceiling warning, the
install steps, and the "turn it down fast" ladder from docs/SAFETY.md.

Data comes from the repo itself where it exists: Preamp / OTT / LoudMax
are parsed from the version's config + VST settings files, and the
perceived loudness from its README. If the version has NO config in the
repo (e.g. a future v8), the tool refuses to invent numbers: it prints a
clear DRAFT warning and leaves [TODO] placeholders. Do not post an
announcement for a version until it is actually released.

Usage
-----
    python3 tools/discord-announce.py --version v6
    python3 tools/discord-announce.py --version v6 --link https://github.com/phoenix-devvv/discord-loud-voice-max/tree/main/v6
    python3 tools/discord-announce.py --version v7
    python3 tools/discord-announce.py --version v8        # DRAFT template only (v8 not released)
    python3 tools/discord-announce.py --version v6 --channel "#loud-voice"

Repo: https://github.com/phoenix-devvv/discord-loud-voice-max
"""
import argparse
import pathlib
import re
import sys

REPO = "https://github.com/phoenix-devvv/discord-loud-voice-max"

# Perceived loudness documented in each version's own README.
PERCEIVED = {"v1": 30, "v2": 40, "v3": 25, "v4": 48, "v5": 58, "v6": 52, "v7": 42}
NAMES = {
    "v1": "MAX", "v2": "MAX PLUS", "v3": "CLEAR PEAK",
    "v4": "ULTRA LOUD CLEAR", "v5": "MAXIMUM LOUDNESS",
    "v6": "ADVANCED SMART", "v7": "STREAMER LOW-LATENCY",
}
TAGLINES = {
    "v6": "Loud + smart, less squashed than v5.",
    "v7": "Loud + fast + light — for streaming on OBS and talking on Discord at the same time, for hours, without delay or CPU spikes.",
}

# VST chain per version, as stated in each version's own README.
# v7 is the exception: no multiband (ReaXcomp) stage, light Kotelnikov glue only.
CHAINS = {
    "v7": "ReaFIR > ReaGate > TDR Nova > ReaComp > OTT > Kotelnikov > LoudMax > ReaLimit",
}
DEFAULT_CHAIN = ("ReaFIR > ReaGate > TDR Nova > ReaComp > OTT > "
                 "ReaXcomp > Kotelnikov > LoudMax > ReaLimit")


def find_version_files(root, version):
    """Return (config_path, vst_path) for a version folder, or (None, None)."""
    d = root / version.lower()
    if not d.is_dir():
        return None, None
    configs = sorted(d.glob(f"config-{version.lower()}*.txt"))
    vst = sorted(d.glob("VST-CHAIN-V*.txt"))
    return (configs[0] if configs else None,
            vst[0] if vst else None)


def parse_numbers(config_path, vst_path):
    """Preamp total, OTT depth, LoudMax threshold/output from the files."""
    texts = []
    for p in (config_path, vst_path):
        if p and p.is_file():
            texts.append(p.read_text(encoding="utf-8", errors="replace"))
    joined = "\n".join(texts)
    preamps = [float(m) for m in re.findall(
        r"Preamp:\s*([+-]?\d+(?:\.\d+)?)\s*dB", joined)]
    ott = re.search(r"OTT[^\n]*?Depth\s*(\d+(?:\.\d+)?)\s*%", joined, re.I)
    loudmax = re.search(
        r"LoudMax[^\n]*?Threshold\s*(-?\d+(?:\.\d+)?)\s*dB", joined, re.I)
    output = re.search(
        r"LoudMax[^\n]*?Output\s*(-?\d+(?:\.\d+)?)\s*dB", joined, re.I)
    return {
        "preamp": sum(preamps) if preamps else None,
        "ott": f"{float(ott.group(1)):.0f}%" if ott else None,
        "loudmax": float(loudmax.group(1)) if loudmax else None,
        "ceiling": float(output.group(1)) if output else None,
    }


def build_announcement(version, numbers, link, channel, draft):
    name = NAMES.get(version, "")
    title = f"{version.upper()} {name}".strip()
    chain = CHAINS.get(version, DEFAULT_CHAIN)
    tagline = TAGLINES.get(version, "")
    perceived = PERCEIVED.get(version)
    loud = f"~+{perceived} dB perceived" if perceived else "[TODO: perceived dB]"
    preamp = f"+{numbers['preamp']:.0f} dB" if numbers["preamp"] is not None else "[TODO]"
    ott = numbers["ott"] or "[TODO]"
    loudmax = f"{numbers['loudmax']:.0f} dB" if numbers["loudmax"] is not None else "[TODO]"
    ceiling = f"{numbers['ceiling']:.1f} dB" if numbers["ceiling"] is not None else "[TODO]"
    header = (f"@everyone  **NEW PRESET: {title}** — {tagline}"
              if not draft else
              f"**DRAFT ONLY — DO NOT POST — {title} is not released yet**")
    return f"""{header}

**{loud}** — Preamp {preamp}, OTT {ott}, LoudMax {loudmax}, ceiling {ceiling}.
Get it here: {link}

**What it is**
{tagline} Full settings + installer in the link above — chain: {chain}, tuned for this preset.

**Install (5 min, Equalizer APO already installed — do NOT reinstall it)**
1. Download the `{version.lower()}` folder from the link
2. Right-click the installer `.bat` > Run as administrator
3. Restart your PC
4. Configurator > Capture devices > tick your mic ONLY
5. Configuration Editor > add the VSTs in the order in `VST-CHAIN-SETTINGS.txt`
6. Discord: Input 100%, AGC OFF, Noise Suppression OFF, Echo OFF, Legacy
7. Mic Test: whisper, normal, shout — all loud, no crackle

**If it crackles:** lower OTT first, then raise the LoudMax threshold (e.g. -24 dB -> -21 dB). Never raise the Output above {ceiling}.

**Too loud for your friends?** Turn it down fast: Discord mute > Input Volume down > run `SWITCH-PRESET.bat` and pick v3 Clear Peak. Don't deafen the voice channel — ask first, one complaint = turn it down.

Questions / feedback in {channel} — tell us: loud? clear? distorted? noisy?
"""


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a Discord announcement for a preset release.")
    parser.add_argument("--version", required=True,
                        help="Preset version, e.g. v6 or v7.")
    parser.add_argument("--link", default=None,
                        help="GitHub link to the preset folder "
                             "(default: repo tree/main/<version>)")
    parser.add_argument("--channel", default="#loud-voice",
                        help="Channel to point feedback at (default: #loud-voice)")
    parser.add_argument("--root", default=None, help="repo root (default: parent of tools/)")
    args = parser.parse_args(argv)

    version = args.version.lower()
    if not re.fullmatch(r"v\d+", version):
        print(f"Version must look like v6, v7, ... got: {args.version!r}", file=sys.stderr)
        return 2
    root = pathlib.Path(args.root) if args.root else pathlib.Path(__file__).resolve().parent.parent
    config_path, vst_path = find_version_files(root, version)
    draft = config_path is None
    if draft:
        print(f"WARNING: no {version}/ config found in the repo — "
              f"this is a DRAFT template with [TODO] placeholders. "
              f"Do NOT post it until {version} is released.", file=sys.stderr)
    numbers = parse_numbers(config_path, vst_path) if not draft else {
        "preamp": None, "ott": None, "loudmax": None, "ceiling": None}
    link = args.link or f"{REPO}/tree/main/{version}"
    print(build_announcement(version, numbers, link, args.channel, draft))
    return 0


if __name__ == "__main__":
    sys.exit(main())
