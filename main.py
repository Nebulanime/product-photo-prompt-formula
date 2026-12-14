"""Write the Product Photo Prompt Formula bounty entry to /output/entry.txt.

Deterministic, stdlib-only. The entry is exactly two lines (formula + filled
example) with no trailing newline, and is validated before writing.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 780
MAX_WORDS = 119

# Reusable fill-in template: every photographic slot is locked.
FORMULA = (
    "FORMULA: Studio photo of [product: material/colour], fills 80% of frame, "
    "centred on [background: seamless matte #F7F7F7], "
    "[angle: 45\u00b0 three-quarter, eye-level], "
    "[lens: 85mm, f/8, tack-sharp], "
    "[lighting: large softbox upper-left, white fill card right, soft shadow beneath], "
    "[style: clean e-commerce hero, true colour, no props/text/people/watermark], 4K."
)

# Paste-ready example: same slots, filled in.
EXAMPLE = (
    "EXAMPLE: Studio photo of a matte sage ceramic mug, fills 80% of frame, "
    "centred on seamless matte #F7F7F7, 45\u00b0 three-quarter eye-level, "
    "85mm f/8 tack-sharp, large softbox upper-left, white fill card right, "
    "soft shadow beneath, clean e-commerce hero, true colour, "
    "no props/text/people/watermark, 4K."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def validate(text):
    """Enforce non-empty, <=780 chars, and <=119 words. Return (chars, words)."""
    if not text.strip():
        raise ValueError("entry text is empty")
    chars = len(text)
    if chars > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {chars}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words: {words}")
    return chars, words


def write_entry(text, path=OUTPUT_PATH):
    """Validate and write `text` byte-for-byte, without a trailing newline."""
    chars, words = validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return chars, words


def main():
    chars, words = write_entry(ENTRY)
    print(f"wrote {OUTPUT_PATH}: {chars} chars, {words} words")


if __name__ == "__main__":
    main()
