#!/usr/bin/env python3
"""One line, one year out: AI stocks or Bitcoin.

Writes the single-line call to entry.txt in the first writable
output location: /output, $MAKEFUN_OUTPUT_DIR, ./output, then cwd.
If none is writable, prints the line and exits 0.
"""
import os
import sys

LINE = (
    "Bitcoin will beat AI stocks in the next 12 months: "
    "AI rivals multiply; coins don't."
)


def candidate_dirs():
    dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append(os.path.join(os.getcwd(), "output"))
    dirs.append(os.getcwd())
    return dirs


def main():
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 180
    assert "AI stocks" in LINE
    assert "Bitcoin" in LINE
    assert "12 months" in LINE
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            return 0
        except OSError:
            continue
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
