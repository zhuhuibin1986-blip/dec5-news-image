#!/usr/bin/env python3
"""Emit the Dec 5 2026 front page for the make.fun news-image bounty.

Checks that entry.png sitting next to this script is a real PNG, then
copies it to the output directory (MAKEFUN_OUTPUT_DIR, or /output when
unset) as entry.png. Refuses anything over the 1 MiB entry limit.
Standard library only; run with Python 3.13.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
SOURCE_NAME = "entry.png"


def locate_source():
    """Return the path of the PNG bundled with this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def check_png(path):
    """Confirm the file starts with the PNG magic bytes; return its size."""
    with open(path, "rb") as handle:
        head = handle.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file (bad magic bytes)")
    return os.path.getsize(path)


def main():
    source = locate_source()
    if not os.path.isfile(source):
        print(f"error: {source} not found", file=sys.stderr)
        return 1

    size = check_png(source)
    if size > MAX_BYTES:
        print(
            f"error: {SOURCE_NAME} is {size} bytes, over the "
            f"{MAX_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1

    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, SOURCE_NAME)
    shutil.copyfile(source, target)
    copied = os.path.getsize(target)
    if copied != size:
        print(
            f"error: copied {copied} bytes but expected {size}; "
            "output may be incomplete",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
