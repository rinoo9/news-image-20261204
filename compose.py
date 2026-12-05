#!/usr/bin/env python3
"""Draw the 4 December 2026 front page, revision 2 (1024x1024 PNG).

One newspaper page, "THE WORLD IN ONE DAY", for Friday 4 December
2026. Six stories from that day's reporting, each with a picture:

- Kyiv: a day of mourning after three days of Russian strikes
  killed 13+ in the capital, four of them in an Obolon mall.
- Caracas: exiled opposition leader Edmundo Gonzalez flies home
  after two years in Spain, met by crowds and by Nobel laureate
  Maria Corina Machado, after Maduro's removal.
- India: the Reserve Bank surprises with a half-point rate hike;
  the rupee firms near 92.7 to the dollar.
- Gaza: about 500 international troops are due to deploy within
  two months as a stabilisation force, outlined by a US general.
- Korea: Kim Jong Un rides home by armoured train at dawn after
  his state visit to China.
- Serbia: the ruling party boycotts the 27 December presidential
  vote, leaving the Student List nominee the clear favourite.

The foot of the page carries the rest of the day in one line:
Trump's permitting overhaul and Keystone XL talk, the Italian
general strike, Bolton's sentencing, the Abby Choi verdict, and
Bitcoin near $85,000.

Layout, top to bottom: masthead; the Kyiv lead with a headline
and a photograph spanning the whole width; Caracas as a wide
photograph with its story beside it; the remaining four stories
as sideways cards, picture on the left and words on the right;
then the one-line round-up. The build is fully fixed — same
typefaces, same positions, same photographs, no randomness, no
network, no clock — so running it twice writes identical bytes.

Run: python3 compose.py — writes entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 1024, 1024
MARGIN = 20
BG = (247, 243, 233)
FG = (18, 24, 38)
ACCENT = (178, 34, 34)
MUTED = (88, 90, 94)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PHOTOS = {
    "kyiv": "media-generation-hero-kyiv-0-44031e5b-bfe9-4f3a-b831-c2b240945b63.png",
    "caracas": "media-generation-venezuela-arrival-0-2f09a6f9-6dfd-4d09-9e0e-0e980bd168e1.png",
    "india": "media-generation-india-rbi-0-ee93459b-b917-4c69-a2ef-2a4b8c438f59.png",
    "gaza": "media-generation-gaza-force-0-86c12d2e-911d-4563-b04c-25c9c73c316d.png",
    "korea": "media-generation-kim-train-0-1078e667-0002-4289-98b9-3fe1fc5ab988.png",
    "serbia": "media-generation-serbia-parliament-0-d6b5efec-a400-4925-a5f9-775cd5d904db.png",
}

MASTHEAD = "THE WORLD IN ONE DAY"
DATELINE = "FRIDAY, 4 DECEMBER 2026"

LEAD_KICKER = "KYIV"
LEAD_HEAD = "Kyiv mourns 13 killed in three days of strikes"
LEAD_CAP = ("Day of mourning in the capital; four died in an Obolon "
            "mall. Zelenskyy seeks more interceptors.")

SECOND_KICKER = "CARACAS"
SECOND_HEAD = "Gonzalez comes home after two years in exile"
SECOND_DECK = ("Edmundo Gonzalez lands in Caracas to crowds chanting "
               "\u201celections now\u201d, greeted by Nobel laureate "
               "Maria Corina Machado after Maduro's removal.")

CARDS = [
    ("INDIA", "India surprises with a half-point rate hike",
     "Rupee firms near 92.7 to the dollar as the central bank moves."),
    ("GAZA", "500-strong force to deploy to Gaza in two months",
     "International Stabilization Force outlined by a US general."),
    ("KOREA", "Kim rides home by armoured train at dawn",
     "State visit to China ends after Xi talks and a Tianjin port tour."),
    ("SERBIA", "Vucic's party boycotts the presidential vote",
     "Student List nominee Saicic now clear favourite for 27 December."),
]

ROUNDUP = ("Trump signs permitting overhaul, touts Keystone XL "
           "\u00b7 Italy general strike halts trains and schools "
           "\u00b7 Bolton faces sentencing in Maryland \u00b7 Abby "
           "Choi murder verdict in Hong Kong \u00b7 Bitcoin steadies "
           "near $85,000")


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_w):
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


def draw_para(draw, x, y, text, font, color, max_w, leading):
    for line in wrap_text(draw, text, font, max_w):
        draw.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def draw_rule(draw, y, width=2):
    draw.line([(MARGIN, y), (PAGE_W - MARGIN, y)], fill=FG, width=width)


def fill_crop(im, w, h, focus=0.5):
    """Scale the picture to fill (w, h) and crop the band around
    focus (0 keeps the top, 1 the bottom, 0.5 the middle)."""
    sw, sh = im.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = int((nh - h) * focus)
    top = max(0, min(nh - h, top))
    return im.crop((left, top, left + w, top + h))


def photo(name, w, h, focus):
    path = os.path.join(HERE, PHOTOS[name])
    return fill_crop(Image.open(path).convert("RGB"), w, h, focus)


def draw_masthead(draw):
    mid = PAGE_W // 2
    draw.text((mid, 6), MASTHEAD, font=load_font(SERIF_BOLD, 46),
              fill=FG, anchor="ma")
    draw.text((mid, 58), DATELINE, font=load_font(SANS_BOLD, 23),
              fill=ACCENT, anchor="ma")
    draw_rule(draw, 90, 3)
    return 98


def draw_lead(canvas, draw, y):
    """Kyiv: kicker, one-line headline, full-width photograph."""
    draw.text((MARGIN, y), LEAD_KICKER, font=load_font(SANS_BOLD, 20),
              fill=ACCENT)
    y += 28
    draw.text((MARGIN, y), LEAD_HEAD, font=load_font(SANS_BOLD, 30),
              fill=FG)
    y += 42
    full_w = PAGE_W - 2 * MARGIN
    canvas.paste(photo("kyiv", full_w, 252, 0.35), (MARGIN, y))
    draw.rectangle([MARGIN, y, MARGIN + full_w, y + 252],
                   outline=FG, width=2)
    y += 252 + 8
    draw.text((MARGIN, y), LEAD_CAP, font=load_font(SANS_REG, 17),
              fill=FG)
    y += 24
    draw_rule(draw, y, 2)
    return y + 10


def draw_second(canvas, draw, y):
    """Caracas: wide photograph left, kicker/headline/deck right."""
    text_x = 440
    canvas.paste(photo("caracas", 400, 168, 0.30), (MARGIN, y))
    draw.rectangle([MARGIN, y, 420, y + 168], outline=FG, width=2)
    draw.text((text_x, y), SECOND_KICKER,
              font=load_font(SANS_BOLD, 20), fill=ACCENT)
    ty = draw_para(draw, text_x, y + 28, SECOND_HEAD,
                   load_font(SANS_BOLD, 26), FG, 564, 32)
    draw_para(draw, text_x, ty + 6, SECOND_DECK,
              load_font(SANS_REG, 17), MUTED, 564, 22)
    y = y + 168 + 8
    draw_rule(draw, y, 2)
    return y + 10


def draw_cards(canvas, draw, y):
    """Four sideways cards in two rows: picture left, words right."""
    card_w, card_h, gap = 486, 140, 12
    pic_w = 190
    for row in range(2):
        row_y = y
        for col in range(2):
            tag, head, deck = CARDS[row * 2 + col]
            px = MARGIN + col * (card_w + gap)
            canvas.paste(photo(tag.lower(), pic_w, card_h, 0.45),
                         (px, row_y))
            draw.rectangle([px, row_y, px + pic_w, row_y + card_h],
                           outline=FG, width=2)
            tx = px + pic_w + 12
            tw = card_w - pic_w - 12
            draw.text((tx, row_y + 4), tag,
                      font=load_font(SANS_BOLD, 15), fill=ACCENT)
            ty = draw_para(draw, tx, row_y + 24, head,
                           load_font(SANS_BOLD, 18), FG, tw, 22)
            draw_para(draw, tx, ty + 4, deck,
                      load_font(SANS_REG, 14), MUTED, tw, 18)
        y = row_y + card_h + 10
        if row == 0:
            draw_rule(draw, y, 1)
            y += 10
    return y


def draw_roundup(draw, y):
    draw_rule(draw, y, 2)
    y += 6
    draw.text((MARGIN, y), "ALSO TODAY", font=load_font(SANS_BOLD, 16),
              fill=ACCENT)
    return draw_para(draw, MARGIN, y + 20, ROUNDUP,
                     load_font(SANS_REG, 15), FG, PAGE_W - 2 * MARGIN, 18)


def main():
    canvas = Image.new("RGB", (PAGE_W, PAGE_H), BG)
    draw = ImageDraw.Draw(canvas)
    y = draw_masthead(draw)
    y = draw_lead(canvas, draw, y)
    y = draw_second(canvas, draw, y)
    y = draw_cards(canvas, draw, y)
    end = draw_roundup(draw, y)
    print("layout ends near y =", end, "of", PAGE_H)
    out = os.path.join(HERE, "entry.png")
    canvas.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
