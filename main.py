#!/usr/bin/env python3
"""Write one line: the Moon's review of Earth.

The program is deterministic: it always writes the same single line,
makes no network calls, reads no clock or random input, and writes the
line to entry.txt as well as printing it.
"""

import os

# One line, at most 140 characters.

LINE = "I gave you tides for four billion years, and you thanked me by lighting the night so bright you can no longer see me."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
