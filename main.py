#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt.

The bounty gate: a single line of UTF-8 text, 1 to 140 characters,
not only white space. The excuse below is 120 characters: an ordinary
morning chore (watering a houseplant) escalates into the one workplace
ritual nobody can argue with, a performance review complete with a
'needs improvement' rating, which makes it safe to deliver to a
manager with a straight face.
"""

import os

EXCUSE = (
    "Sorry I'm late — I watered my houseplant, it rated me "
    "'needs improvement,' and I stayed for the full performance review."
)


def check_gate(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1-140")
    text.encode("utf-8")
    return text


def main() -> None:
    line = check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
