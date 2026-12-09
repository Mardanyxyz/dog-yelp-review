#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (make.fun bounty entry).

Writes one line to /output/entry.txt: a funny Yelp review written by a dog
about the squirrel outside his window, in the dog's voice, with dog
priorities (squirrels, windows, stars) driving the verdict.
"""

import os

REVIEW = (
    "The squirrel outside my window has mocked me for three years straight. "
    "One star for the squirrel, five stars for the window holding him back."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200 chars,
    # a single line, not only white space.
    assert 1 <= len(REVIEW) <= 200, f"review is {len(REVIEW)} chars, gate is 1-200"
    assert "\n" not in REVIEW, "review must stay one line"
    assert REVIEW.strip(), "review must not be only white space"
    assert REVIEW == REVIEW.strip(), "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == REVIEW, "entry.txt on disk does not match the review"
    print(f"Wrote {len(REVIEW)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
