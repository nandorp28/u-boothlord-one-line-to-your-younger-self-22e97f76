#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13 stdlib only, no network, deterministic.
"""

import os

LINE = "The river behind the house will be a parking lot by the time you're thirty — swim in it now, while it's still yours."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    chars = len(LINE)
    if not 1 <= chars <= 200:
        raise SystemExit(f"entry is {chars} characters, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    print(f"wrote {chars} characters to {path}")


if __name__ == "__main__":
    main()
