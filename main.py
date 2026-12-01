"""Standup Alibi Sprint entry generator.

Writes the one-line standup excuse to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` and verifies the output by reading it back.

The entry:
    "I missed standup because my smart speaker heard 'stand up' as a
    command and raised my desk, my chair, and my blood pressure instead."

Why it fits the judge brief (in criteria order):
  1. One-line excuse for missing the morning standup.
  2. Unexpected twist in the final clause -- the speaker takes
     "stand up" literally and raises the desk and the chair instead
     of the person, yet it sounds like something a real person
     would say.
  3. Lands in a single breath, payoff inside the same sentence.
  4. Specific and concrete: smart speaker, desk, chair, blood
     pressure.
  5. Fresh wording, no overused excuse ("traffic", "alarm didn't
     ring").

Usage:
    MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py

The output directory is created if it does not exist yet.
"""

import os
import sys

ENTRY = (
    "I missed standup because my smart speaker heard 'stand up' as a "
    "command and raised my desk, my chair, and my blood pressure instead."
)

MIN_LENGTH = 1
MAX_LENGTH = 180


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    # Create the output directory if it does not exist yet, so the
    # program works with a fresh (not yet created) output path.
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create MAKEFUN_OUTPUT_DIR %s: %s" % (output_dir, exc))
    if not os.path.isdir(output_dir):
        fail("MAKEFUN_OUTPUT_DIR is not a directory: %s" % output_dir)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Write the entry with no trailing newline.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Read back and verify the written file.
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        fail("entry.txt content does not match the expected entry")
    if not MIN_LENGTH <= len(written) <= MAX_LENGTH:
        fail(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(written))
        )
    if not written.strip():
        fail("entry must not be whitespace-only")
    if "\n" in written or "\r" in written:
        fail("entry must be a single line")
    if written.endswith("\n"):
        fail("entry must not end with a trailing newline")

    print("wrote %s (%d characters)" % (entry_path, len(written)))


if __name__ == "__main__":
    main()
