#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import math, random
W,H=1080,1350; img=Image.new('RGB',(W,H),(8,14,34)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
GOLD,CYAN,PINK,WHITE=(245,197,66),(0,220,220),(255,64,129),(240,244,255)
random.seed(6086); pts=[]
for i in range(9):
 for j in range(9):
  pts.append((90+i*112+random.randint(-14,14),300+j*78+random.randint(-10,10)))
for a in pts:
 for b in pts:
  if a<b and math.dist(a,b)<150 and random.random()<0.35: d.line([a,b],fill=(30,60,110),width=2)
for k,(x,y) in enumerate(pts):
 c=[GOLD,CYAN,PINK][k%3]; r=7 if k%7 else 12; d.ellipse([x-r,y-r,x+r,y+r],fill=c)
def center(t,y,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 016',60,ImageFont.truetype(FB,64),GOLD)
center('The Refined Theorem Attack',140,ImageFont.truetype(FR,36),WHITE)
center('Energy falls at four. Hybrid falls at three.',195,ImageFont.truetype(FR,32),CYAN)
center('CE1: equal E, different B (A11 / D12)',1010,ImageFont.truetype(FB,36),WHITE)
center('CE2: equal B and E (A15 / D16)',1070,ImageFont.truetype(FB,36),PINK)
center('EXACT BOUNDARY. NO MIRAGE.',1140,ImageFont.truetype(FB,44),GOLD)
center('Crew 6086 · Atlas 1.0 frozen · DOI 10.5281/zenodo.25718183',1230,ImageFont.truetype(FR,26),WHITE)
img.save('poster.png'); print('poster.png',img.size)
