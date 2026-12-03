#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — entry program.

Writes the funniest one-line excuse an alarm clock gives for failing to
wake its owner to /output/entry.txt (1-100 chars). The excuse is spoken
by the clock itself, in first person: it snoozed itself, because the
owner looked so peaceful. A fresh twist on snooze material, with a
personality behind the line rather than a generic apology.
"""

import os

PITCH = (
    "I snoozed myself. You looked so peaceful I decided we both "
    "deserved a lie-in."
)


def main(out_dir: str | None = None) -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 100, f"line is {len(text)} chars, must be 1-100"
    assert text.strip() == text and "\n" not in text, "must be one line"
    # MAKEFUN_OUTPUT_DIR exists only for local testing without touching
    # the shared /output mount; the sandbox always uses /output.
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
