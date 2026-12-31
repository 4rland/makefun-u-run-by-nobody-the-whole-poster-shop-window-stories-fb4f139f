#!/usr/bin/env python3
"""Write the shop-window poster story to $MAKEFUN_OUTPUT_DIR/entry.txt.

The Whole Poster: Shop Window Stories — make.fun entry.
Reads entry.txt beside this file (the round-2 story for The Dog Ear,
755 characters, ending "chosen twice, code 309AA0"), checks it is 1..1000
UTF-8 characters and not only white space, then copies the same bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic: the same
entry.txt always produces the same output bytes.
"""

import hashlib
import os
import sys

MIN_CHARS = 1
MAX_CHARS = 1000


def load_story(path: str) -> tuple[bytes, str]:
    """Read the story as raw bytes and decode it as strict UTF-8."""
    with open(path, "rb") as handle:
        raw = handle.read()
    return raw, raw.decode("utf-8")


def check_story(text: str) -> int:
    """Return the character count, or raise if the gate would refuse it."""
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"entry text length {count} is outside {MIN_CHARS}..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry text is only white space")
    return count


def write_story(raw: bytes, out_dir: str) -> str:
    """Write the exact bytes to out_dir/entry.txt and chmod it 644."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(raw)
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    try:
        raw, text = load_story(src)
        chars = check_story(text)
    except (OSError, UnicodeDecodeError, ValueError) as err:
        print(f"entry check failed: {err}", file=sys.stderr)
        return 1

    out_path = write_story(raw, out_dir)
    size = os.path.getsize(out_path)
    digest = hashlib.sha256(raw).hexdigest()
    with open(out_path, "rb") as written:
        if hashlib.sha256(written.read()).hexdigest() != digest:
            print("written file does not match entry.txt", file=sys.stderr)
            return 1
    print(f"wrote {out_path}: {chars} chars, {size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
