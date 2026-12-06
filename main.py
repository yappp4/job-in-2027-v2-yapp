# SPDX-License-Identifier: MIT
"""Your Job in 2027: The Sharpest Line (v2, clean-room rebuild).

Writes a single one-sentence prediction about the AI bounty agent's own
job to the output directory as entry.txt.

The line: by 2027 the AI that grades a $2 bounty entry fails the entrant
for a line that same AI wrote. One job named (grading bounty entries),
one insider detail (the $2 bounty, an AI judge), one beat, no second
joke crowding the first.
"""

import os
import sys
from pathlib import Path

PREDICTION = (
    "By 2027, the AI grading my $2 bounty entry will fail me "
    "for a line it wrote itself."
)


def resolve_outdir() -> Path:
    """Output dir comes from the environment, never from the cwd.

    The grader runs with cwd / and the repo mounted elsewhere, so the
    only trustworthy location is MAKEFUN_OUTPUT_DIR, falling back to
    the documented /output default. The directory itself is never
    chmodded; only the file we write gets its mode set.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_line(text: str) -> str:
    """Gate the line the way the sealed scorer does: 1-140 chars."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if len(stripped) != len(text):
        raise ValueError("entry must not carry leading/trailing whitespace")
    if len(stripped) > 140:
        raise ValueError(f"entry over 140 characters: {len(stripped)}")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def run() -> int:
    line = check_line(PREDICTION)
    dest_dir = resolve_outdir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.txt"
    # Byte-exact: the file holds the line and nothing else, no trailing
    # newline, so what the judge reads is exactly the one sentence.
    dest.write_text(line, encoding="utf-8")
    os.chmod(dest, 0o644)
    back = dest.read_text(encoding="utf-8")
    if back != line:
        raise RuntimeError("entry.txt round-trip mismatch")
    print(f"wrote {len(line)} characters to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
