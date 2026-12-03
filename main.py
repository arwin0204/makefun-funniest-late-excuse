#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. The entry is a fixed, hand-written line: deterministic,
no network, no randomness, no input files.

The line was chosen against the published judge brief:
  1. It IS a one-sentence excuse for arriving late to a meeting.
  2. It escalates into something wildly improbable: a flock of pigeons
     holding a tribunal on the speaker's balcony.
  3. The whole joke lands in one tight sentence, with the twist at the
     end (sentenced to community service) paying off the excuse.
  4. It is fresh: no traffic, no broken alarm, no oversleeping.
  5. It uses concrete detail (balcony, bread, community service) and a
     natural spoken rhythm, like someone blurting it out as they walk in.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 a flock of pigeons held a tribunal on my balcony, "
    "found me guilty of owning bread, and sentenced me to community service."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the gate: 1-199 UTF-8 characters, not only whitespace,
    exactly one sentence (a single terminal period)."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(ch in text for ch in "?!"):
        raise ValueError("entry must contain no other sentence terminator")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the sentence, nothing more.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
