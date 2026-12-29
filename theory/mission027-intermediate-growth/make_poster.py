#!/usr/bin/env python3
"""Mission 027 poster: growth-regime map (fresh: dark teal, curve bands).
Exact regime boundaries as proved; text by code. Gold/cyan/hot-pink."""
from PIL import Image, ImageDraw, ImageFont
import pathlib, math
W,H=1080,1350
img=Image.new('RGB',(W,H),(8,42,48)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK=(245,240,225); GOLD=(240,190,60); CYAN=(60,220,235); PINK=(255,80,150); GREY=(170,190,195)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 027',34,ImageFont.truetype(FB,64),GOLD)
center('Beyond the Dichotomy',110,ImageFont.truetype(FB,50),INK)
center('growth label alone decides nothing - quantifiers decide',168,ImageFont.truetype(FB,28),CYAN)
# map panel: x = log N, y = log parameter; bands
x0,y0,x1,y1=90,240,990,820
d.rounded_rectangle([x0,y0,x1,y1],18,outline=CYAN,width=4)
# regions: poly (bottom), quasipoly, open, GI-hard (top, param>=N^alpha diagonal)
# diagonal alpha=1/4 line from (x0,y1-40) to (x1,y0+180)
d.polygon([(x0,y0+10),(x1,y0+10),(x1,y0+180),(x0,y1-40)],fill=(90,20,50))
d.polygon([(x0,y1-40),(x1,y0+180),(x1,y0+330),(x0,y1-190)],fill=(70,60,20))
d.polygon([(x0,y1-190),(x1,y0+330),(x1,y1-90),(x0,y1-90)],fill=(15,70,80))
d.rectangle([x0,y1-90,x1,y1-10],fill=(20,90,60))
d.line([(x0,y1-40),(x1,y0+180)],fill=PINK,width=5)
f=ImageFont.truetype(FB,34)
d.text((x0+30,y0+40),'GI-COMPLETE  cap >= N^alpha  (padding)',font=f,fill=PINK)
d.text((x0+30,y0+250),'OPEN  superpolylog, subpolynomial',font=f,fill=GOLD)
d.text((x0+30,y1-200),'QUASIPOLYNOMIAL  polylog parameter',font=f,fill=CYAN)
d.text((x0+30,y1-70),'POLYNOMIAL  bounded / log-scale',font=f,fill=(140,255,180))
d.text((x1-300,y1+14),'log N  ->',font=ImageFont.truetype(FB,26),fill=GREY)
lines=[
 ('FPT in block count and large-block multiplicity',880,INK,30),
 ('XP in block size (classical cited bounds)',932,INK,30),
 ('hardness needs constructible sizes N = poly(v)',984,PINK,30),
 ('sparse subsequence = infinitely-often, not GI-complete',1036,GOLD,29),
 ('alternating profiles: limsup governs, not liminf',1088,CYAN,29),
 ('E6/E7/E8 fixed rank: polynomial in k, no growth regime',1140,INK,28),
]
for t,y,col,sz in lines: center(t,y,ImageFont.truetype(FB,sz),col)
center('Crew 6097 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1210,ImageFont.truetype(FR,24),GREY)
center('exact checks: verifier 14/14 - adversarial 26/26 - theory 20/20',1254,ImageFont.truetype(FR,24),GREY)
out=pathlib.Path(__file__).parent/'poster.png'; img.save(out); print('poster.png',img.size)
