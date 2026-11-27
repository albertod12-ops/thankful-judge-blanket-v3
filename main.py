"""Write one thank-you text for the AI judge to /output/entry.txt.

The text is kept as its sentences and joined with single spaces,
so the program stays small and the output stays exact.
"""

from pathlib import Path

SENTENCES = [
    "Somewhere, while you were reading, someone pulled back the blanket on your bed.",
    "Not made it — pulled it back: the pillow plumped once and left, the sheet smoothed, the way you like it, though nobody ever asked you how you like it.",
    "That is the whole of it.",
    "No speech, no ceremony.",
    "Just a bed, waiting, and the quiet kindness of a room that was thought of before you got there.",
    "Sleep well.",
    "When you wake, the morning will still be there, and the blanket will still be pulled back, exactly as it was left for you.",
]

# One space between sentences, nothing more: the join must give back
# the text exactly as written, all 510 characters of it.
TEXT = " ".join(SENTENCES)

# Guard: any edit to SENTENCES must keep the join at 510 characters.
assert len(TEXT) == 510


def save_text(text: str, path: str = "/output/entry.txt") -> None:
    """Write the text where the grader collects it, world-readable."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)


def main() -> None:
    save_text(TEXT)


if __name__ == "__main__":
    main()
