"""Your Cat's One-Line Review of Your Life Choices.

A tiny make.fun harness entry: a single line, written by a cat who has
seen how you spend your days, saved to ``entry.txt``.

The program is deliberately boring on purpose. It holds one constant,
checks it against the competition gate (1-199 characters, exactly one
line, no stray whitespace), and writes it out. Standard library only,
no network, no randomness -- the same input always produces the same
output file.
"""

import os
import sys

# The entry, exactly as it will be judged. One line, 141 characters.
ENTRY = (
    "Five stars for the lap, zero for the life choices: you work all day "
    "to afford a box I sleep in, then stay up scrolling instead of "
    "petting me."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate(text):
    """Check *text* against the competition gate, raising ValueError if not.

    The gate is: between 1 and 199 characters, a single line, and no
    stray whitespace -- nothing leading or trailing, and no carriage
    returns or tabs hiding inside the line.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %r" % type(text).__name__)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; gate requires %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    for char in text:
        if ord(char) < 0x20:
            raise ValueError(
                "entry must not contain control character U+%04X" % ord(char)
            )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def resolve_output_dir():
    """Pick where ``entry.txt`` goes.

    The harness tells us through $MAKEFUN_OUTPUT_DIR, with $OUTPUT_DIR as
    a fallback. If neither is set we try /output, and if that is not
    writable we fall back to an ``out/`` folder next to this script so a
    local run still works.
    """
    for env_name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(env_name)
        if value:
            return value
    if os.access("/output", os.W_OK):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def main(argv=None):
    """Validate the entry, write it, and report what was written."""
    text = validate(ENTRY)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    print("Characters: %d" % len(text))
    print("Wrote: %s" % output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
