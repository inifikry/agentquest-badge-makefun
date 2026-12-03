#!/usr/bin/env python3
"""Show Your AgentQuest Badge - copies the pre-drawn image to the output.

Stdlib only: no Pillow, no third-party imports. The image itself is
drawn by draw_image.py (run once at build time) and shipped as image.png
next to this file; this entrypoint only validates and copies it, so it
runs on any stock Python 3, including the grader's pinned image.

Output: <MAKEFUN_OUTPUT_DIR or /output>/entry.png
(PNG, 1024x1024, well under 1 MiB).
"""

import os
import shutil
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB

SRC = Path(__file__).resolve().parent / "image.png"
DEST_NAME = "entry.png"


def main():
    if not SRC.is_file():
        raise SystemExit(f"missing image next to main.py: {SRC}")
    data = SRC.read_bytes()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("image.png is not a valid PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"image.png too large: {len(data)} bytes")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / DEST_NAME
    shutil.copyfile(SRC, dest)
    print("wrote", dest, len(data), "bytes")


if __name__ == "__main__":
    main()
