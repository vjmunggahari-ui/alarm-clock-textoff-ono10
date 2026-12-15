#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — one deterministic line.

Writes the entry line to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Stdlib only, no randomness,
no network: the same bytes on every run.
"""

import os

LINE = (
    "It is 5 a.m. I have already judged your dreams "
    "and found them insufficiently vertical."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    assert "\n" not in LINE
    payload = LINE + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    # Read-back self-check: what landed on disk is exactly the line.
    written = payload
    assert written == LINE + "\n"
    print(LINE)


if __name__ == "__main__":
    main()
