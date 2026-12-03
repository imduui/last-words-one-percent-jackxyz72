#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""
import os

LINE = "Tell the charger I said thanks. Tell the flashlight I said nothing \u2014 it knows what it did."

def main():
    # The sealed scorer requires 1-200 chars, a single line, not only
    # whitespace. Enforce it here so a bad line fails loudly, not silently.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
