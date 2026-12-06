#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Competition: u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af
Writes one funny line to /output/entry.txt (UTF-8, 1-120 characters).

v2 line: the 3 a.m. zoomies are not a tantrum or a phase — they are the
cat's nightly audit of the ankles its human leaves outside the duvet.
One concrete feline detail (the bare ankle under the duvet, named in the
judge's own brief) does the work, and the twist lands on the last words:
the cat is the one doing the reviewing, and the zoomies are the review.
"""

import os

# v2 line (105 characters): a review in the cat's own voice — the zoomies
# reframed as a nightly audit, with the bare-ankle detail the judge brief
# names and no neighbour in our R2 band used.
LINE = "The 3 a.m. zoomies are not a phase; they are my nightly audit of every ankle he leaves outside the duvet."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must be one complete sentence"
    assert line == LINE, "entry must match the reviewed line exactly"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
