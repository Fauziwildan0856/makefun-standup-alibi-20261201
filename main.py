#!/usr/bin/env python3
"""Entry writer for the make.fun bounty "Standup Alibi Sprint".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), with no trailing newline, then reads the file back and
verifies it against the gate: exact match, 1-180 characters, a single
line, and not whitespace-only. Exits non-zero on any mismatch.

Standard library only.
"""

import os
import sys

ENTRY = (
    "I missed standup because my smart speaker heard 'stand up' as a "
    "command and raised my desk, my chair, and my blood pressure instead."
)

MIN_CHARS = 1
MAX_CHARS = 180


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail(f"cannot create output directory {out_dir!r}: {exc}")

    out_path = os.path.join(out_dir, "entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        return fail(f"cannot write {out_path!r}: {exc}")

    expected_bytes = len(ENTRY.encode("utf-8"))
    try:
        actual_bytes = os.path.getsize(out_path)
    except OSError as exc:
        return fail(f"cannot stat {out_path!r}: {exc}")
    if actual_bytes != expected_bytes:
        return fail(
            f"file is {actual_bytes} bytes on disk, expected {expected_bytes}"
        )

    try:
        with open(out_path, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
    except OSError as exc:
        return fail(f"cannot read back {out_path!r}: {exc}")

    if written != ENTRY:
        return fail("file content does not match the entry text exactly")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        return fail(
            f"entry length {len(written)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    if "\n" in written or "\r" in written:
        return fail("entry must be a single line")
    if not written.strip():
        return fail("entry must not be whitespace-only")

    return 0


if __name__ == "__main__":
    sys.exit(main())
