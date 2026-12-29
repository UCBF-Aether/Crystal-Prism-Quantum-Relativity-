#!/usr/bin/env python3
"""Mission 025 poster: exact bipartite incidence geometry.
Left/top: k=1 partition blocks (polynomial). Centre: pair of partitions =
incidence bipartite graph of a concrete graph (vertices gold, edge-blocks
cyan, incidence elements pink) - the k=2 GI encoding. Bottom: cycle pair
C6+C6 vs C12 (degree Omega(r) / L5 counterexample). Colorblind-safe
gold/cyan/pink on dark, text overlaid by code, geometry exact."""
from PIL import Image, ImageDraw, ImageFont
import math, pathlib
W, H = 1080, 1350
img = Image.new('RGB', (W, H), (12, 14, 20)); d = ImageDraw.Draw(img)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK, GOLD, CYAN, PINK, GREY = (245, 240, 225), (230, 180, 60), (60, 200, 220), (240, 90, 140), (130, 135, 150)
def center(t, y, f, fill=INK): d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)
center('MISSION 025', 32, ImageFont.truetype(FB, 62), GOLD)
center('Polynomial-Time Reconstruction', 104, ImageFont.truetype(FB, 43), INK)
center('k=1 polynomial  |  k=2 GI-complete  |  threshold sharp', 158, ImageFont.truetype(FB, 30), CYAN)
# --- k=1 partition blocks bar: block sizes 4,3,2,1 (sorted invariant)
center('k=1: sorted block sizes = complete invariant', 212, ImageFont.truetype(FB, 29), INK)
x = 190
for s, col in [(4, GOLD), (3, CYAN), (2, PINK), (1, GREY)]:
    d.rounded_rectangle([x, 252, x + s * 68 - 10, 292], 9, fill=col)
    lab = str(s); f = ImageFont.truetype(FB, 28)
    d.text((x + (s * 68 - 10 - d.textlength(lab, font=f)) / 2, 256), lab, font=f, fill=(12, 14, 20))
    x += s * 68
# --- incidence bipartite graph of graph G: vertices 0..4, edges list
edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]
vx = [180, 360, 540, 720, 900]; vy = 430
ex = [180 + i * 144 for i in range(len(edges))]; ey = 640
# incidence elements: pink dots at exact midpoints vertex->edge-block
for ei, (u, v) in enumerate(edges):
    for w in (u, v):
        mx, my = (vx[w] + ex[ei]) / 2, (vy + ey) / 2
        d.line([vx[w], vy, ex[ei], ey], fill=(90, 95, 110), width=3)
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=PINK)
for i, x0 in enumerate(vx):
    d.ellipse([x0 - 30, vy - 30, x0 + 30, vy + 30], fill=(12, 14, 20), outline=GOLD, width=5)
    lab = f'v{i}'; f = ImageFont.truetype(FB, 26)
    d.text((x0 - d.textlength(lab, font=f) / 2, vy - 16), lab, font=f, fill=GOLD)
for ei, x0 in enumerate(ex):
    d.rounded_rectangle([x0 - 34, ey - 26, x0 + 34, ey + 26], 8, outline=CYAN, width=5)
    lab = f'e{ei}'; f = ImageFont.truetype(FB, 24)
    d.text((x0 - d.textlength(lab, font=f) / 2, ey - 15), lab, font=f, fill=CYAN)
center('k=2: pair of partitions = incidence bipartite graph', 700, ImageFont.truetype(FB, 30), INK)
center('vertex blocks (gold) + edge blocks (cyan), incidences pink', 740, ImageFont.truetype(FR, 26), GREY)
center('poly-time complete invariant at k=2  =>  GI in P', 782, ImageFont.truetype(FB, 30), PINK)
# --- cycle pair C6+C6 vs C12 exact regular polygons
def cycle(cx, cy, R, n, col):
    pts = [(cx + R * math.cos(math.radians(-90 + 360 * i / n)),
            cy + R * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]
    for i in range(n):
        d.line([pts[i], pts[(i + 1) % n]], fill=col, width=5)
    for px, py in pts:
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=col)
cycle(215, 965, 78, 6, GOLD); cycle(430, 965, 78, 6, GOLD)
center('vs', 945, ImageFont.truetype(FB, 34), INK)
cycle(760, 950, 92, 12, CYAN)
center('C6 + C6', 1062, ImageFont.truetype(FB, 27), GOLD)
# shift label under left pair properly
d.rectangle([430, 1055, 650, 1100], fill=(12, 14, 20))
lab = 'C6 + C6'; f = ImageFont.truetype(FB, 27)
d.text((322 - d.textlength(lab, font=f) / 2, 1062), lab, font=f, fill=GOLD)
lab = 'C12'; d.text((760 - d.textlength(lab, font=f) / 2, 1062), lab, font=f, fill=CYAN)
center('algebraic signatures need degree Omega(r); L5 collides here', 1112, ImageFont.truetype(FB, 28), INK)
center('fixed rank: linear in k  |  split decision k=2: OPEN', 1156, ImageFont.truetype(FB, 29), GOLD)
center('L5 checked: 32,811,834 states, 0 unexplained (scoped)', 1200, ImageFont.truetype(FB, 27), CYAN)
center('Crew 6095 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183', 1256, ImageFont.truetype(FR, 23), GREY)
out = pathlib.Path(__file__).parent / 'poster.png'
img.save(out); print('poster.png', img.size)
