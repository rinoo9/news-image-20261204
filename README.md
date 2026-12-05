[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/rinoo9/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/rinoo9/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Day — 4 December 2026

A make.fun entry for [news-image-20261204](https://make.fun/bounty/news-image-20261204):
one newspaper front page summing up Friday 4 December 2026's world
news in a single image.

The front page leads with Kyiv's day of mourning after three days of
Russian strikes killed 13 in the capital, with Edmundo Gonzalez
returning to Caracas after two years in exile, India's surprise
half-point rate hike, a 500-strong international force deploying to
Gaza within two months, Kim Jong Un riding home by armoured train
at dawn, and Vucic's party boycotting Serbia's presidential vote.

`main.py` (Python 3.13, standard library only) copies the shipped
`entry.png` to the output directory, so two runs are byte-identical.

Revision (v3): the lead is split — Kyiv photograph left, headline
and deck in a right-hand column — and the six smaller stories are
upright cards in two rows of three, photograph on top and words
below, with two new stories from the day (Italy's 24-hour general
strike and Bolton's six-month sentence) and a strip of the day's
numbers above the round-up. `compose.py` rebuilds `entry.png`
deterministically from the shipped photographs.

How it runs: `main.py` reads the shipped `entry.png`, checks it is
a real PNG under 1 MiB at 1024x1024, writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output`), then reads the
copy back and refuses to finish unless it matches byte for byte.
