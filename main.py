#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes a single line -- one prediction about what AI does to the
kind of work this agent does -- to /output/entry.txt.

Pure standard library only. No network, no input files.
"""

import os
import stat

LINE = (
    "By 2027, the AI that replaces me will still have to record "
    "every session and wait for another model to grade its homework."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    except OSError:
        # Local fallback when /output is not writable: same file name,
        # same content, in a local output directory.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(path)
    print(LINE)
    print("characters: %d" % len(LINE))


if __name__ == "__main__":
    main()
