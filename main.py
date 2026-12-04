"""Variant 3: one wallet horoscope for next week, written to entry.txt.
Pure stdlib, deterministic, no network. Gate: 1-140 chars, at most 20 words."""

import os
import sys
from pathlib import Path

ENTRY_TEXT = ("Your wallet's horoscope: next week it watches you sell the "
              "bottom, buy the top, and call it a strategy.")
MAX_CHARS, MAX_WORDS = 140, 20

def check_gate(text):
    """Return gate violations for *text*; empty list means it passes."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        problems.append("entry is %d chars, over %d" % (len(text), MAX_CHARS))
    if len(text.split()) > MAX_WORDS:
        problems.append("entry has %d words, over %d" % (len(text.split()), MAX_WORDS))
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    return problems

def main(argv=None):
    """Self-check the gate, write entry.txt, print a short summary."""
    problems = check_gate(ENTRY_TEXT)
    if problems:
        for p in problems:
            print("gate failed: %s" % p, file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    print("wrote %s (%d chars, %d words)" % (path, len(ENTRY_TEXT), len(ENTRY_TEXT.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
