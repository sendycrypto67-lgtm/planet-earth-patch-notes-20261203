"""Planet Earth v2.0 patch notes — one-liner entry."""

import os
import sys

ENTRY = "Fixed: rain no longer waits until you leave your umbrella at home to start."


def main() -> int:
    if not 1 <= len(ENTRY) <= 180:
        print("gate failed: entry must be 1-180 chars", file=sys.stderr)
        return 1
    if ENTRY.strip() == "" or "\n" in ENTRY or "\r" in ENTRY:
        print("gate failed: entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify exactly: same bytes, same length, still one line.
    with open(out_path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8") or b"\n" in raw or b"\r" in raw:
        print("verification failed: written file does not match entry", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
