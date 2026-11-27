#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes one line of quiet, earned pride to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-240 characters, not whitespace-only.
"""
import os
import sys

LINE = "She failed her driving test four times, then drove her mother to the hospital herself, hands steady the whole way."


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text = LINE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 240:
        print(f"entry is {len(text)} characters, over the 240 limit", file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry should end with a period", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
