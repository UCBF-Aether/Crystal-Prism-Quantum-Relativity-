#!/usr/bin/env python3
"""Mission 026 poster: dichotomy diagram, cream background (fresh vs M025 dark).
Left: regular bipartite graph exact (3-regular 6+6) = GI-hard profile.
Right: distinct block-size bars = tractable profile. Text by code."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
W,H=1080,1350
img=Image.new('RGB',(W,H),(248,243,230)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK=(25,30,55); GOLD=(190,130,20); CYAN=(0,130,160); PINK=(215,45,105); GREY=(95,100,115)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 026',36,ImageFont.truetype(FB,64),INK)
center('The Reconstruction Dichotomy',112,ImageFont.truetype(FB,46),INK)
center('many interchangeable large blocks = graph isomorphism lives there',168,ImageFont.truetype(FB,27),PINK)
# left panel hard
d.rounded_rectangle([40,220,520,760],18,outline=PINK,width=5)
d.text((280-d.textlength('GI-COMPLETE',font=ImageFont.truetype(FB,36))/2,238),'GI-COMPLETE',font=ImageFont.truetype(FB,36),fill=PINK)
# exact 3-regular bipartite 6+6: edges i-i,i-(i+1),i-(i+3) mod6
lx=[110,190,270,350,430,490]; # not used
rows=[(110,330+i*62) for i in range(6)]; cols=[(450,330+i*62) for i in range(6)]
# shift panels: rows x=120 cols x=440 within left panel
rows=[(120,330+i*62) for i in range(6)]; cols=[(440,330+i*62) for i in range(6)]
for i in range(6):
    for j in (i,(i+1)%6,(i+3)%6):
        d.line([rows[i],cols[j]],fill=(150,150,165),width=3)
for x,y in rows: d.ellipse([x-17,y-17,x+17,y+17],fill=GOLD,outline=INK,width=3)
for x,y in cols: d.ellipse([x-17,y-17,x+17,y+17],fill=CYAN,outline=INK,width=3)
d.text((280-d.textlength('regular profile (A_{s-1})^s',font=ImageFont.truetype(FB,27))/2,712),'regular profile (A_{s-1})^s',font=ImageFont.truetype(FB,27),fill=INK)
# right panel tractable distinct sizes
d.rounded_rectangle([560,220,1040,760],18,outline=CYAN,width=5)
d.text((800-d.textlength('POLYNOMIAL',font=ImageFont.truetype(FB,36))/2,238),'POLYNOMIAL',font=ImageFont.truetype(FB,36),fill=CYAN)
sizes=[1,2,3,4,5,6,7,8]
y=320
for s in sizes:
    col=[GOLD,CYAN,PINK,GREY][s%4]
    d.rounded_rectangle([640,y,640+s*42,y+34],8,fill=col)
    lab=str(s); f=ImageFont.truetype(FB,24)
    d.text((640+s*42+12,y+3),lab,font=f,fill=INK)
    y+=52
d.text((800-d.textlength('distinct block sizes: labeled',font=ImageFont.truetype(FB,27))/2,712),
       'distinct block sizes: labeled',font=ImageFont.truetype(FB,27),fill=INK)
lines=[
 ('bounded blocks one side  |  bounded block size both sides',800,INK,29),
 ('irreducible  |  maximal proper  |  maximal rank in A_n',852,INK,29),
 ('maximal rank in D_n: STILL GI-complete (D-block partitions)',904,PINK,29),
 ('one-sided block size 2 does not tame: that is the encoding',956,INK,29),
 ('same type: size x multiplicity profile decides',1008,GOLD,31),
 ('split decision k=2: OPEN  |  GI in P: unresolved, unclaimed',1060,GREY,27),
]
for t,y,col,sz in lines: center(t,y,ImageFont.truetype(FB,sz),col)
center('Crew 6096 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1180,ImageFont.truetype(FR,24),GREY)
center('exact checks: verifier 10/10 - adversarial 18/18 - theory 13/13',1224,ImageFont.truetype(FR,24),GREY)
out=pathlib.Path(__file__).parent/'poster.png'; img.save(out); print('poster.png',img.size)
