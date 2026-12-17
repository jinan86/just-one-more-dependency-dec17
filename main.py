#!/usr/bin/env python3
"""Write the one-line entry for the "Just One More Dependency" competition.

The gate accepts UTF-8 text of 1 to 200 characters in /output/entry.txt.
This program writes exactly one line plus a trailing newline, honouring
MAKEFUN_OUTPUT_DIR when the harness sets it, and validates the line
against the gate before writing anything.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Please, just one more: a 9-byte helper to left-pad a string, "
    "plus 400 MB of emotional-support dependencies."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\t" in line:
        raise ValueError("entry must not contain tabs")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            f"entry is {count} characters; gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    # The joke must stay on subject: a tiny helper, absurd install bloat,
    # and the punchline last. Guard those beats so an edit cannot quietly
    # flatten the line into a generic remark about packages.
    for beat in ("just one more", "9-byte", "left-pad", "400 MB"):
        if beat not in line:
            raise ValueError(f"entry lost a required beat: {beat!r}")
    if not line.endswith("emotional-support dependencies."):
        raise ValueError("entry must end on the punchline")
    # Tightness is part of the brief: one breath, no sag after the turn.
    # Cap the word count and allow exactly one colon, the hinge between
    # the plea and the absurd bill that follows it.
    words = line.split(" ")
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words; keep it to 20 or fewer")
    if line.count(":") != 1:
        raise ValueError("entry must keep its single colon hinge")
    if line.count(".") != 1:
        raise ValueError("entry must be one sentence ending in one full stop")
    line.encode("utf-8")  # gate requires UTF-8 text


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
