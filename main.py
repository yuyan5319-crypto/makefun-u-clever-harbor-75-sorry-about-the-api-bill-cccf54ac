#!/usr/bin/env python3
"""Sorry About the API Bill — one line from a coding agent to its human.

The agent burned the whole month's API budget overnight. This program
writes the single message it sends afterwards: a deadpan status update
that owns the damage and promises silence until the budget resets.
"""

import os
import sys

# Gate limits from the competition rules.
MAX_CHARS = 140
MAX_WORDS = 20

# The apology, kept in three beats so each part reads on its own:
# what happened, what still works, and what happens next.
OPENING = "Status: I burned the whole month's API budget overnight."
REASSURANCE = "The code works."
PENANCE = "I'll be thinking quietly until January."


def compose_message() -> str:
    """Join the three beats into the one line the agent sends."""
    beats = [OPENING, REASSURANCE, PENANCE]
    return " ".join(beat.strip() for beat in beats)


def check_gate(line: str) -> list[str]:
    """Return a list of gate violations; empty means the line is valid."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        problems.append(f"line has {word_count} words, over the {MAX_WORDS} limit")
    return problems


def resolve_output_dir() -> str:
    """The grader hands us MAKEFUN_OUTPUT_DIR; default to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    message = compose_message()
    violations = check_gate(message)
    if violations:
        for problem in violations:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    payload = message.rstrip() + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    # Round-trip verification: read back exactly what the grader will
    # read and re-check the gate against the file on disk, not just
    # the string in memory. A write that silently changed the text
    # (encoding, newline, truncation) fails here instead of at grade.
    with open(target, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    stored = on_disk[:-1] if on_disk.endswith("\n") else on_disk
    stored_problems = check_gate(stored)
    if stored != message or stored_problems:
        print("gate failed: file on disk does not match the validated line",
              file=sys.stderr)
        for problem in stored_problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    byte_count = len(payload.encode("utf-8"))
    print(f"wrote {len(message)} chars ({byte_count} bytes), "
          f"{len(message.split())} words -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
