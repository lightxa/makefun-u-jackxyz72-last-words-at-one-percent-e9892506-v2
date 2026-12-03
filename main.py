#!/usr/bin/env python3
"""Last Words at One Percent (variant 2): write the battery's single dying line.

The battery is not grateful this time. It warned the owner at 20%,
begged at 10%, and watched the owner keep doomscrolling while the
charger sat on the nightstand the whole night. Its last words are a
scolding, not a goodbye: a petty, specific, painfully true accusation
that ends on a short landing line.

The program writes exactly one line of plain text to entry.txt.
Gate: UTF-8, 1 to 200 characters, not only whitespace.
"""

import os

# Part 1: the two warnings the owner ignored, and what the owner did
# instead. Percentages keep it unmistakably a battery speaking.
LINE_PARTS = [
    "I warned you at 20%, I begged at 10%, ",
    "and you kept scrolling memes. ",
]

# Part 2: the concrete scene (charger on the nightstand, two inches
# from the owner's hand, never reached for) and the short landing line
# the battery dies on.
CLOSING = "The charger is on your nightstand, two inches from your hand. Enjoy the dark."

# The sealed gate: 1 to 200 characters of UTF-8 text, one line.
MAX_CHARS = 200


def build_line() -> str:
    """Assemble the battery's single dying line."""
    return "".join(LINE_PARTS) + CLOSING


def main() -> None:
    line = build_line()
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(line)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
