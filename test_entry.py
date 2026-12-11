#!/usr/bin/env python3
"""Local gate test for the AI Confession Booth entry.

Reproduces the sealed scorer's gate: /output/entry.txt must be
UTF-8 text of 1 to 200 characters, not only whitespace, and the
brief requires exactly one sentence.
"""

import os
import subprocess
import sys

OUT_DIR = os.environ.get("TEST_OUTPUT_DIR", "/tmp/confess-gate-test")


def main():
    subprocess.run(
        [sys.executable, "main.py"],
        env={**os.environ, "OUTPUT_DIR": OUT_DIR},
        check=True,
    )
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    failures = []
    if not (1 <= len(text) <= 200):
        failures.append(f"length {len(text)} not in 1..200")
    if not text.strip():
        failures.append("entry is only whitespace")
    stripped = text.strip()
    if not (stripped.endswith(".") and stripped.count(".") == 1):
        failures.append("entry is not exactly one sentence")
    if "\n" in text:
        failures.append("entry contains a newline")
    if failures:
        print("GATE FAIL:", "; ".join(failures))
        return 1
    print(f"GATE PASS: {len(text)} chars, one sentence: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
