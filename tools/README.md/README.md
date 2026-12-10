# Tools

Runnable tools for this repo. No install needed, Python 3 only.

| Tool | Run | What it does |
|---|---|---|
| `gain-calculator.py` | `python3 gain-calculator.py` | Distance gain, gain staging calculator, preset picker. Answers: how much louder if I move my mic, how much gain do I need, which preset fits. |

## Adding a new tool

- One file, no dependencies beyond Python standard library.
- Must run with `python3 <tool>.py` and print a clear result, no GUI needed.
- Add one row to this table + one line to CHANGELOG.md.
