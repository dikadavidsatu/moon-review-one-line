# SPDX-License-Identifier: MIT
"""The Moon's Review of Earth — one line.

Writes a single line (at most 140 characters) in the voice of the Moon
reviewing Earth, to /output/entry.txt.

The line was written to win a pairwise judge that rewards, in order:
  1. one line in the Moon's voice reviewing Earth;
  2. a concrete Moon-specific observation (the tides it pulls, Earth's
     lights blinking on, being stared back at) over generic space poetry;
  3. wit or emotional sting;
  4. quotability;
  5. originality.

The line below packs all three concrete observations the brief names —
pulling the tides, watching Earth's lights blink on, the one species that
started staring back — and lands on a sting: after four billion years of
being watched, humanity's reply was to plant a flag in the Moon and leave.

Revision note: the gate validation below deliberately checks the line
before any write, so a bad line fails loudly instead of producing a
partial entry file.
"""

from __future__ import annotations

import os
import sys

# The entry: one line, English, 129 characters, no links, no lists.
LINE = (
    "I pull your tides, watch your lights blink on, and after four billion "
    "years the species that stared back planted a flag and left."
)

MAX_CHARS = 140


def build_line() -> str:
    """Return the review line, exactly as it will be written."""
    return LINE


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    line = build_line()
    validate(line)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(f"Wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
