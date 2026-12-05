#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to my past
self moments before opening a 100x LUNA long at $80 — the trade that
went to zero in three days.

Deterministic: the same bytes on every run. No network, no input,
no randomness, no wall clock. Python 3 standard library only.
"""

import os

LINE = (
    "Don't open that 100x LUNA long at $80 \u2014 in three days it's "
    "worth less than the gas fee to close it, and Do Kwon is already gone.\n"
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Never remove the output directory itself: it may be root-owned
    # inside a sticky parent. Create it if missing, clear only its
    # contents (best effort), then write the entry file.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        try:
            if os.path.isfile(path) or os.path.islink(path):
                os.remove(path)
        except OSError:
            pass
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
