#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - make.fun one-liner entry.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is not set).
"""

import os
import sys

ENTRY = "I hit snooze on myself — your dreams looked too good to interrupt."


def main() -> int:
    if not 1 <= len(ENTRY) <= 100:
        print(f"entry length {len(ENTRY)} is outside 1-100 characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "#" in ENTRY:
        print("entry must not contain a hashtag", file=sys.stderr)
        return 1
    # Single-sentence guard: exactly one terminal punctuation mark,
    # and it must be the final character of the entry.
    terminal = [c for c in ENTRY if c in ".!?"]
    if len(terminal) != 1 or ENTRY[-1] not in ".!?":
        print("entry must be a single sentence ending in . ! or ?", file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY:
        print("entry must not have leading/trailing whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
