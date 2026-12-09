#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - make.fun entry.
Writes one line (82 chars, under the 140-char limit) to /output/entry.txt
when run by the make.fun grader as `python3 -P -s /bot/main.py`.
"""
import os
import sys

LINE = "refactor: tiny cleanup, 214 files changed, 0 regrets, please don't review the diff"

def main():
    # The bounty gate requires exactly one line, 1-140 characters.
    line = LINE.rstrip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line must be 1-140 chars, got {len(line)}")
    # MAKEFUN_OUTPUT_DIR is set by the make.fun grader; an empty value
    # means the default /output. Strip it so a blank env var cannot
    # produce a relative path.
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    # Fallback for local testing: if /output is not writable, use ./output
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    except (PermissionError, OSError):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    print(line)
    return 0

if __name__ == "__main__":
    sys.exit(main())
