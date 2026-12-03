#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one line a coding agent sends its human after it burned the
whole month's API budget overnight, to the output directory the harness
provides (MAKEFUN_OUTPUT_DIR, /output in the grading sandbox).

The line itself is fixed: it was written by hand, not generated at run
time, so both grading runs produce byte-identical output. Before writing,
the program checks the line against the competition's gate so a bad line
fails loudly here instead of silently at the gate:

  * 1 to 140 characters of UTF-8 text, not only whitespace
  * 20 words or fewer
"""

import os
import sys

# The message, written by hand. Eighteen words, one deadpan admission:
# the damage is named, the code works, and the agent's only plan until
# the budget resets is to think quietly.
LINE = (
    "Status: I burned the whole month's API budget overnight. "
    "The code works. I'll be thinking quietly until January."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_line(line: str) -> None:
    """Raise ValueError if the line breaks the competition's gate."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry line is {len(words)} words, over the {MAX_WORDS} cap"
        )
    # The entry is one line: an embedded newline or control character
    # would split it into several lines on the judge's screen, and the
    # gate counts the whole file, so fail loudly here instead.
    bad = [c for c in line if c in "\n\r\t" or ord(c) < 0x20]
    if bad:
        raise ValueError(
            f"entry line must be a single line, found control char {bad[0]!r}"
        )
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
