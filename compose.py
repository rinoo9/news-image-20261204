#!/usr/bin/env python3
"""Compose the front page for news-image-20261204, v2 (1024x1024 PNG).

Newspaper form "THE WORLD IN ONE DAY" for Friday 4 December 2026,
built from verified stories reported on that day:

  * HERO (KYIV): Kyiv holds a day of mourning after three days of
    Russian strikes killed 13+ in the capital, four of them in an
    Obolon shopping mall. Wide press photograph: the burnt-out mall,
    smoke column, fire crews, TV tower and golden domes behind.
  * CARACAS: exiled opposition leader Edmundo Gonzalez returns to
    Caracas after two years in Spanish exile, greeted by crowds
    chanting "elections now" and by Nobel laureate Maria Corina
    Machado, after Maduro's removal from power.
  * INDIA: the Reserve Bank of India surprises with a half-point
    rate hike; the rupee firms near 92.7 to the dollar.
  * GAZA: about 500 international troops are to deploy to Gaza
    within two months as an International Stabilization Force,
    outlined by a US general.
  * KOREA: Kim Jong Un rides home by armoured train at dawn after
    his state visit to China — Xi talks in Beijing, Tianjin port tour.
  * SERBIA: Vucic's ruling party boycotts the 27 December
    presidential election, leaving Student List nominee Radomir
    Saicic the clear favourite.

Ticker: Trump signs the permitting overhaul and touts Keystone XL;
Italy general strike halts trains and schools; John Bolton faces
sentencing in Maryland; Abby Choi murder verdict in Hong Kong;
Bitcoin steadies near $85,000.

v2 changes vs v1: the hero photo now spans the full page width
(984 px, was 640 px beside a text column) under a single-line
headline, so the day's lead story reads at a glance; the Caracas
photo is twice as wide (400 px, was 190 px); the four smaller
stories are horizontal cards — photo left, text right — instead of
thin photo strips with text crammed underneath, so each picture is
tall enough to see and each headline has room to breathe.

Deterministic: fixed layout, fixed fonts, fixed photo files, no
randomness, no network, no timestamps in the image. Run:
python3 compose.py — writes entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 243, 233)
INK = (18, 24, 38)
RED = (178, 34, 34)
NAVY = (28, 52, 92)
GREY = (88, 90, 94)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

HERO = ("media-generation-hero-kyiv-0-44031e5b-bfe9-4f3a-b831-"
        "c2b240945b63.png")
CARACAS = ("media-generation-venezuela-arrival-0-2f09a6f9-6dfd-4d09-"
           "9e0e-0e980bd168e1.png")
PANEL_IMGS = {
    "INDIA": ("media-generation-india-rbi-0-ee93459b-b917-4c69-a2ef-"
              "2a4b8c438f59.png"),
    "GAZA": ("media-generation-gaza-force-0-86c12d2e-911d-4563-b04c-"
             "25c9c73c316d.png"),
    "KOREA": ("media-generation-kim-train-0-1078e667-0002-4289-98b9-"
              "3fe1fc5ab988.png"),
    "SERBIA": ("media-generation-serbia-parliament-0-d6b5efec-a400-"
               "4925-a5f9-775cd5d904db.png"),
}


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, font, color, max_w, leading):
    for line in wrap_lines(draw, text, font, max_w):
        draw.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def hrule(draw, y, width=2):
    draw.line([(20, y), (W - 20, y)], fill=INK, width=width)


def cover(im, w, h, fy=0.5):
    """Scale to fill (w, h) and crop; fy (0..1) sets the vertical
    focus of the crop band — 0.5 is the centre, lower keeps the top."""
    sw, sh = im.size
    s = max(w / sw, h / sh)
    nw, nh = int(sw * s + 0.5), int(sh * s + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    cx0 = (nw - w) // 2
    cy0 = int((nh - h) * fy)
    cy0 = max(0, min(nh - h, cy0))
    return im.crop((cx0, cy0, cx0 + w, cy0 + h))


PANELS = [
    ("INDIA", "India surprises with a half-point rate hike",
     "Rupee firms near 92.7 to the dollar as the central bank moves."),
    ("GAZA", "500-strong force to deploy to Gaza in two months",
     "International Stabilization Force outlined by a US general."),
    ("KOREA", "Kim rides home by armoured train at dawn",
     "State visit to China ends after Xi talks and a Tianjin port tour."),
    ("SERBIA", "Vucic's party boycotts the presidential vote",
     "Student List nominee Saicic now clear favourite for 27 December."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.text((W // 2, 6), "THE WORLD IN ONE DAY", font=fnt(SERIF_B, 46),
           fill=INK, anchor="ma")
    d.text((W // 2, 58), "FRIDAY, 4 DECEMBER 2026",
           font=fnt(SANS_B, 23), fill=RED, anchor="ma")
    hrule(d, 90, 3)

    # Lead story: single-line headline, then the hero photo full width
    y = 98
    d.text((20, y), "KYIV", font=fnt(SANS_B, 20), fill=RED)
    y += 28
    d.text((20, y), "Kyiv mourns 13 killed in three days of strikes",
           font=fnt(SANS_B, 30), fill=INK)
    y += 42
    hero = Image.open(os.path.join(HERE, HERO))
    hero = cover(hero.convert("RGB"), 984, 252, fy=0.35)
    img.paste(hero, (20, y))
    d.rectangle([20, y, 1004, y + 252], outline=INK, width=2)
    y += 252 + 8
    d.text((20, y), "Day of mourning in the capital; four died in an "
           "Obolon mall. Zelenskyy seeks more interceptors.",
           font=fnt(SANS, 17), fill=INK)
    y += 24
    hrule(d, y, 2)
    y += 10

    # Second story: Caracas, big photo left, text right
    d.text((440, y), "CARACAS", font=fnt(SANS_B, 20), fill=RED)
    photo = Image.open(os.path.join(HERE, CARACAS))
    photo = cover(photo.convert("RGB"), 400, 168, fy=0.30)
    img.paste(photo, (20, y))
    d.rectangle([20, y, 420, y + 168], outline=INK, width=2)
    ty = y + 28
    ty = block(d, 440, ty, "Gonzalez comes home after two years in exile",
               fnt(SANS_B, 26), INK, 564, 32)
    ty = block(d, 440, ty + 6,
               "Edmundo Gonzalez lands in Caracas to crowds chanting "
               "\u201celections now\u201d, greeted by Nobel laureate Maria "
               "Corina Machado after Maduro's removal.",
               fnt(SANS, 17), GREY, 564, 22)
    y = y + 168 + 8
    hrule(d, y, 2)
    y += 10

    # Four stories as horizontal cards: photo left, text right
    card_w, card_h, gap = 486, 140, 12
    photo_w = 190
    for row in range(2):
        row_y = y
        for col in range(2):
            p = PANELS[row * 2 + col]
            px = 20 + col * (card_w + gap)
            photo = Image.open(os.path.join(HERE, PANEL_IMGS[p[0]]))
            photo = cover(photo.convert("RGB"), photo_w, card_h, fy=0.45)
            img.paste(photo, (px, row_y))
            d.rectangle([px, row_y, px + photo_w, row_y + card_h],
                        outline=INK, width=2)
            tx = px + photo_w + 12
            tw = card_w - photo_w - 12
            ty = row_y + 4
            d.text((tx, ty), p[0], font=fnt(SANS_B, 15), fill=RED)
            ty += 20
            ty = block(d, tx, ty, p[1], fnt(SANS_B, 18), INK, tw, 22)
            ty = block(d, tx, ty + 4, p[2], fnt(SANS, 14), GREY, tw, 18)
        y = row_y + card_h + 10
        if row == 0:
            hrule(d, y, 1)
            y += 10

    # Ticker footer
    hrule(d, y, 2)
    y += 6
    d.text((20, y), "ALSO TODAY", font=fnt(SANS_B, 16), fill=RED)
    end = block(d, 20, y + 20,
                "Trump signs permitting overhaul, touts Keystone XL "
                "\u00b7 Italy general strike halts trains and schools "
                "\u00b7 Bolton faces sentencing in Maryland \u00b7 Abby "
                "Choi murder verdict in Hong Kong \u00b7 Bitcoin steadies "
                "near $85,000",
                fnt(SANS, 15), INK, W - 40, 18)
    print("layout ends near y =", end, "of", H)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
