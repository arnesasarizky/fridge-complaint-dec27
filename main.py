#!/usr/bin/env python3
"""Fourteen Sauces, No Dinner — a fridge files its weekly complaint.

The whole entry is a single line spoken by the fridge itself. This
script keeps that line in one place, checks it against the contest
gate (exactly one line, at most 280 characters), writes it out as
UTF-8 with a trailing newline, and echoes it to the terminal.
"""

from pathlib import Path

# The judged line. Every number in it is load-bearing: 41 door
# openings since Monday, 14 sauces on parade, an 11-day-old soup
# that has heard quite enough.
LINE = "You've opened me 41 times since Monday to admire 14 sauces and no dinner; last night you whispered 'nothing to eat' past the 11-day-old soup, then closed me softly so it wouldn't hear you order burgers."

MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Refuse anything that is not a single line within the limit."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    """Prefer the harness mount at /output, else a local folder."""
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted / "entry.txt"
    return Path("output") / "entry.txt"


def emit(text: str) -> Path:
    """Write the checked line to disk and return where it landed."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((text + "\n").encode("utf-8"))
    return target


def main() -> None:
    check_gate(LINE)
    emit(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
