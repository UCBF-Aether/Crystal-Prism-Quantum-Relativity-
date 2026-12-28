#!/usr/bin/env python3
"""Poster: colorblind-safe gold/cyan/red-pink on dark navy. PIL only."""
from PIL import Image, ImageDraw, ImageFont
import math, random

W, H = 1080, 1350
img = Image.new("RGB", (W, H), (8, 14, 34))
d = ImageDraw.Draw(img)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
GOLD, CYAN, PINK, WHITE = (245, 197, 66), (0, 220, 220), (255, 64, 129), (240, 244, 255)

random.seed(6085)
# lattice of points + connecting lines (Atlas motif)
pts = []
for i in range(9):
    for j in range(9):
        x = 90 + i * 112 + random.randint(-14, 14)
        y = 300 + j * 78 + random.randint(-10, 10)
        pts.append((x, y))
for a in pts:
    for b in pts:
        if a < b and math.dist(a, b) < 150 and random.random() < 0.35:
            d.line([a, b], fill=(30, 60, 110), width=2)
for k, (x, y) in enumerate(pts):
    c = [GOLD, CYAN, PINK][k % 3]
    r = 7 if k % 7 else 12
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def center(text, y, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)

center("THE ATLAS NUMBERS HUNT", 60, ImageFont.truetype(FB, 58), GOLD)
center("Do E8 invariants encode the settings?", 140,
       ImageFont.truetype(FR, 34), WHITE)
center("96 atoms  ·  256M combinations  ·  null controls", 195,
       ImageFont.truetype(FR, 30), CYAN)
center("137 vs alpha-inverse: 0.0263% — rhyme", 1010,
       ImageFont.truetype(FB, 36), WHITE)
center("Random targets hit just as close.", 1070,
       ImageFont.truetype(FR, 34), PINK)
center("RHYME AND FIT. NO DERIVATION.", 1140,
       ImageFont.truetype(FB, 44), GOLD)
center("Crew 6085 · Atlas 1.0 frozen · DOI 10.5281/zenodo.25718183",
       1230, ImageFont.truetype(FR, 26), WHITE)
img.save("poster.png")
print("poster.png", img.size)
