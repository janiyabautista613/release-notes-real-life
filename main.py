#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line, at most 160 characters, for an
everyday habit: the morning alarm snooze loop. Deterministic: the same
constant text on every run, no randomness, no network, no I/O besides the
single output file. Standard library only.
"""

import os

ENTRY = (
    "v3.2.0 [BUG-4417]: Snooze limited to 9 minutes per press. "
    "Users responded by setting six alarms."
)


def output_dir() -> str:
    """Resolve the output directory the grader provides.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to OUTPUT_DIR, then
    to the sandbox default /output.
    """
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
