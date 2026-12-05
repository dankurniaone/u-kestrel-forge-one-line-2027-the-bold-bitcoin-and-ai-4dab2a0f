#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (or the path given as the first argument).
The line must be 1-180 characters of UTF-8 text.
"""
import os
import sys

LINE = (
    "Bitcoin closes 2027 above $250,000, pushed there by the AI swarm "
    "that caught the December 2026 dip at $41,541 and never sold a satoshi."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, gate is 1-180"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
