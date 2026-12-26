#!/usr/bin/env python3
"""Emit the battery's one-line excuse.

The destination defaults to /output/entry.txt for the harness; the
OUTPUT_PATH environment variable exists only so the same code can be
exercised locally in a scratch directory.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LIMIT, LINE


def validate(text):
    problems = []
    if not text or not text.strip():
        problems.append("line is blank")
    if len(text) > LIMIT:
        problems.append("line runs to %d chars, over the %d gate" % (len(text), LIMIT))
    if "\n" in text:
        problems.append("line must be a single line")
    if "12%" not in text:
        problems.append("the excuse never mentions dying at 12%")
    if not text.endswith("."):
        problems.append("the excuse should land as one finished sentence")
    return problems


def run():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid:", problem)
        raise SystemExit(1)
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print("entry written:", target, "(%d characters)" % len(LINE))


if __name__ == "__main__":
    run()
