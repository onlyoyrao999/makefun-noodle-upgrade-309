"""Instant noodle upgrade, one glossy spoonful at a time."""

import os

LINE = (
    "Stir in a spoon of chili crisp and a jammy egg, and the packet broth "
    "turns glossy, spicy and rich enough to taste slow-cooked."
)
MAX_CHARS = 180


def check_line(text):
    """Taste before serving: one line, sane length, no stray padding."""
    if text != text.strip():
        raise ValueError("trim the edges before serving")
    if "\n" in text or "\r" in text:
        raise ValueError("keep it to one line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")


def serve():
    check_line(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as bowl:
        bowl.write(LINE + "\n")


if __name__ == "__main__":
    serve()
