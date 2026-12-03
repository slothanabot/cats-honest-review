#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (make.fun entry).

Writes the cat's one-line review of its human to entry.txt.
Pure Python 3 stdlib, no network, no reads outside this repo.
"""

import os

REVIEW = (
    "Five stars for the warm laptop bed; one star for the 3am zoomies "
    "curfew \u2014 I live here, he just pays rent."
)
# 105 characters, one line, no trailing newline: the gate counts the
# file's characters, so the entry is written exactly as held here.


def main():
    text = REVIEW
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"review must be 1-120 chars, got {len(text)}"
    assert text.strip(), "review must not be only whitespace"
    assert "\n" not in text, "review must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read and re-check what actually landed on disk.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the review"
    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
