#!/usr/bin/env python3
"""One-sentence office joke entry for make.fun.

Writes the joke to $OUTPUT_DIR/entry.txt (default /output).
Deterministic, no network, stdlib only.
"""

import os

JOKE = (
    "My calendar is so full of syncs that I blocked off focus time, "
    "and someone immediately booked a sync to discuss why I blocked "
    "off focus time."
)


def main():
    text = JOKE
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    terminators = sum(text.count(c) for c in ".!?")
    assert terminators == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
