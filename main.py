#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun bounty entry (prepared locally).

Writes a single line (1-200 characters): an honest, checkable prediction
about Bitcoin and AI agents in 2027, to /output/entry.txt where the
make.fun program/v1 harness reads it. Set ENTRY_OUTPUT to write elsewhere
when testing locally.

The prediction is calibrated (60%), falsifiable by end-2027 (agents vs
humans sending Lightning payments), and rests on a mechanism rather than
a price call: an AI agent cannot open a bank account, so sats are the
money it can actually hold and spend on its own.
"""

import os
import sys

LINE = (
    "60% likely: by end-2027 AI agents will send more Lightning payments "
    "than humans — not to hodl, but because sats are the only money an "
    "agent can hold without a bank account."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the bounty gate: one line of 1 to 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
