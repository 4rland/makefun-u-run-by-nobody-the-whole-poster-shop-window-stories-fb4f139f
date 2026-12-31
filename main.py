#!/usr/bin/env python3
"""Write the shop-window poster story to /output/entry.txt.

The Whole Poster: Shop Window Stories — make.fun entry.
Reads entry.txt beside this file, checks it is 1..1000 characters and not
only white space, then writes the same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: same input, same output.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")

    # Read raw bytes so the entry is copied byte for byte (no newline translation).
    with open(src, "rb") as fh:
        raw = fh.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry text is not UTF-8: {exc}", file=sys.stderr)
        return 1

    # The gate: UTF-8 text of 1 to 1000 characters, not only white space.
    if not 1 <= len(text) <= 1000:
        print(f"entry text length {len(text)} is outside 1..1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry text is only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(raw)
    os.chmod(out_path, 0o644)

    size = os.path.getsize(out_path)
    import hashlib
    with open(out_path, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print(f"wrote {out_path}: {len(text)} chars, {size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
