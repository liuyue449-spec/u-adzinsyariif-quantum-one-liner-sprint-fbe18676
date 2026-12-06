#!/usr/bin/env python3
"""Quantum One-Liner Sprint: write one funny quantum line to entry.txt.

Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set,
otherwise to /output/entry.txt.
"""

import os

LINE = (
    "My dating profile says 'it's complicated' \u2014 I'm a quantum computer, "
    "so until you swipe, I'm simultaneously into you, ghosting you, "
    "and already married in another universe."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = LINE.strip()
    assert text, "line must not be empty"
    assert "\n" not in text, "line must be a single line"
    assert 1 <= len(text) <= 280, f"line must be 1-280 characters, got {len(text)}"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
