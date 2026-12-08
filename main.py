"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt, exactly as-is,
with no trailing newline. Standard library only.
"""

import os

ENTRY = (
    "The man ahead of me at the pharmacy quietly covered a stranger's "
    "twelve-dollar prescription, then spent four minutes reading his "
    "receipt so she'd be gone before he turned around."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Return the entry sentence, validated to a single 1-280 char line."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters")
    if ENTRY.count(".") != 1 or "\n" in ENTRY:
        raise ValueError("entry must be exactly one sentence")
    return ENTRY


def main():
    sentence = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
