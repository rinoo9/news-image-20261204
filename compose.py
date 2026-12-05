#!/usr/bin/env python3
"""Draw the 4 December 2026 front page, revision 3 (1024x1024 PNG).

One newspaper page, "THE WORLD IN ONE DAY", for Friday 4 December
2026. Eight stories from that day's reporting, each with a picture
except the round-up at the foot:

- Kyiv: a day of mourning after three days of Russian strikes
  killed 13 in the capital, four of them in an Obolon mall.
- Caracas: exiled opposition leader Edmundo Gonzalez flies home
  after two years in Spain, met by crowds and by Nobel laureate
  Maria Corina Machado, after Maduro's removal.
- India: the Reserve Bank surprises with a half-point rate hike
  to 6%, its biggest rise since 2022.
- Gaza: about 500 international troops are due to deploy within
  two months as a stabilisation force, outlined by a US general.
- Italy: a 24-hour general strike halts trains, flights and
  schools in Milan, Rome, Bologna and beyond.
- Washington: former Trump adviser John Bolton is sentenced to
  six months in prison and a $2.25m fine for mishandling
  classified diaries.
- Korea: Kim Jong Un rides home by armoured train at dawn after
  his state visit to China.
- Serbia: the ruling party boycotts the 27 December presidential
  vote, leaving the Student List nominee the clear favourite.

Layout, top to bottom: masthead; the Kyiv lead split across the
page, photograph on the left and headline with deck on the right;
two rows of three upright cards, photograph on top and words
below; a one-line strip of the day's numbers; then the round-up.
The build is fully fixed — same typefaces, same positions, same
photographs, no randomness, no network, no clock — so running it
twice writes identical bytes.

Run: python3 compose.py — writes entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
EDGE = 20
PAPER = (247, 243, 233)
INK = (18, 24, 38)
RED = (178, 34, 34)
GREY = (88, 90, 94)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

SHOTS = {
    "kyiv": "media-generation-hero-kyiv-0-44031e5b-bfe9-4f3a-b831-c2b240945b63.png",
    "caracas": "media-generation-venezuela-arrival-0-2f09a6f9-6dfd-4d09-9e0e-0e980bd168e1.png",
    "india": "media-generation-india-rbi-0-ee93459b-b917-4c69-a2ef-2a4b8c438f59.png",
    "gaza": "media-generation-gaza-force-0-86c12d2e-911d-4563-b04c-25c9c73c316d.png",
    "italy": "media-generation-italy-strike-0-c1ffa65b-1c6d-4050-93e7-860bf2f44d59.png",
    "bolton": "media-generation-bolton-court-0-148a3f3b-f973-4c93-8a76-3cc7957d0eb2.png",
    "korea": "media-generation-kim-train-0-1078e667-0002-4289-98b9-3fe1fc5ab988.png",
    "serbia": "media-generation-serbia-parliament-0-d6b5efec-a400-4925-a5f9-775cd5d904db.png",
}

TITLE = "THE WORLD IN ONE DAY"
DATE = "FRIDAY, 4 DECEMBER 2026"

LEAD_TAG = "KYIV"
LEAD_HEAD = "Kyiv mourns after three days of strikes kill 13"
LEAD_DECK = ("A day of mourning in the capital; four died when a mall "
             "in Obolon was hit. Zelenskyy seeks more interceptors "
             "as a fresh evening attack wounds 11 more.")
LEAD_NOTE = "A shopping centre in Obolon was among the sites hit."

GRID = [
    ("CARACAS", "caracas",
     "Gonzalez comes home after two years in exile",
     "Crowds greet him in Caracas, with Nobel laureate Machado at his side."),
    ("INDIA", "india",
     "Central bank surprises with a half-point hike",
     "Key rate rises to 6%, its biggest hike since 2022; the rupee firms."),
    ("GAZA", "gaza",
     "500-strong force to deploy to Gaza in two months",
     "International stabilisation force outlined by a US general."),
    ("ITALY", "italy",
     "General strike halts Italy for 24 hours",
     "Trains, flights and schools stop in Milan, Rome and Bologna."),
    ("WASHINGTON", "bolton",
     "Bolton gets six months over classified diaries",
     "Ex-Trump aide also fined $2.25m; judge says he should have known better."),
    ("KOREA", "korea",
     "Kim rides home by armoured train at dawn",
     "State visit to China ends after Xi talks and a Tianjin port tour."),
]

NUMBERS = ("13 killed in Kyiv  \u00b7  500 troops for Gaza  \u00b7  "
           "6% India\u2019s new rate  \u00b7  6 months for Bolton  \u00b7  "
           "24h Italy strike")

ROUNDUP = ("Serbia\u2019s ruling party boycotts the 27 December "
           "presidential vote  \u00b7  Trump signs permitting overhaul, "
           "touts Keystone XL  \u00b7  Abby Choi murder verdict in Hong "
           "Kong  \u00b7  Nepal declares 4,000 missing flood victims "
           "dead  \u00b7  US payrolls fall 6,000 in November  \u00b7  "
           "Bitcoin tumbles 12% in a day")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, fnt, color, width, step):
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=color)
        y += step
    return y


def rule(d, y, weight=2):
    d.line([(EDGE, y), (W - EDGE, y)], fill=INK, width=weight)


def crop_fill(im, w, h, anchor=0.5):
    """Scale the picture to cover (w, h), cropping the band at anchor."""
    sw, sh = im.size
    k = max(w / sw, h / sh)
    nw, nh = int(sw * k + 0.5), int(sh * k + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = max(0, min(nh - h, int((nh - h) * anchor)))
    return im.crop((left, top, left + w, top + h))


def shot(name, w, h, anchor):
    path = os.path.join(HERE, SHOTS[name])
    return crop_fill(Image.open(path).convert("RGB"), w, h, anchor)


def masthead(d):
    mid = W // 2
    d.text((mid, 6), TITLE, font=font(SERIF, 46), fill=INK, anchor="ma")
    d.text((mid, 58), DATE, font=font(BOLD, 23), fill=RED, anchor="ma")
    rule(d, 90, 3)
    return 100


def lead(canvas, d, y):
    """Kyiv: photograph left, kicker/headline/deck in a right column."""
    pic_w, pic_h = 600, 260
    canvas.paste(shot("kyiv", pic_w, pic_h, 0.35), (EDGE, y))
    d.rectangle([EDGE, y, EDGE + pic_w, y + pic_h], outline=INK, width=2)
    d.text((EDGE, y + pic_h + 6), LEAD_NOTE, font=font(PLAIN, 14),
           fill=GREY)
    tx = EDGE + pic_w + 16
    tw = W - EDGE - tx
    d.text((tx, y + 2), LEAD_TAG, font=font(BOLD, 20), fill=RED)
    y2 = para(d, tx, y + 32, LEAD_HEAD, font(BOLD, 31), INK, tw, 37)
    para(d, tx, y2 + 10, LEAD_DECK, font(PLAIN, 17), GREY, tw, 22)
    return y + pic_h + 30


def card(canvas, d, x, y, w, tag, name, head, deck):
    """One upright card: photograph on top, kicker/headline/deck below."""
    pic_h = 120
    canvas.paste(shot(name, w, pic_h, 0.45), (x, y))
    d.rectangle([x, y, x + w, y + pic_h], outline=INK, width=2)
    ty = y + pic_h + 8
    d.text((x, ty), tag, font=font(BOLD, 15), fill=RED)
    ty = para(d, x, ty + 20, head, font(BOLD, 18), INK, w, 22)
    return para(d, x, ty + 4, deck, font(PLAIN, 14), GREY, w, 18)


def grid(canvas, d, y):
    """Two rows of three upright cards, each row sized to its text."""
    gap = 12
    cw = (W - 2 * EDGE - 2 * gap) // 3
    for row in range(2):
        row_y = y
        bottom = row_y
        for col in range(3):
            tag, name, head, deck = GRID[row * 3 + col]
            x = EDGE + col * (cw + gap)
            bottom = max(bottom, card(canvas, d, x, row_y, cw, tag,
                                      name, head, deck))
        y = bottom + 10
        if row == 0:
            rule(d, y, 1)
            y += 12
    return y


def numbers_strip(d, y):
    d.text((W // 2, y), NUMBERS, font=font(BOLD, 16), fill=RED,
           anchor="ma")
    return y + 26


def roundup(d, y):
    rule(d, y, 2)
    y += 8
    d.text((EDGE, y), "ALSO TODAY", font=font(BOLD, 16), fill=RED)
    return para(d, EDGE, y + 22, ROUNDUP, font(PLAIN, 15), INK,
                W - 2 * EDGE, 19)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    y = masthead(d)
    y = lead(page, d, y)
    rule(d, y, 2)
    y += 12
    y = grid(page, d, y)
    y = numbers_strip(d, y + 4)
    end = roundup(d, y)
    print("layout ends near y =", end, "of", H)
    out = os.path.join(HERE, "entry.png")
    page.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
