#!/usr/bin/env python3
"""Entry for "The Pillow's Alibi: One Funny Line" on make.fun.

The winning line is:

    At 6:58 you flipped me to the cool side and smiled — that was a
    decision, not an accident.

Why it won (two local iterations, 42 candidates drafted across legalistic,
betrayed-accomplice, union-worker, reverse-hostage, smug-tempter, and
sleep-debt-accountant voices, scored on punchline surprise, pillow voice,
clarity, originality versus likely duplicates, and brevity; eight finalists
were then tightened and re-scored):

- It is unmistakably a pillow speaking: flipping to the cool side is a
  pillow-only experience, unlike generic "five more minutes" or snooze jokes
  that thousands of entries will share.
- The 6:58 timestamp makes it a true alibi — forensic, specific, and
  incriminating — rather than a vague claim of being too comfortable.
- The owner's smile is the visual tell of guilt, and the closing contrast
  ("a decision, not an accident") puts the punch word last.
- At 90 characters it is a single, instantly clear sentence, well under the
  160-character limit.

The closest finalists lost because the reverse-hostage line ("pinned under
your head") ends on a weaker word, the fingerprints/snooze line walks into
the most crowded frame in the field, the sleep-debt line is clever but less
pillow-specific, and the memory-foam pun is an obvious duplicate risk.
"""

import os
import sys
from pathlib import Path

LINE = (
    "At 6:58 you flipped me to the cool side and smiled "
    "\u2014 that was a decision, not an accident."
)
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies every entry rule."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains consecutive spaces")
    for char in line:
        if char in "\t\r\n" or ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(f"line contains a control character: {char!r}")
        if char.isspace() and char != " ":
            raise ValueError(f"line contains non-space whitespace: {char!r}")


def main() -> int:
    validate(LINE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    payload = LINE.encode("utf-8")  # no trailing newline
    output_path.write_bytes(payload)

    written = output_path.read_bytes()
    if written != payload:
        raise RuntimeError(
            f"verification failed: wrote {len(payload)} bytes, "
            f"read back {len(written)} bytes that differ"
        )

    print(f"wrote {len(LINE)} chars ({len(payload)} bytes) to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
