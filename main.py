#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one short, funny Yelp review written by a dog about the vet
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

REVIEW = (
    "The vet poked my butt, weighed me in front of everyone, "
    "and billed my human for the privilege. "
    "Five stars \u2014 the biscuit was worth the humiliation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
