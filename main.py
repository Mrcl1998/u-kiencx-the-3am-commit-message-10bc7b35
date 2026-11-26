#!/usr/bin/env python3
"""Write the 3AM commit message entry to /output/entry.txt."""

import os

TEXT = "fix: the bug was me. I deleted myself from the repo. merge before I change my mind"

MAX_CHARS = 139


def validate(text):
    """Mirror the sealed gate: 1-139 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 139 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry is over 139 bytes")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader reads /output as a different user: the file must be
    # world-readable. Never chmod /output itself (uid 65534 cannot).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
