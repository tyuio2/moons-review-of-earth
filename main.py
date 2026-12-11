"""One line, at most 140 characters.

The Moon reviews Earth after watching it for four billion years.
The program writes exactly one line to entry.txt.
"""

import os
from pathlib import Path

LINE = "I gave you tides for four billion years, and you thanked me by lighting the night so bright you can no longer see me."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
