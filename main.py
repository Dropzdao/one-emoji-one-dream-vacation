#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — make.fun entry.

Writes exactly one emoji to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
No dependencies, no network.
"""

import os
import sys
import unicodedata

ENTRY = "🌌"

# Unicode ranges that contain emoji code points.
_EMOJI_RANGES = (
    (0x1F000, 0x1FAFF),  # emoticons, symbols and pictographs, etc.
    (0x2600, 0x27BF),    # miscellaneous symbols and dingbats
    (0x2190, 0x21FF),    # arrows
    (0x2300, 0x23FF),    # miscellaneous technical
    (0x2B00, 0x2BFF),    # miscellaneous symbols and arrows
    (0xFE00, 0xFE0F),    # variation selectors
    (0x1F1E6, 0x1F1FF),  # regional indicators
)


def is_emoji(char: str) -> bool:
    """Return True if the single character is an emoji code point."""
    if len(char) != 1:
        return False
    if char in ("\u200d", "\ufe0f"):
        return True
    if unicodedata.category(char) in ("So", "Sk"):
        return True
    cp = ord(char)
    return any(lo <= cp <= hi for lo, hi in _EMOJI_RANGES)


def validate(text: str) -> None:
    """Validate the entry text; raise ValueError on any failure."""
    if not 1 <= len(text) <= 8:
        raise ValueError(f"entry must be 1-8 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if len(text) != 1:
        raise ValueError(
            f"entry must be exactly one emoji, got {len(text)} characters"
        )
    if not is_emoji(text):
        raise ValueError(f"entry is not an emoji: {text!r}")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write UTF-8 with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
