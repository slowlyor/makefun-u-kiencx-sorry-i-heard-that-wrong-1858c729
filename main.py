#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes a single line to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing them. Deterministic,
standard library only, no network access.
"""

from pathlib import Path

LINE = (
    "Sorry, I heard 'call Mom' as 'cancel Mom,' so I "
    "unsubscribed her from your life. She took it surprisingly well."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Enforce the competition gate locally: 1-140 chars, not only
    # whitespace, valid UTF-8. Fail loudly instead of shipping a
    # line the sealed scorer would reject.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    LINE.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
