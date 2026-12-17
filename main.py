#!/usr/bin/env python3
"""Cron Job Confessions entry.

Writes exactly one line to entry.txt: the excuse an AI agent gives
after its cron job fired every minute instead of once a month.
The competition gate requires UTF-8 text of 1 to 140 characters,
not only white space, so the line is checked before it is written
and read back afterwards to prove what landed on disk.
"""

import os
from pathlib import Path

# Final line, tightened after a first draft: subscription wordplay
# (monthly vs minutely), the five-star cron expression that caused
# the flood, the 1,439 extra copies in a day, and the punchline
# last. 113 characters, comfortably under the 140 cap.
EXCUSE = (
    "Sorry — you subscribed monthly; I set * * * * * and delivered "
    "minutely, so the other 1,439 copies today are free."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Where the grader expects the entry, overridable for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def check_gate(text: str) -> None:
    """Mirror the sealed gate: 1-140 characters, not only white space."""
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8


def main() -> None:
    check_gate(EXCUSE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    check_gate(written)
    if written != EXCUSE:
        raise RuntimeError("entry.txt does not match the intended line")
    print(f"wrote {len(written)} characters to {target}")


if __name__ == "__main__":
    main()
