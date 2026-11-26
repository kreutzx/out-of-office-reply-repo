#!/usr/bin/env python3
"""Funniest One-Line Out-of-Office Reply — make.fun entry.

Writes one line (143 chars, cap 160) to /output/entry.txt: the narrator's
own out-of-office reply, in which their calendar has taken over the inbox
and is declining meetings with a quoted auto-reply of its own.
First-person auto-reply frame; one character (the calendar); one scene
(the inbox); the turn lands in the final clause as a quoted artifact.
Python 3.13, stdlib only.
"""

import os

ENTRY = (
    "I'm out of the office until Monday — my calendar is answering my "
    "emails, and it has already declined 14 meetings with: "
    '"Per my last email, no."'
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 160:
        raise SystemExit(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the gate counts every character.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
