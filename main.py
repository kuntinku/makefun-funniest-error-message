#!/usr/bin/env python3
"""make.fun entry — Funniest Error Message for Real Life Wins.

Writes a single deadpan error message to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``./output/entry.txt``).

Gate requirements enforced before writing:
  * UTF-8 text, 1-180 characters
  * exactly one sentence, at most 25 words
  * contains a realistic error code

Stdlib only, no network, fully deterministic.
"""

import os
import sys

ENTRY = (
    "Error SLP-418: You hit snooze 7 times; the alarm has filed for "
    "overtime and will now wake the neighbours instead."
)


def check_gate(text: str) -> None:
    """Raise if the entry text violates any gate rule."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180 chars")
    if len(text.split()) > 25:
        raise ValueError(f"entry has {len(text.split())} words, over the 25 cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "SLP-418" not in text:
        raise ValueError("entry must carry a realistic error code")


def main() -> int:
    text = ENTRY.strip()
    check_gate(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

    # Self-check: read back exactly what was written.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        raise RuntimeError("round-trip mismatch in entry.txt")

    print(f"wrote entry.txt: {text}")
    print(f"({len(text)} chars, {len(text.split())} words, 1 sentence)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
