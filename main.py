"""One-line excuse for being late.

Writes a single original, funny excuse to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 140

LINE = "Sorry I'm late \u2014 my phone died at 4%, so I had to navigate by vibes and one very confident pigeon."


def validate(line):
    if not line.strip():
        print("error: entry is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in line.strip():
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) < 1 or len(line) > MAX_CHARS:
        print(f"error: entry must be 1-{MAX_CHARS} chars, got {len(line)}",
              file=sys.stderr)
        sys.exit(1)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
