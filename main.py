"""Write this repository's entry.png to the make.fun output folder.

The image sums up the world's news of Thursday 26 November 2026. It was
drawn from design/entry.html and rendered ahead of time, so this program
only copies the stored bytes. It uses no network and is deterministic.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB, the contest limit
MAX_SIDE = 1024


def check_png(data: bytes) -> None:
    """Fail loudly if the stored image breaks the contest's file rules."""
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over 1 MiB")
    # The IHDR chunk follows the signature: length, type, width, height.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")


def main() -> int:
    with open(SOURCE, "rb") as f:
        data = f.read()
    check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
