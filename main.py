"""Dec 5, 2026 world news in one image (make.fun news-image-20261205).

The program copies the image baked into this repository to the output
directory as entry.png. It uses only the Python standard library, makes
no network calls, and writes the same bytes on every run.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
MAX_BYTES = 1_048_576


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    with open(source, "rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print(f"{IMAGE_NAME} is not a PNG file", file=sys.stderr)
            return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_NAME
    shutil.copyfile(source, target)
    size = target.stat().st_size
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
