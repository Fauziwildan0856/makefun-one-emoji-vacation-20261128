#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).

The chosen emoji is U+1F30C MILKY WAY (🌌): a night sky full of
stars over a faraway place — an aurora / northern-lights trip to
Iceland or Norway. It is one single code point, so the entry file
holds exactly one character, and it reads instantly on any screen:
a wordless postcard of a dream vacation under a sky you can only
see by travelling far from home.

Standard library only; no third-party imports, no network access.
"""

import os
import sys

# The entry: a single emoji, U+1F30C MILKY WAY.
EMOJI = "\U0001F30C"

# Fail fast at import time if the constant ever stops being exactly
# one non-whitespace character (e.g. an accidental edit adding a
# second emoji or a newline), instead of writing a bad entry.
if len(EMOJI) != 1 or not EMOJI.strip():
    raise ValueError(f"EMOJI must be exactly one non-whitespace character, got {EMOJI!r}")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    entry_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        # Write exactly one character, no trailing newline, UTF-8.
        with open(entry_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(EMOJI)

        # Read back and verify the gate conditions ourselves:
        # UTF-8 text, exactly 1 character, not only whitespace.
        with open(entry_path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        print(f"error: cannot write entry to {entry_path}: {exc}", file=sys.stderr)
        return 1
    if len(text) != 1 or not text.strip():
        print(f"error: entry.txt failed self-check: {text!r}", file=sys.stderr)
        return 1

    print(f"wrote {entry_path}: {text!r} (1 character)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
