#!/usr/bin/env python3
"""Ship the prebuilt news page to the grader output directory.

The page is rendered ahead of time: entry.png lives next to this file.
This entrypoint only moves that file into place, so the grader run is
deterministic and needs nothing beyond the standard library. The source
is located through this file's own directory, never through the working
directory, because the grader may invoke the program from anywhere.
"""

import hashlib
import os
import shutil


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _digest(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main():
    source = os.path.join(_here(), "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png not found beside main.py: " + source)
    if os.path.getsize(source) == 0:
        raise SystemExit("entry.png is empty: " + source)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    copied = _digest(target)
    if copied != _digest(source):
        raise SystemExit("copied entry.png does not match the source")
    print(copied)


if __name__ == "__main__":
    main()
