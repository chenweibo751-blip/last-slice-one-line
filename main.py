"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt. Deterministic, no network.
"""

import os

ENTRY = (
    "They all took a slice and left me the box, the grease stain, "
    "and a front-row seat to the fridge light flickering out."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    assert 1 <= len(ENTRY.strip()) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
