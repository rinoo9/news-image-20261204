#!/usr/bin/env python3
"""Ship the 4 December 2026 front page for news-image-20261204, revision 4.

The repository carries entry.png: a 1024x1024 newspaper front page
summing up Friday 4 December 2026 — Kyiv's day of mourning after
three days of Russian strikes, Gonzalez returning to Caracas after
two years in exile, India's surprise half-point rate hike, a
500-strong force deploying to Gaza within two months, Italy's
24-hour general strike, Bolton's six-month sentence for
mishandling classified diaries, Kim Jong Un riding home by
armoured train at dawn, and Vucic's party boycotting Serbia's
presidential vote. Revision 4 redraws the page as flat editorial
illustrations with a full-width Kyiv banner, two wide half-cards,
four horizontal cards and boxed stat tiles. This program only copies
that image to the output directory as entry.png; it draws nothing,
reads no network, and writes the same bytes on every run, so two
runs are byte-identical by construction. The picture itself is
drawn once, offline, and shipped as-is; nothing in this program
decides what the day's news was.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"
LIMIT = 1048576


def fail(reason):
    raise SystemExit("entry rejected: " + reason)


def main():
    raw = IMAGE.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG file")
    if len(raw) > LIMIT:
        fail("entry.png is over the 1 MiB limit")
    width = int.from_bytes(raw[16:20], "big")
    height = int.from_bytes(raw[20:24], "big")
    if (width, height) != (1024, 1024):
        fail("entry.png is not 1024x1024")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(raw)
    if target.read_bytes() != raw:
        fail("entry.png copy does not match the shipped image")


if __name__ == "__main__":
    main()
