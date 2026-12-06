#!/usr/bin/env python3
"""news-image-20261207 route C — entrypoint for make.fun.

Copies the pre-rendered ./entry.png into $MAKEFUN_OUTPUT_DIR
(default /output) as entry.png, after validating that it is a
PNG no larger than 1024x1024 and no larger than 1048576 bytes.
Python 3 standard library only. Exits non-zero on any failure.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

SOURCE = Path("./entry.png")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"
MAX_EDGE = 1024
MAX_SIZE = 1048576
PNG_MAGIC = bytes.fromhex("89504e470d0a1a0a")


def die(message):
    print(f"entrypoint: {message}", file=sys.stderr)
    sys.exit(1)


try:
    data = SOURCE.read_bytes()
except OSError:
    die(f"cannot read {SOURCE} — render it first with python3 render.py")

if len(data) < 8 or data[:8] != PNG_MAGIC:
    die(f"{SOURCE} is not a PNG file")
# PNG header: width is the big-endian uint32 at offset 16,
# height the one at offset 20.
width, height = struct.unpack(">II", data[16:24])
if width > MAX_EDGE or height > MAX_EDGE:
    die(f"image is {width}x{height}, larger than {MAX_EDGE}x{MAX_EDGE}")
if len(data) > MAX_SIZE:
    die(f"image is {len(data)} bytes, larger than {MAX_SIZE}")

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SOURCE, TARGET)
if TARGET.stat().st_size != len(data):
    die(f"copied {TARGET} has the wrong size")
print(f"entrypoint: copied {SOURCE} ({len(data)} bytes, "
      f"{width}x{height}) -> {TARGET}")
