#!/usr/bin/env python3
"""Entry for make.fun's news-image-20261204 bounty.

The poster beside this file (entry.png, drawn by make_poster.py) sums up
the world news of Friday 4 December 2026. This program copies it to
/output/entry.png, where the grader reads it. Outside the grader's
container, MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Standard library only, no network, deterministic: two runs write the
same bytes. Like the kit's starter, it also names on stderr each gate
limit the picture is past (the gate refuses the picture, not the
program, which copies it either way).
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024


def picture_size(head):
    """(width, height) from a PNG's IHDR or a JPEG's frame header, else None."""
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    if len(head) < 3 or head[:3] != b"\xff\xd8\xff":
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
            continue
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
            continue
        seg_len = struct.unpack(">H", head[at + 2:at + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", head[at + 5:at + 9])
            return width, height
        at += 2 + seg_len
    return None


def picture_refusals(path):
    """Each gate limit the picture is past, one line each; none if within them."""
    size_bytes = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(min(size_bytes, 4 * 1024 * 1024))
    name = os.path.basename(path)
    found = []
    if size_bytes > MAX_BYTES:
        found.append(f"picture cap: {name} is {size_bytes:,} bytes (max {MAX_BYTES:,})")
    size = picture_size(head)
    if size is None:
        found.append(f"picture: {name} is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_W or size[1] > MAX_H:
        found.append(f"picture cap: {name} is {size[0]}x{size[1]} pixels (max {MAX_W}x{MAX_H})")
    if not found:
        return []
    facts = f"{size_bytes:,} bytes" if size is None else f"{size_bytes:,} bytes, {size[0]}x{size[1]} pixels"
    lines = [f"main.py: copied {name} ({facts}), but the gate refuses it "
             f"({len(found)} reason{'s' if len(found) > 1 else ''}):"]
    return lines + [f"  {line}" for line in found]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    # The grader reads exactly these bytes: refuse to claim success if
    # the copy came out short.
    if os.path.getsize(dest) != os.path.getsize(SRC):
        print(f"main.py: copied {os.path.basename(SRC)} but the copy is "
              f"short ({os.path.getsize(dest)} of {os.path.getsize(SRC)} bytes)",
              file=sys.stderr)
        sys.exit(1)
    for line in picture_refusals(SRC):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()
