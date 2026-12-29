#!/usr/bin/env python3
"""Mission 028 poster: fresh cream/red price-table design. Gold/cyan/hot-pink accents."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
W,H=1080,1350
img=Image.new('RGB',(W,H),(246,238,222)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK=(30,26,24); RED=(178,34,52); TEAL=(0,110,120); PINK=(200,40,110); GREY=(90,84,76)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 028',36,ImageFont.truetype(FB,66),RED)
center('Polylogarithmic Caps',114,ImageFont.truetype(FB,52),INK)
center('no local encoding fits - hardness has a price',176,ImageFont.truetype(FB,29),TEAL)
rows=[
 ('mu_B = O(log N) hard  =>  GI in P',RED),
 ('b_max <= (log N)^t hard  =>  GI in v^{O(log log v)}',PINK),
 ('c_min <= log N hard  =>  same, beats cited exponent',PINK),
 ('incidence: c_min >= v-1, output exp(v^{1/t})',INK),
 ('local type classes blind: C2L+C2L vs C4L',INK),
 ('quasipoly output: caps GI-hard, size is the whole gap',TEAL),
]
y=250
for t,col in rows:
    d.rounded_rectangle([70,y,1010,y+74],14,outline=col,width=4)
    center(t,y+18,ImageFont.truetype(FB,27),col); y+=94
lines=[
 ('audit: mu_B FPT only at fixed B; b_max XP not FPT',850,INK,30),
 ('padding can kill chirality: D-block / unused / odd Levi',904,RED,30),
 ('even Levi filler, identical signs: chirality-safe',958,TEAL,30),
 ('nonlocal reduction = GI exponent breakthrough',1012,PINK,30),
]
for t,yy,col,sz in lines: center(t,yy,ImageFont.truetype(FB,sz),col)
center('Crew 6098 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1100,ImageFont.truetype(FR,24),GREY)
center('exact checks: verifier 19/19 - adversarial 32/32 - theory 21/21',1144,ImageFont.truetype(FR,24),GREY)
out=pathlib.Path(__file__).parent/'poster.png'; img.save(out); print('poster.png',img.size)
