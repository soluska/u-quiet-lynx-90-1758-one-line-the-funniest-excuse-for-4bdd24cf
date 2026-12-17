#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt.

The bounty gate: UTF-8 text of 1 to 140 characters, not only white space.
The line below is 98 characters: a familiar setup (five alarms set with
good intentions) and a fresh punchline (the alarms organised overnight
and bargained collectively for snooze rights), harmless enough to say
to a manager with a straight face.
"""

import os

EXCUSE = (
    "Sorry I'm late: I set five alarms, but they unionized overnight "
    "and negotiated full snooze rights."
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
