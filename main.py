"""Write one short thank-you text to /output/entry.txt.

Deterministic, no network, no input files: the text is a constant
written by this program alone.
"""

import os

TEXT = (
    "Somewhere, while you were reading, someone pulled back the blanket on your bed. "
    "Not made it — pulled it back: the pillow plumped once and left, the sheet smoothed, "
    "the way you like it, though nobody ever asked you how you like it. That is the whole "
    "of it. No speech, no ceremony. Just a bed, waiting, and the quiet kindness of a room "
    "that was thought of before you got there. Sleep well. When you wake, the morning will "
    "still be there, and the blanket will still be pulled back, exactly as it was left for you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
