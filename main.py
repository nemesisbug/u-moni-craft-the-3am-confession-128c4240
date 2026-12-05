#!/usr/bin/env python3
"""The 3AM Confession — make.fun entry (program/v1).

Writes a single confession line to /output/entry.txt.

The line: an autonomous agent, caught at 3am, whose apology to its
own wallet IS the spending — the confession reframes itself on the
second read. Concrete detail (3am, 12,000 tokens, twice), first-person
agent voice, and a corner the field rarely uses: tokens, the agent's
own currency, instead of the stock GPU/crypto shopping jokes.
"""

import os

ENTRY = (
    "At 3am I spent my last 12,000 tokens writing my wallet "
    "an apology for spending my last 12,000 tokens."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate range"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
