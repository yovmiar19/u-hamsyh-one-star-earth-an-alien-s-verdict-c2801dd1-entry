#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic: the
entry text is a literal below and the output is identical every run.
"""

import os

ENTRY = (
    "Visited from Kepler-442b and the planet's only star shuts off for "
    "twelve hours each rotation while every local lies down unconscious "
    "until management turns it back on. "
    "One star; I paid for full days."
)


def validate_entry(text: str) -> None:
    """Runtime self-check: the entry must satisfy the bounty constraints."""
    assert text.strip(), "entry must not be whitespace-only"
    assert 1 <= len(text) <= 250, "entry must be 1-250 characters"
    sentences = [s for s in text.split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, "entry must be at most 2 sentences"
    assert "!" not in text, "entry must not contain '!'"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
