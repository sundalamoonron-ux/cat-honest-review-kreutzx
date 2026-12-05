#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Competition: u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af
Writes one funny line to /output/entry.txt (UTF-8, 1-120 characters).

The line was picked by an internal pairwise tournament: 14 original
candidates, 13 matches over 4 rounds, judged against the house brief
(cat voice sizing up its person, hard twist, one concrete feline detail,
tight single line, past the can-opener / empty-bowl cliches). Winner: #13.
See CANDIDATES.md for the full bracket.
"""

import os

# Winning line (#13): a star-rating review in the cat's own voice -- the
# 3 a.m. zoomies policy remains strictly the cat's decision, and the human
# gets zero stars for the door policy. Sunbeam: five stars, as always.
LINE = "Five stars for the sunbeam, zero for the door policy, and the 3 a.m. zoomies remain strictly my decision."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
