#!/usr/bin/env python3
"""Most of Me Was Here at Nine.

A one-line excuse for being late, built on a claim that is literally
true: an atom is mostly empty space, so by volume most of a person is
empty space too. The joke simply reports the arrival times of the two
parts separately -- the majority (the empty space) was punctual, and
only the small solid remainder turned up twelve minutes late.

The program writes that single line to /output/entry.txt and checks it
against the competition gate (UTF-8 text, 1 to 180 characters, one
line, not only whitespace) before writing, so a bad edit fails loudly
here instead of silently in the sandbox.
"""

import os
import sys
import tempfile

LINE = (
    "Sorry I'm late: atomically, I'm mostly empty space, so most of me "
    "was here at nine; the rest arrived at 9:12."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def check(line: str) -> None:
    """Raise ValueError unless the line passes the entry gate."""
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if the text is not encodable


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the line atomically so a partial file is never judged."""
    check(LINE)
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        # mkstemp makes the file 0600; the grader reads /output as a
        # different user, so the entry must end up world-readable.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
