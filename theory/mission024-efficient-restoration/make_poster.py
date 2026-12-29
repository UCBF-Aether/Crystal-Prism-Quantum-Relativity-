#!/usr/bin/env python3
"""Mission 024 poster: hafnian perfect-matching diagram on 6 coordinates
(three matchings in gold/cyan/red-pink) + signed Levi even-block partition
bars. Exact geometry, colorblind-safe palette, text overlaid by code."""
from PIL import Image, ImageDraw, ImageFont
import math, pathlib
W, H = 1080, 1350
img = Image.new('RGB', (W, H), (14, 16, 22)); d = ImageDraw.Draw(img)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK, GOLD, CYAN, PINK, GREY = (245, 240, 225), (230, 180, 60), (60, 200, 220), (240, 90, 140), (130, 135, 150)
def center(t, y, f, fill=INK): d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)
center('MISSION 024', 36, ImageFont.truetype(FB, 62), GOLD)
center('Efficient Chirality Restoration', 108, ImageFont.truetype(FB, 44), INK)
center('det/sign cannot. Quasipolynomial can. Polynomial: open.', 162, ImageFont.truetype(FR, 29), CYAN)
# --- hafnian matching diagram: 6 coordinate nodes on a circle, 3 perfect matchings
cx, cy, R = 540, 430, 185
pts = [(cx + R * math.cos(math.radians(-90 + 60 * i)),
        cy + R * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
matchings = [([(0, 1), (2, 3), (4, 5)], GOLD),
             ([(1, 2), (3, 4), (5, 0)], CYAN),
             ([(0, 3), (1, 4), (2, 5)], PINK)]
for pairs, col in matchings:
    for i, j in pairs:
        # arc bulging toward center: quadratic bezier sampled exactly
        mx, my = (pts[i][0] + pts[j][0]) / 2, (pts[i][1] + pts[j][1]) / 2
        qx, qy = mx + (cx - mx) * 0.45, my + (cy - my) * 0.45
        curve = []
        for t in [k / 40 for k in range(41)]:
            x = (1 - t) ** 2 * pts[i][0] + 2 * (1 - t) * t * qx + t ** 2 * pts[j][0]
            y = (1 - t) ** 2 * pts[i][1] + 2 * (1 - t) * t * qy + t ** 2 * pts[j][1]
            curve.append((x, y))
        d.line(curve, fill=col, width=7)
for i, (x, y) in enumerate(pts):
    d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=(14, 16, 22), outline=INK, width=5)
    lab = str(i + 1); f = ImageFont.truetype(FB, 32)
    d.text((x - d.textlength(lab, font=f) / 2, y - 20), lab, font=f, fill=INK)
center('hafnian: sum over perfect matchings of coordinates', 648, ImageFont.truetype(FB, 30), INK)
center('chirality-zero iff every matching coefficient vanishes', 690, ImageFont.truetype(FR, 27), GREY)
# --- signed Levi even-block partitions (D6 split families)
center('split families = even-block signed Levi partitions', 748, ImageFont.truetype(FB, 31), GOLD)
rows = [('D6  A5', [6], GOLD), ('D6  A3+A1', [4, 2], CYAN), ('D6  A1+A1+A1', [2, 2, 2], PINK),
        ('D8  A7 / A5+A1 / A3+A3 / A3+A1+A1 / A1^4', [8], GOLD)]
for r, (lab, blocks, col) in enumerate(rows):
    y = 800 + r * 58
    d.text((70, y), lab, font=ImageFont.truetype(FB, 27 if sum(blocks) == 6 else 23), fill=INK)
    x = 560 if sum(blocks) == 6 else 720
    unit = 62 if sum(blocks) == 6 else 38
    for b in blocks:
        d.rounded_rectangle([x, y + 2, x + b * unit - 8, y + 34], 8, fill=col)
        x += b * unit
center('no D_{2m-1}+A1 family exists', 1042, ImageFont.truetype(FB, 29), PINK)
center('joint detector: 12,852/12,852 pairs separated (checked)', 1090, ImageFont.truetype(FB, 30), CYAN)
center('complete invariant poly-time => GI in P (k=3, A_n)', 1138, ImageFont.truetype(FB, 29), INK)
center('joint completeness + poly-time bit: OPEN', 1186, ImageFont.truetype(FB, 30), GOLD)
center('Crew 6094 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183', 1252, ImageFont.truetype(FR, 23), GREY)
out = pathlib.Path(__file__).parent / 'poster.png'
img.save(out); print('poster.png', img.size)
