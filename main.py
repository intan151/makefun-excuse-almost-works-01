#!/usr/bin/env python3
"""The Excuse That Almost Works — make.fun bounty
u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5.

Writes one line (<=20 words, 1-140 chars): the excuse a gamer texts
the boss to skip work on GTA 6 launch week, to /output/entry.txt.
Stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Sorry, the dentist moved my filling to today and the numbness "
    "lasts all afternoon, can't talk to customers like this"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 140, "entry outside 1-140 characters"
    assert written.strip(), "entry is only whitespace"
    assert "\n" not in written, "entry must be a single line"
    assert len(written.split()) <= 20, "entry over 20 words"
    assert "  " not in written, "entry has a double space (reads rehearsed)"
    print(f"{ENTRY} [{len(written.split())} words, {len(written)} chars]")


if __name__ == "__main__":
    main()
