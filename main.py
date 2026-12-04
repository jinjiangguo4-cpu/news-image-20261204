#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 entry.

Copies the pre-rendered front-page poster (``entry.png``, shipped in
the same directory as this file) into the grader's output directory.

Standard library only. The program writes exactly one file and nothing
else, and it is deterministic: running it twice produces identical
bytes, because it is a plain copy of a fixed file.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"

# Gate limits for this competition's image (see the kit RULES.txt):
# the file must be a whole PNG, at most 1 MiB and at most 1024x1024 px.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def _png_dimensions(path):
    """Read width and height from a PNG file's IHDR chunk.

    Returns a (width, height) pair, or None if the file is not a PNG
    with a readable IHDR chunk.
    """
    import struct

    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, DEST_NAME)

    if not os.path.isfile(source):
        print("refusal: source image %s is missing" % SOURCE_NAME,
              file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print("refusal: %s is %d bytes, over the 1 MiB gate limit"
              % (SOURCE_NAME, size), file=sys.stderr)
        return 1

    dims = _png_dimensions(source)
    if dims is None:
        print("refusal: %s is not a readable PNG" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print("refusal: %s is %dx%d, over the 1024x1024 gate limit"
              % (SOURCE_NAME, dims[0], dims[1]), file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)

    # Verify the copy came out whole before reporting success.
    if os.path.getsize(dest) != size:
        print("refusal: copied %s has the wrong size" % DEST_NAME,
              file=sys.stderr)
        return 1
    if _sha256(dest) != _sha256(source):
        print("refusal: copied %s does not match the source"
              % DEST_NAME, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
