#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry program.

Writes the single-sentence error message to $MAKEFUN_OUTPUT_DIR/entry.txt
(gate: UTF-8 text, 1-180 chars, one sentence of at most 25 words, with a
realistic error code). No network, no dependencies, fully deterministic.
"""
import os
import sys

ENTRY = (
    "Error SLP-418: You hit snooze 7 times; the alarm has filed for "
    "overtime and will now wake the neighbours instead."
)


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert len(text.split()) <= 25, "entry over 25 words"
    assert text.count(".") >= 1, "entry must be a sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text + "\n", "round-trip mismatch"
    print(f"wrote entry.txt: {text} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
