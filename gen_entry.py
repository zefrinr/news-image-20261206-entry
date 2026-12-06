#!/usr/bin/env python3
"""Generate the 1024x1024 front-page image for the make.fun news-image
bounty (6 Dec 2026 edition). Deterministic: same input -> same PNG bytes
(PIL writes no timestamps). Run: python3 gen_entry.py  -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


img = Image.new("RGB", (W, H), (247, 243, 232))
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 108], fill=(18, 32, 62))
d.text((512, 8), "THE WORLD", font=font(SERIF_B, 58),
       fill=(247, 243, 232), anchor="ma")
d.text((512, 72), "SUNDAY, 6 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
       font=font(SANS_B, 20), fill=(212, 175, 55), anchor="ma")
d.line([24, 108, 1000, 108], fill=(212, 175, 55), width=4)

# ---- hero panel: five tankers ablaze in the Strait of Hormuz ----
hx0, hy0, hx1, hy1 = 24, 124, 1000, 500
d.rectangle([hx0, hy0, hx1, hy1], outline=(18, 32, 62), width=3)
# dusk sky gradient
for i in range(166):
    y = hy0 + i
    r = int(150 + (245 - 150) * i / 166)
    g = int(140 + (200 - 140) * i / 166)
    b = int(120 + (160 - 120) * i / 166)
    d.line([hx0 + 3, y, hx1 - 3, y], fill=(r, g, b))
# smoke columns rising inside the hero panel, above each burning tanker
for cx, top, base_r in [(230, 215, 30), (512, 208, 34), (800, 215, 30)]:
    for k, (dy, r) in enumerate([(0, base_r), (-36, base_r - 7), (-68, base_r - 14)]):
        d.ellipse([cx - r, top + dy - r // 2, cx + r, top + dy + r // 2],
                  fill=(95 + k * 8, 95 + k * 8, 100 + k * 8))
# sea
d.rectangle([hx0 + 3, 290, hx1 - 3, 357], fill=(24, 68, 110))
for wx in range(hx0 + 30, hx1 - 110, 90):
    d.arc([wx, 300, wx + 70, 326], 0, 180, fill=(140, 190, 225), width=4)
    d.arc([wx + 20, 330, wx + 90, 354], 0, 180, fill=(140, 190, 225), width=4)


def tanker(x0, x1, hull_y, deck_y, scale):
    # hull
    d.polygon([(x0, hull_y), (x1, hull_y), (x1 - 18, hull_y + 30),
               (x0 + 18, hull_y + 30)], fill=(40, 40, 46))
    d.rectangle([x0 + 30, deck_y, x0 + 90, hull_y], fill=(200, 60, 40))
    # flames above midship
    fx = (x0 + x1) // 2
    fw = int(70 * scale)
    fh = int(95 * scale)
    d.polygon([(fx - fw, hull_y), (fx - fw // 3, hull_y - fh),
               (fx + fw // 4, hull_y - fh // 2), (fx + fw, hull_y)],
              fill=(255, 110, 0))
    d.polygon([(fx - fw // 2, hull_y), (fx, hull_y - fh // 2 + 12),
               (fx + fw // 2, hull_y)], fill=(255, 214, 90))


tanker(80, 330, 318, 296, 0.85)
tanker(390, 640, 318, 296, 0.9)
tanker(700, 950, 318, 296, 0.85)
# headline block over hero (bottom band for legibility)
d.rectangle([hx0 + 3, 360, hx1 - 3, hy1 - 3], fill=(18, 32, 62))
d.text((512, 372), "FIVE TANKERS ABLAZE", font=font(SERIF_B, 46),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 420), "IN THE STRAIT OF HORMUZ", font=font(SERIF_B, 46),
       fill=(255, 214, 90), anchor="ma")
d.text((512, 468), "Iran says five hit by blasts  •  UKMTO confirms strikes",
       font=font(SANS, 20), fill=(220, 225, 235), anchor="ma")

# ---- story panels: 2 x 2 grid ----
panels = [
    ("PAKISTAN", "REKO DIQ: 8 HOSTAGES KILLED",
     "Mine attack over; all gunmen dead, 8 hostages lost.",
     (122, 28, 28)),
    ("GAZA", "HAMAS MILITARY CHIEF KILLED",
     "Israel says Nafez Sabih died in an overnight strike.",
     (176, 58, 28)),
    ("TEXAS, USA", "HASAN EXECUTED BY FIRING SQUAD",
     "First US military execution since 1961.",
     (28, 58, 96)),
    ("UKRAINE", "12 DEAD AS KANIV DAM TARGETED",
     "Russian attacks kill 12; dam comes under fire.",
     (28, 84, 48)),
]
pw, ph, gap = 478, 190, 20
px0, py0 = 24, 520
for i, (kicker, head, sub, accent) in enumerate(panels):
    x0 = px0 + (i % 2) * (pw + gap)
    y0 = py0 + (i // 2) * (ph + gap)
    x1, y1 = x0 + pw, y0 + ph
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255),
                outline=(18, 32, 62), width=2)
    d.rectangle([x0, y0, x1, y0 + 34], fill=accent)
    d.text((x0 + 14, y0 + 5), kicker, font=font(SANS_B, 20),
           fill=(255, 255, 255))
    lines = wrap(d, head, font(SERIF_B, 30), pw - 28)
    text_block(d, (x0 + 14, y0 + 46), lines, font(SERIF_B, 30),
               (18, 32, 62), leading=36)
    sub_lines = wrap(d, sub, font(SANS, 19), pw - 28)
    text_block(d, (x0 + 14, y1 - 14 - 24 * len(sub_lines)),
               sub_lines, font(SANS, 19), (70, 70, 70), leading=24)

# ---- ticker strip ----
ty0 = 928
d.rectangle([0, ty0, W, H], fill=(18, 32, 62))
tickers = ("GAMBIA RESULTS DUE  •  AUSTRALIA UNDER-16 BAN HITS 1.5M  •  "
           "US H-1B AUDIT")
d.text((512, 944), tickers, font=font(SANS_B, 17),
       fill=(247, 243, 232), anchor="ma")
d.text((512, 978), "Sources: Al Jazeera, Xinhua, Horizon — 6 December 2026",
       font=font(SANS, 16), fill=(180, 190, 205), anchor="ma")

img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
