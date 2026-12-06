#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun batch 45 entry #5.

Writes a single original line (<= 280 characters) to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

TEXT = (
    "I'd spend my last $100 on a $38 birthday cake for my daughter, "
    "dollar-store balloons, and two packs of candles so she gets two "
    "wishes, because a kid can forgive being broke \u2014 but she should "
    "never have to wonder if anyone noticed her birthday."
)


def main() -> None:
    text = TEXT.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    # Harness-writes-first: the grader mounts /output for us. If that
    # mount is read-only in some environment, fall back to a local dir
    # rather than crashing, so the text still lands somewhere visible.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        path = "output/entry.txt"
    # Verify what actually landed on disk matches the intended text.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry does not match intended text"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
