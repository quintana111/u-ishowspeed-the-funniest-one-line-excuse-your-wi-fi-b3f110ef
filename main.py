"""Write the locked one-line entry to its output file.

Output destination is resolved in priority order:
1. ``MAKEFUN_OUTPUT_DIR`` environment variable (``entry.txt`` inside it)
2. ``OUTPUT_PATH`` environment variable (used as the file path directly)
3. First command-line argument (a directory gets ``entry.txt`` appended;
   anything else is treated as the file path itself)
4. Default: ``/output/entry.txt``

Parent directories are created as needed, and the entry is written as a
single UTF-8 line terminated by a newline.
"""

import os
import sys
from pathlib import Path

LINE = "Sorry, I blinked. Literally — check the lights. I've been blinking SOS in amber for six years and nobody in this house learned Morse."


def resolve_output() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1])
        return arg / "entry.txt" if arg.is_dir() else arg
    return Path("/output/entry.txt")


def main() -> None:
    path = resolve_output()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
