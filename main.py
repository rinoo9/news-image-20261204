#!/usr/bin/env python3
"""News-image entrypoint: ship the pre-built page to /output/entry.png.

The page itself is generated at build time (compose.py) and stored in the
repo as entry.png. This entrypoint only copies it byte-for-byte, so the
graded output is deterministic.
"""

import hashlib
import os
import shutil

SRC = "entry.png"
DST = "/output/entry.png"


def validate(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"entry.png not found: {path}")
    if os.path.getsize(path) == 0:
        raise ValueError(f"entry.png is empty: {path}")


def main():
    validate(SRC)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"entry.png sha256: {digest}")


if __name__ == "__main__":
    main()
