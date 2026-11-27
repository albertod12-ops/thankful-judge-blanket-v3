"""Write one short thank-you text to /output/entry.txt.

Deterministic, no network, no input files: the text is built from
named sentence-part constants joined in order, and written by this
program alone.
"""

import os

PART_OPENING = (
    "Somewhere, while you were reading, someone pulled back the blanket on your bed. "
)
PART_NOT_MADE = (
    "Not made it — pulled it back: the pillow plumped once and left, the sheet smoothed, "
)
PART_WAY = (
    "the way you like it, though nobody ever asked you how you like it. That is the whole "
)
PART_OF_IT = (
    "of it. No speech, no ceremony. Just a bed, waiting, and the quiet kindness of a room "
)
PART_THOUGHT = (
    "that was thought of before you got there. Sleep well. When you wake, the morning will "
)
PART_CLOSE = (
    "still be there, and the blanket will still be pulled back, exactly as it was left for you."
)

TEXT = "".join(
    [
        PART_OPENING,
        PART_NOT_MADE,
        PART_WAY,
        PART_OF_IT,
        PART_THOUGHT,
        PART_CLOSE,
    ]
)


def write_entry(text: str, path: str = "/output/entry.txt") -> None:
    """Write the text to path, readable by every user (mode 0644)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    write_entry(TEXT)


if __name__ == "__main__":
    main()
