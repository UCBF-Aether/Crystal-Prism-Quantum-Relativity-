#!/usr/bin/env python3
"""Mission 029 poster: fresh black four-ledger design. Gold/cyan/hot-pink."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
W, H = 1080, 1350
img = Image.new('RGB', (W, H), (18, 18, 20)); d = ImageDraw.Draw(img)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
GOLD = (232, 184, 75); CYAN = (64, 200, 210); PINK = (235, 90, 150)
WHITE = (240, 238, 232); GREY = (165, 160, 150)
def center(t, y, f, fill=WHITE): d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)
center('MISSION 029', 40, ImageFont.truetype(FB, 70), GOLD)
center('Final Consolidation', 124, ImageFont.truetype(FB, 54), WHITE)
center('one theorem - two corrections - four ledgers', 192, ImageFont.truetype(FB, 30), CYAN)
rows = [
    ('PROVED', 'k=1 poly - k=2 GI-complete - blocks mechanism', GOLD),
    ('CONDITIONAL', 'cited canonization - hardness => GI bounds', CYAN),
    ('COMPUTED', 'finite corroboration - L5 falsified in general', PINK),
    ('OPEN', 'polylog hardness - split k=2 - detector', WHITE),
]
y = 262
for tag, txt, col in rows:
    d.rounded_rectangle([60, y, 1020, y + 118], 16, outline=col, width=4)
    center(tag, y + 14, ImageFont.truetype(FB, 34), col)
    center(txt, y + 62, ImageFont.truetype(FB, 27), WHITE)
    y += 140
lines = [
    ('correction 1: subexponential-size reductions', 842, PINK),
    ('not quasipolynomial-output', 890, PINK),
    ('correction 2: hardness => algorithm bound', 952, CYAN),
    ('obstruction alone implies neither direction', 1000, CYAN),
    ('no new taxonomy - every hypothesis stated', 1062, GOLD),
]
for t, yy, col in lines: center(t, yy, ImageFont.truetype(FB, 31), col)
center('Crew 6099 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183', 1140, ImageFont.truetype(FR, 24), GREY)
center('exact checks: verifier 38/38 - adversarial 32/32 - theory 32/32', 1184, ImageFont.truetype(FR, 24), GREY)
out = pathlib.Path(__file__).parent / 'poster.png'; img.save(out); print('poster.png', img.size)
