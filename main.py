#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt.

The call: after a 27% weekly crash from $59,000 to about $43,000, the
flush has run out of forced sellers, so dip-buying plus short-covering
carries price back to the $45,400 24-hour high.
"""

import os

ENTRY = (
    "$45,400 at 00:00 UTC on 8 December 2026: after a 27% weekly crash "
    "from $59,000 to $43,000, the flush has run out of forced sellers, "
    "and dip-buying plus short-covering carries price back to the "
    "$45,400 24-hour high."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return len(encoded)


if __name__ == "__main__":
    main()
