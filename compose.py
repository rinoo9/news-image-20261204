#!/usr/bin/env python3
"""Draw the 4 December 2026 front page, revision 4 (1024x1024 PNG).

One newspaper page, "THE WORLD IN ONE DAY", for Friday 4 December
2026. Eight stories from that day's reporting. Revision 4 throws
out the old photo cards and redraws the whole page as flat editorial
illustrations, drawn here with plain shapes — no photographs, no
outside files — and rearranges the page top to bottom:

- A red masthead band with the title in white, date strip below.
- Kyiv leads as a FULL-WIDTH dawn-skyline banner, headline and deck
  underneath, instead of the old photo-left / text-right split.
- Caracas and India share one row as two wide half-cards.
- Gaza, Italy, Washington and Korea become four HORIZONTAL cards
  (picture left, words right) in a 2x2 block.
- The day's numbers become four boxed stat tiles instead of one
  red line of text.
- Serbia moves to the foot as the featured item of the round-up.

The build is fully fixed — same typefaces, same positions, same
drawings, seeded pseudo-randomness only, no network, no clock —
so running it twice writes identical bytes.

Run: python3 compose.py — writes entry.png next to this file.
"""
import os
import random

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

TITLE = "THE WORLD IN ONE DAY"
DATE = "FRIDAY, 4 DECEMBER 2026"

LEAD_TAG = "KYIV  ·  DAY OF MOURNING"
LEAD_HEAD = "Kyiv mourns after three days of strikes kill 13"
LEAD_DECK = ("A day of mourning in the capital; four died when a mall "
             "in Obolon was hit. Zelenskyy seeks more interceptors "
             "as a fresh evening attack wounds 11 more.")

HALF = [
    ("CARACAS", "caracas",
     "Gonzalez comes home after two years in exile",
     "Crowds greet him in Caracas, with Nobel laureate Machado at his side."),
    ("INDIA", "india",
     "Central bank surprises with a half-point hike",
     "Key rate rises to 6%, its biggest hike since 2022; the rupee firms."),
]

HORIZ = [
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

STATS = [
    ("13", "killed in Kyiv"),
    ("500", "troops for Gaza"),
    ("6%", "India's new rate"),
    ("6 mo", "for Bolton"),
]

ROUNDUP_LEAD = "Serbia's ruling party boycotts the 27 December presidential vote."
ROUNDUP_REST = ("Trump signs permitting overhaul, touts Keystone XL  ·  "
                "Abby Choi murder verdict in Hong Kong  ·  Nepal declares "
                "4,000 missing flood victims dead  ·  US payrolls fall "
                "6,000 in November  ·  Bitcoin tumbles 12% in a day")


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


def vgrad(w, h, top, bottom):
    """Vertical gradient image, deterministic."""
    im = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / max(1, h - 1)
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    return im


def star(d, cx, cy, r, fill):
    """Five-point star centred at (cx, cy)."""
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- scenes

def scene_kyiv(w, h):
    """Dusk skyline, smoke rising, a few lit windows."""
    im = vgrad(w, h, (22, 30, 66), (214, 110, 58))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.72, h * 0.42, w * 0.72 + 54, h * 0.42 + 54],
              fill=(244, 214, 150))
    rng = random.Random(7)
    # smoke columns: stacked soft-grey ellipses
    for cx, base in ((w * 0.30, h * 0.62), (w * 0.55, h * 0.58),
                     (w * 0.82, h * 0.66)):
        for i in range(6):
            r = 9 + i * 4
            x = cx + rng.randint(-6, 6) + i * 3 - r
            y = base - i * 22 - r
            d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=(128, 126, 120))
    # skyline silhouette
    base = h * 0.72
    x = 0
    while x < w:
        bw = rng.randint(46, 96)
        bh = rng.randint(int(h * 0.18), int(h * 0.42))
        d.rectangle([x, base - bh, x + bw, h], fill=(14, 18, 34))
        for _ in range(bw // 14):
            wx = x + rng.randint(4, max(5, bw - 10))
            wy = base - bh + rng.randint(6, max(7, bh - 12))
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(244, 196, 90))
        x += bw + rng.randint(2, 10)
    d.rectangle([0, base, w, h], fill=(10, 13, 26))
    return im


def scene_caracas(w, h):
    """Flag stripes on top, a welcoming crowd below."""
    im = vgrad(w, h, (140, 205, 235), (250, 228, 178))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.82, h * 0.06, w * 0.82 + 44, h * 0.06 + 44],
              fill=(255, 226, 130))
    band = h * 0.16
    d.rectangle([0, 0, w, band], fill=(252, 203, 0))
    d.rectangle([0, band, w, 2 * band], fill=(0, 56, 168))
    d.rectangle([0, 2 * band, w, 3 * band], fill=(206, 17, 38))
    for i in range(8):
        star(d, w * (0.08 + i * 0.11), band * 1.5, 7, (255, 255, 255))
    rng = random.Random(11)
    palette = [(178, 34, 34), (30, 90, 140), (60, 120, 60),
               (200, 140, 40), (90, 60, 110), (40, 40, 40)]
    ground = h * 0.62
    for row in range(2):
        y = ground + row * h * 0.20
        x = 6
        while x < w - 10:
            r = rng.randint(11, 15)
            col = palette[rng.randrange(len(palette))]
            d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=(232, 190, 150))
            d.pieslice([x - 4, y + r, x + 2 * r + 4, y + r + 34],
                       180, 360, fill=col)
            x += 2 * r + rng.randint(4, 12)
    return im


def scene_india(w, h):
    """Reserve Bank facade with a rising rate arrow."""
    im = Image.new("RGB", (w, h), (243, 236, 214))
    d = ImageDraw.Draw(im)
    # faint chart grid
    for gy in range(4):
        y = h * 0.18 + gy * h * 0.18
        d.line([(w * 0.52, y), (w * 0.97, y)], fill=(214, 204, 178), width=1)
    # bank building, left half
    bx, bw = w * 0.05, w * 0.42
    by = h * 0.30
    d.polygon([(bx, by), (bx + bw, by), (bx + bw / 2, by - h * 0.16)],
              fill=(178, 34, 34))
    d.rectangle([bx, by, bx + bw, h * 0.86], fill=(232, 220, 188))
    for i in range(4):
        cx = bx + bw * (0.14 + i * 0.24)
        d.rectangle([cx, by + 6, cx + bw * 0.10, h * 0.78], fill=(250, 244, 222))
    d.rectangle([bx - 6, h * 0.86, bx + bw + 6, h * 0.92], fill=(120, 100, 70))
    d.rectangle([bx + bw * 0.42, h * 0.62, bx + bw * 0.58, h * 0.86],
                fill=(90, 60, 40))
    # rising arrow, right half
    pts = [(w * 0.54, h * 0.80), (w * 0.66, h * 0.62), (w * 0.76, h * 0.68),
           (w * 0.94, h * 0.30)]
    d.line(pts, fill=(24, 120, 60), width=7, joint="curve")
    d.polygon([(w * 0.94, h * 0.30), (w * 0.86, h * 0.34), (w * 0.90, h * 0.44)],
              fill=(24, 120, 60))
    d.text((w * 0.56, h * 0.08), "6%", font=font(BOLD, 34),
           fill=(24, 120, 60))
    return im


def scene_gaza(w, h):
    """Tents, a flag pole and low sun on sand."""
    im = vgrad(w, h, (168, 208, 232), (246, 232, 200))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.78, h * 0.10, w * 0.78 + 34, h * 0.10 + 34],
              fill=(255, 220, 120))
    d.rectangle([0, h * 0.72, w, h], fill=(222, 196, 150))
    d.line([(w * 0.12, h * 0.18), (w * 0.12, h * 0.72)], fill=(60, 60, 60),
           width=3)
    d.polygon([(w * 0.12, h * 0.18), (w * 0.12, h * 0.34),
               (w * 0.42, h * 0.26)], fill=(90, 140, 200))
    for tx, tw, th in ((0.30, 0.34, 0.30), (0.58, 0.30, 0.24)):
        x0, ww, hh = w * tx, w * tw, h * th
        d.polygon([(x0, h * 0.72), (x0 + ww / 2, h * 0.72 - hh),
                   (x0 + ww, h * 0.72)], fill=(190, 160, 110))
        d.polygon([(x0 + ww / 2 - 6, h * 0.72),
                   (x0 + ww / 2, h * 0.72 - 16),
                   (x0 + ww / 2 + 6, h * 0.72)], fill=(90, 70, 50))
    return im


def scene_italy(w, h):
    """A stopped train in green-white-red, rails in front."""
    im = vgrad(w, h, (190, 214, 228), (246, 240, 222))
    d = ImageDraw.Draw(im)
    d.rectangle([w * 0.14, h * 0.16, w * 0.86, h * 0.78],
                fill=(240, 240, 236), outline=(40, 40, 40), width=2)
    d.rectangle([w * 0.14, h * 0.16, w * 0.86, h * 0.30], fill=(178, 34, 34))
    d.rectangle([w * 0.14, h * 0.66, w * 0.86, h * 0.78], fill=(24, 120, 60))
    d.rectangle([w * 0.20, h * 0.36, w * 0.44, h * 0.58], fill=(30, 44, 66))
    d.rectangle([w * 0.56, h * 0.36, w * 0.80, h * 0.58], fill=(30, 44, 66))
    d.ellipse([w * 0.20, h * 0.62, w * 0.20 + 12, h * 0.62 + 12],
              fill=(255, 220, 120))
    d.ellipse([w * 0.74, h * 0.62, w * 0.74 + 12, h * 0.62 + 12],
              fill=(255, 220, 120))
    d.line([(0, h * 0.86), (w, h * 0.86)], fill=(60, 60, 60), width=3)
    d.line([(0, h * 0.94), (w, h * 0.94)], fill=(60, 60, 60), width=3)
    for i in range(6):
        x = w * (0.06 + i * 0.16)
        d.line([(x, h * 0.86), (x, h * 0.94)], fill=(60, 60, 60), width=3)
    return im


def scene_bolton(w, h):
    """Courthouse columns with a judge's gavel."""
    im = Image.new("RGB", (w, h), (228, 230, 234))
    d = ImageDraw.Draw(im)
    # courthouse, left
    bx, bw = w * 0.06, w * 0.44
    by = h * 0.34
    d.polygon([(bx, by), (bx + bw, by), (bx + bw / 2, by - h * 0.18)],
              fill=(120, 110, 100))
    d.rectangle([bx, by, bx + bw, h * 0.82], fill=(210, 204, 188))
    for i in range(3):
        cx = bx + bw * (0.16 + i * 0.28)
        d.rectangle([cx, by + 4, cx + bw * 0.12, h * 0.74],
                    fill=(246, 242, 230))
    d.rectangle([bx - 4, h * 0.82, bx + bw + 4, h * 0.88], fill=(100, 92, 80))
    d.rectangle([bx + bw * 0.42, h * 0.58, bx + bw * 0.58, h * 0.82],
                fill=(70, 60, 50))
    # gavel, right
    d.line([(w * 0.62, h * 0.78), (w * 0.88, h * 0.34)], fill=(120, 80, 40),
           width=9)
    d.rectangle([w * 0.80, h * 0.22, w * 0.97, h * 0.44], fill=(90, 58, 28))
    d.rectangle([w * 0.58, h * 0.82, w * 0.86, h * 0.90], fill=(150, 110, 70))
    return im


def scene_korea(w, h):
    """Armoured train crossing dawn mountains."""
    im = vgrad(w, h, (255, 176, 120), (150, 80, 110))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.76, h * 0.08, w * 0.76 + 36, h * 0.08 + 36],
              fill=(255, 236, 180))
    d.polygon([(0, h * 0.72), (w * 0.24, h * 0.38), (w * 0.48, h * 0.72)],
              fill=(74, 52, 84))
    d.polygon([(w * 0.34, h * 0.72), (w * 0.62, h * 0.30), (w * 0.92, h * 0.72)],
              fill=(58, 40, 68))
    d.rectangle([w * 0.04, h * 0.52, w * 0.96, h * 0.74], fill=(24, 60, 58))
    d.rectangle([w * 0.04, h * 0.52, w * 0.96, h * 0.57], fill=(40, 90, 86))
    for i in range(5):
        x = w * (0.10 + i * 0.17)
        d.rectangle([x, h * 0.59, x + w * 0.10, h * 0.68],
                    fill=(255, 214, 130))
    for i in range(4):
        cx = w * (0.14 + i * 0.24)
        d.ellipse([cx, h * 0.74, cx + 12, h * 0.74 + 12], fill=(16, 16, 16))
    d.line([(0, h * 0.80), (w, h * 0.80)], fill=(30, 30, 30), width=3)
    return im


SCENES = {
    "kyiv": scene_kyiv,
    "caracas": scene_caracas,
    "india": scene_india,
    "gaza": scene_gaza,
    "italy": scene_italy,
    "bolton": scene_bolton,
    "korea": scene_korea,
}


def shot(name, w, h):
    return SCENES[name](w, h)


# ---------------------------------------------------------------- layout

def masthead(d):
    d.rectangle([0, 0, W, 58], fill=RED)
    d.text((W // 2, 8), TITLE, font=font(SERIF, 38), fill=(255, 255, 255),
           anchor="ma")
    d.text((W // 2, 66), DATE, font=font(BOLD, 19), fill=RED, anchor="ma")
    rule(d, 94, 3)
    return 104


def lead(canvas, d, y):
    """Kyiv: full-width banner, headline and deck underneath."""
    pic_h = 190
    canvas.paste(shot("kyiv", W - 2 * EDGE, pic_h), (EDGE, y))
    d.rectangle([EDGE, y, W - EDGE, y + pic_h], outline=INK, width=2)
    y += pic_h + 10
    d.text((EDGE, y), LEAD_TAG, font=font(BOLD, 18), fill=RED)
    y = para(d, EDGE, y + 24, LEAD_HEAD, font(BOLD, 30), INK,
             W - 2 * EDGE, 36)
    return para(d, EDGE, y + 6, LEAD_DECK, font(PLAIN, 16), GREY,
                W - 2 * EDGE, 21)


def half_card(canvas, d, x, y, w, tag, name, head, deck):
    """Wide half-card: illustration on top, words below."""
    pic_h = 120
    canvas.paste(shot(name, w, pic_h), (x, y))
    d.rectangle([x, y, x + w, y + pic_h], outline=INK, width=2)
    ty = y + pic_h + 8
    d.text((x, ty), tag, font=font(BOLD, 15), fill=RED)
    ty = para(d, x, ty + 20, head, font(BOLD, 18), INK, w, 22)
    return para(d, x, ty + 4, deck, font(PLAIN, 14), GREY, w, 18)


def half_row(canvas, d, y):
    gap = 12
    cw = (W - 2 * EDGE - gap) // 2
    bottom = y
    for i, (tag, name, head, deck) in enumerate(HALF):
        x = EDGE + i * (cw + gap)
        bottom = max(bottom, half_card(canvas, d, x, y, cw, tag, name,
                                       head, deck))
    return bottom


def horiz_card(canvas, d, x, y, w, tag, name, head, deck):
    """Horizontal card: illustration left, words right."""
    pic_w, pic_h = 200, 96
    canvas.paste(shot(name, pic_w, pic_h), (x, y))
    d.rectangle([x, y, x + pic_w, y + pic_h], outline=INK, width=2)
    tx = x + pic_w + 12
    tw = x + w - tx
    d.text((tx, y + 2), tag, font=font(BOLD, 14), fill=RED)
    ty = para(d, tx, y + 22, head, font(BOLD, 16), INK, tw, 20)
    return para(d, tx, ty + 3, deck, font(PLAIN, 13), GREY, tw, 17)


def horiz_block(canvas, d, y):
    gap = 12
    cw = (W - 2 * EDGE - gap) // 2
    for row in range(2):
        bottom = y
        for col in range(2):
            tag, name, head, deck = HORIZ[row * 2 + col]
            x = EDGE + col * (cw + gap)
            bottom = max(bottom, horiz_card(canvas, d, x, y, cw, tag,
                                            name, head, deck))
        y = bottom + 12
    return y - 12


def stats_strip(d, y):
    """Four boxed stat tiles."""
    gap = 10
    bw = (W - 2 * EDGE - 3 * gap) // 4
    bh = 56
    for i, (num, label) in enumerate(STATS):
        x = EDGE + i * (bw + gap)
        d.rectangle([x, y, x + bw, y + bh], outline=RED, width=2)
        d.text((x + bw // 2, y + 6), num, font=font(BOLD, 24), fill=RED,
               anchor="ma")
        d.text((x + bw // 2, y + 36), label, font=font(PLAIN, 13),
               fill=INK, anchor="ma")
    return y + bh


def roundup(d, y):
    rule(d, y, 2)
    y += 10
    d.text((EDGE, y), "ALSO TODAY", font=font(BOLD, 16), fill=RED)
    y = para(d, EDGE, y + 22, ROUNDUP_LEAD, font(BOLD, 15), INK,
             W - 2 * EDGE, 19)
    return para(d, EDGE, y + 2, ROUNDUP_REST, font(PLAIN, 14), GREY,
                W - 2 * EDGE, 18)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    y = masthead(d)
    y = lead(page, d, y)
    rule(d, y + 8, 2)
    y = half_row(page, d, y + 12)
    y = horiz_block(page, d, y + 10)
    y = stats_strip(d, y + 10)
    end = roundup(d, y + 10)
    print("layout ends near y =", end, "of", H)
    out = os.path.join(HERE, "entry.png")
    page.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
