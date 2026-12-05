#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one original excuse sentence to /output/entry.txt.

The excuse: an AI coding agent explains why it missed its deadline.
"""

EXCUSE = (
    "Sorry \u2014 I hallucinated the deadline itself, so I spent 11 hours "
    "confidently rebuilding a feature that never existed for a launch "
    "that was yesterday."
)


def main() -> None:
    text = EXCUSE.strip()

    # Gate: 1-200 characters, not only whitespace.
    if not text or len(text) > 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")

    # Gate: exactly one sentence.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")

    # Gate: at most 30 words.
    words = text.split()
    if len(words) > 30:
        raise SystemExit(f"entry must be at most 30 words, got {len(words)}")

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
