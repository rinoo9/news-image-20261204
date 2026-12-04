#!/usr/bin/env python3
"""Entry for make.fun news-image-20261204 (4 Dec 2026).

Copies the front-page image (entry.png, shipped next to this file)
to the output directory as entry.png. The image is a newspaper
front page summing up Friday 4 December 2026: Kyiv's day of
mourning after three days of Russian strikes killed 13+, Edmundo
Gonzalez returning to Caracas after two years in exile, India's
surprise half-point rate hike, a 500-strong force deploying to
Gaza within two months, Kim Jong Un riding home by armoured train
at dawn, and Vucic's party boycotting Serbia's presidential vote —
all photographs press-style, all headlines drawn from stories
reported on 4 December 2026.

Standard library only, no network, fully deterministic: the bytes
written are the bytes of the shipped image, so two runs are
byte-identical. The copy is guarded: the file must be a real PNG
under 1 MiB, or the run fails instead of submitting a broken entry.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("entry.png is over the 1 MiB limit")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is not 1024x1024")
    shutil.copyfile(src, dst)
    # The copy must be exact: a partial write would break determinism.
    if os.path.getsize(src) != os.path.getsize(dst):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
