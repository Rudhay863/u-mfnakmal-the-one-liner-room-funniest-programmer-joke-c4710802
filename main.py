#!/usr/bin/env python3
"""One-line programmer joke entry for make.fun's The One-Liner Room.

Writes the single funniest programmer joke we could fit in 140 characters
to /output/entry.txt.
"""

import os

JOKE = "I renamed a variable called 'temp' and broke production in three countries. It was load-bearing."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    joke = JOKE.strip()
    assert "\n" not in joke, "entry must be a single line"
    assert 1 <= len(joke) <= 140, f"entry must be 1-140 chars, got {len(joke)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(joke)
    print(f"Wrote {len(joke)} chars to {OUTPUT_PATH}")
    print(joke)


if __name__ == "__main__":
    main()
