#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes the patch note to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), creating the output directory first. The gate
requires UTF-8 text of 1-180 characters, not only whitespace, so the
program checks that itself before writing and reads the file back to
verify the exact bytes.
"""

import os
import sys

ENTRY = "Fixed: rain no longer waits until you leave your umbrella at home to start."


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        sys.exit(f"gate fail: entry is {len(text)} characters, must be 1-180")
    if not text.strip():
        sys.exit("gate fail: entry is only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("gate fail: entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(out_path, encoding="utf-8") as f:
        if f.read() != text:
            sys.exit("verify fail: written entry differs from the entry")
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
