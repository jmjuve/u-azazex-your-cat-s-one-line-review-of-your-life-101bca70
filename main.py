#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters: the review a cat would write
about its human's life choices, in the cat's own voice — judging the
career, the hours, the money and the attention, the way only a cat can.
"""

import os
from pathlib import Path

ENTRY = (
    "Five stars for the lap, zero for the life choices: you work all day "
    "to afford a box I sleep in, then stay up scrolling instead of "
    "petting me."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(text)}")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line with no control characters")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not start/end with whitespace or hold a double space")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
