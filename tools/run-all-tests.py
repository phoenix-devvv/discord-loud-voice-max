#!/usr/bin/env python3
"""Run ALL tests - one command for the whole repo.

Runs, in order:
    v4/test-v4.py
    v5/test-v5.py
    v6/test-v6.py
    v7/test-v7.py            (only if it exists — a future v8 would be SKIP)
    tools/gain-calculator.py
    tools/preset-validator.py
    tools/loudness-simulator.py --all

Each step is run with `python3` from the repo root, its exit code is
recorded, and a PASS / FAIL / SKIP summary is printed at the end.
A missing test file is SKIP, never a silent pass and never a failure:
if v7 does not exist yet, that line says SKIP (not released).

Usage
-----
    python3 tools/run-all-tests.py
    python3 tools/run-all-tests.py --report tools/TEST-REPORT.md
    python3 tools/run-all-tests.py --root <repo-dir>

Exit code: 0 if every run step passed (skips allowed), 1 if any failed.
"""
import argparse
import pathlib
import subprocess
import sys
from datetime import datetime, timezone

STEPS = [
    ("v4 test (ULTRA LOUD CLEAR)", ["python3", "v4/test-v4.py"], "v4/test-v4.py"),
    ("v5 test (MAXIMUM LOUDNESS)", ["python3", "v5/test-v5.py"], "v5/test-v5.py"),
    ("v6 test (ADVANCED SMART)", ["python3", "v6/test-v6.py"], "v6/test-v6.py"),
    ("v7 test (STREAMER LOW-LATENCY)", ["python3", "v7/test-v7.py"], "v7/test-v7.py"),
    ("gain calculator", ["python3", "tools/gain-calculator.py"], "tools/gain-calculator.py"),
    ("preset validator (all configs)", ["python3", "tools/preset-validator.py"],
     "tools/preset-validator.py"),
    ("loudness simulator --all", ["python3", "tools/loudness-simulator.py", "--all"],
     "tools/loudness-simulator.py"),
]


def run_step(root, name, cmd, check_file):
    """Run one step. Returns (status, output_text)."""
    if check_file and not (root / check_file).is_file():
        return "SKIP", f"(skipped — {check_file} not found in repo yet)"
    try:
        proc = subprocess.run(cmd, cwd=root, capture_output=True,
                              text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return "FAIL", "TIMEOUT after 120s"
    except OSError as exc:
        return "FAIL", f"could not run: {exc}"
    output = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode == 0:
        return "PASS", output.strip()
    return "FAIL", output.strip() or f"(exit code {proc.returncode}, no output)"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run every test in the repo.")
    parser.add_argument("--report", default=None,
                        help="also write the full report to this file, e.g. tools/TEST-REPORT.md")
    parser.add_argument("--root", default=None, help="repo root (default: parent of tools/)")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root) if args.root else pathlib.Path(__file__).resolve().parent.parent

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"# Run All Tests — {stamp}",
             "",
             "Command: `python3 tools/run-all-tests.py`",
             "Run from the repo root. Each step below is one test script;",
             "a missing test file is SKIP (not released yet), never a pass.",
             "",
             "## Results",
             ""]
    print("=== Discord Loud Voice - Run All Tests ===")
    print(f"Repo root: {root}")
    print(f"Started:   {stamp}")
    print()

    results = []
    for name, cmd, check_file in STEPS:
        print(f"--- {name} ---")
        print(f"$ {' '.join(cmd)}")
        status, output = run_step(root, name, cmd, check_file)
        results.append((name, status))
        print(output)
        print(f"[{status}] {name}")
        print()
        lines.append(f"### {name} — {status}")
        lines.append("")
        lines.append("```")
        lines.append(output)
        lines.append("```")
        lines.append("")

    n_pass = sum(1 for _, s in results if s == "PASS")
    n_fail = sum(1 for _, s in results if s == "FAIL")
    n_skip = sum(1 for _, s in results if s == "SKIP")
    overall = "PASS" if n_fail == 0 else "FAIL"

    summary = ["## Summary", "",
               "| Step | Result |",
               "|---|---|"]
    for name, status in results:
        summary.append(f"| {name} | {status} |")
    summary += ["",
                f"**{n_pass} PASS, {n_fail} FAIL, {n_skip} SKIP, "
                f"out of {len(results)} steps — RESULT: {overall}**",
                ""]
    if n_fail:
        summary.append("A failing step blocks the merge: fix the preset or "
                       "the tool, do not weaken the test.")
    else:
        summary.append("All run steps passed. Any SKIP is a test file that "
                       "does not exist yet (a future version). Safe to "
                       "upload / merge.")
    lines += summary

    print("=== Summary ===")
    for name, status in results:
        print(f"  [{status}] {name}")
    print()
    print(f"{n_pass} PASS, {n_fail} FAIL, {n_skip} SKIP, out of {len(results)} steps")
    print(f"RESULT: {overall}")

    if args.report:
        report_path = pathlib.Path(args.report)
        if not report_path.is_absolute():
            report_path = root / report_path
        report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Report written to: {report_path}")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
