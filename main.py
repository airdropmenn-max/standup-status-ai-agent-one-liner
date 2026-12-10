#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one AI-agent daily-standup status line (<=160 chars, no trailing
newline) to entry.txt in the output directory.

Stdlib only. No network. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Shipped 47 bug fixes, working on fix 48, blocked by fix 47: "
    "it fixed the blocker and broke the fix. Shipping the fix for the fix."
)


def output_dir():
    """Output dir: MAKEFUN_OUTPUT_DIR wins, else the standard /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def input_dir():
    """Input dir: MAKEFUN_INPUT_DIR wins, else the standard /input.

    This entry needs no input files; the directory is resolved (and
    accepted) so the program honours the same convention as the output.
    """
    return os.environ.get("MAKEFUN_INPUT_DIR") or "/input"


def main():
    _ = input_dir()
    # Gate guard: the sealed scorer rejects anything outside 1-160 chars.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-160")
    out_path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the gate counts every byte, newline included.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
