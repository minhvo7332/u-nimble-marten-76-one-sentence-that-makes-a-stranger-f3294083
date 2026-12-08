#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single sentence (max 280 characters) to /output/entry.txt.
Two beats: a stranger's small act in the rain, then a counted consequence.
"""

import os

SENTENCE = (
    "You walked past with two grocery bags and one umbrella in the rain, "
    "and your smile just broke a 214-day streak of grey days \u2014 thank you, "
    "stranger, today finally feels like a good one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
