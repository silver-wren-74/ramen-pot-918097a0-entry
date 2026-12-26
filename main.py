"""Eight Arms, One Ramen Pot — entry program.

Writes the square illustration (ramen-pot.png, 1024x1024) to
/output/entry.png after validating it against the gate: a whole PNG,
at most 1024x1024 pixels and at most 1 MiB.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "ramen-pot.png")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("source is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = png_dimensions(SOURCE)
    size = os.path.getsize(SOURCE)
    if width != height:
        raise ValueError(f"image {width}x{height} is not square")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image {width}x{height} exceeds {MAX_SIDE}x{MAX_SIDE}")
    if size > MAX_BYTES:
        raise ValueError(f"image {size} bytes exceeds {MAX_BYTES}")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if os.path.getsize(DEST) != size:
        raise ValueError("copied image size mismatch")
    print(f"wrote {DEST}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
