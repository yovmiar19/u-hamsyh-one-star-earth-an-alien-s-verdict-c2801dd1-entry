#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic: the
entry text is a literal below and the output is identical every run.
"""

import os

ENTRY = (
    "Check-in took four billion years of evolution and still no one at "
    "reception could explain the checkout policy. "
    "One star; I came for the oceans and left with a parking ticket."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
