"""Vibe Check entry for u-pucuys-vibe-check-d15fe71b, variant 5.

This program writes one funny line about the vibe of this codebase
to /output/entry.txt. It uses only the Python standard library,
behaves the same on every run, and never touches the network. The
kit gate wants UTF-8 text of 1 to 199 characters, a single line,
with more than whitespace in it.

The joke takes a fresh angle from the earlier variants: not a
misnamed helper file, not a shared office fridge, not a junk
drawer, and not a night bus. This one pictures a 3am deploy, the
moment every engineer dreads, and names the one artifact that is
supposed to save you when it goes wrong: the rollback plan. The
plan is a single line long, and its two steps are a prayer and a
scapegoat. One concrete scene, one countable detail (one line),
with the punchline saved for the final word.
"""

# The entry: one sentence, 1 to 199 characters, naming the vibe
# through a single specific habit only this codebase would have.
ENTRY = (
    "My codebase gives off the vibe of a 3am deploy where the "
    "rollback plan is one line: 'pray, then blame the cache.'"
)

MAX_CHARS = 199

import os


OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Reject any entry the kit gate would refuse.

    The gate needs text of 1 to 199 characters, one line, with more
    than whitespace in it. Anything else fails loudly here instead
    of producing a file the scorer would mark invalid.
    """
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str) -> None:
    """Write the entry as UTF-8 text, creating /output if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    """Validate the entry line, then write it to /output/entry.txt."""
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
