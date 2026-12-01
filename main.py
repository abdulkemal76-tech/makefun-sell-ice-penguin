#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes the single winning pitch line to /output/entry.txt.
Python 3.13, standard library only.

Craft notes (judge criteria, in order):
  * on subject: a pitch that sells ice to a penguin, named Pablo;
  * funny on first read: the emperor penguins don't chew the furniture;
  * convincing: social proof (the emperor's table) plus a free first cube;
  * original: luxury upgrade, no snow / cold / fish joke;
  * tight: one named penguin, one number (10,000 BC), ends on the offer.
"""

import os

LINE = (
    "Pablo, the emperor penguins don't chew the furniture \u2014 "
    "they order hand-chipped glacier cubes, vintage 10,000 BC, "
    "served on slate. Your first cube is free."
)


def validate(text: str) -> str:
    """Return the line, or fail loudly if it breaks the gate."""
    text = text.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 199:
        raise SystemExit("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def main() -> None:
    text = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(out_path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != text:
        raise SystemExit("read-back mismatch: wrote %r" % written)
    print("wrote %d characters to %s" % (len(text), out_path))
    print(text)


if __name__ == "__main__":
    main()
