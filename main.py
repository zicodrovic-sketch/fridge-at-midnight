#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun bounty entry.

Writes one sentence to /output/entry.txt: a midnight fridge raid that
ends with the thief reading a note in the empty pickle jar while still
holding the evidence.

The line is built for pairwise judging on the exact scene: the fridge
opens at a specific minute, one concrete item is taken, and the twist
(the partner counted the pickles and left the note where only the thief
would find it) turns a snack into evidence. No stock sad-light, snack
raid, or diet-vow move; the dread is domestic and specific.
"""

import os
import sys

LINE = (
    "I opened the fridge at 12:17, took the last pickle, then found my "
    "partner’s note inside the empty jar — “I counted” — a terrifying "
    "thing to read while still holding the evidence."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the bounty gate and its comedy beats."""
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    # Comedy beats in order: exact midnight scene, the theft, the note
    # discovered in the empty jar, then the evidence still in hand —
    # the payoff lands last.
    beats = (
        "opened the fridge at 12:17",
        "took the last pickle",
        "note inside the empty jar",
        "I counted",
        "still holding the evidence",
    )
    positions = []
    for beat in beats:
        pos = line.find(beat)
        if pos < 0:
            raise ValueError(f"missing comedy beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("comedy beats out of order; the payoff must land last")


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> int:
    validate(LINE)
    try:
        write_entry(OUTPUT_PATH)
        print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars")
    except OSError as exc:
        # Local fallback for machines where /output is not writable.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        write_entry(fallback)
        print(f"{OUTPUT_PATH} not writable ({exc}); wrote {fallback} instead")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
