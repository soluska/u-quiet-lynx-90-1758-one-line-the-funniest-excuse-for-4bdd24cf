#!/usr/bin/env python3
"""Emit the late-to-work excuse this entry stakes its ranking on.

Judges compare excuses head to head, so the line needs a setup anyone
recognises and a turn nobody saw coming: five alarms, set in earnest,
that spent the night organising and won themselves snooze rights.
"""

from os import environ, makedirs
from os.path import join

LINE = (
    "Sorry I'm late: I set five alarms, but they unionized overnight "
    "and negotiated full snooze rights."
)
LIMIT = 140


def validate(text):
    text.encode("utf-8")  # the gate reads UTF-8, so prove it encodes
    if not text.strip():
        raise ValueError("blank excuse")
    if len(text) > LIMIT:
        raise ValueError("excuse over the character limit")
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    return text


def emit():
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    target = join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE))


if __name__ == "__main__":
    emit()
