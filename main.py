#!/usr/bin/env python3
"""Write the fridge's one-line complaint to the output directory."""

import os
from pathlib import Path

LINE = (
    "You've opened me 41 times since Monday to admire 14 sauces and no "
    "dinner; last night you whispered 'nothing to eat' past the 11-day-old "
    "soup, then closed me softly so it wouldn't hear you order burgers."
)


def render() -> str:
    """Return the complaint as a single terminated line, gate-checked."""
    text = LINE + "\n"
    assert "\n" not in LINE, "the complaint must stay on one line"
    assert len(text) <= 280, "the complaint must fit the 280-character gate"
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
