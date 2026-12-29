from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1350
img=Image.new('RGB',(W,H),(250,246,232)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK,GOLD,CYAN,PINK=(28,28,40),(184,134,11),(0,140,160),(200,30,90)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 021',46,ImageFont.truetype(FB,62),INK)
center('The Half-Margin Locus Is Empty',122,ImageFont.truetype(FB,40),PINK)
center('Hist moments forbid bad relations of every length',176,ImageFont.truetype(FR,30),INK)
# Exact diagram: bad relation theta_1..theta_L ring, xor = 0, u-sum = 1 forbidden
cx,cy,R=540,560,265; L=7; pts=[]
for i in range(L):
    a=-math.pi/2+2*math.pi*i/L; pts.append((cx+R*math.cos(a),cy+R*math.sin(a)))
for i in range(L):
    x1,y1=pts[i]; x2,y2=pts[(i+1)%L]
    d.line([x1,y1,x2,y2],fill=CYAN,width=6)
# E bracket: first L-2 nodes gold, psi/theta_L pink
for i,(x,y) in enumerate(pts):
    col=GOLD if i<L-2 else PINK; r=52
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255),outline=col,width=7)
    lab=f't{i+1}' if i<L-1 else 'tL'
    f=ImageFont.truetype(FB,34); d.text((x-d.textlength(lab,font=f)/2,y-22),lab,font=f,fill=INK)
center('xor = 0',cy-58,ImageFont.truetype(FB,44),INK)
center('u-sum = 1 ?',cy-2,ImageFont.truetype(FB,40),PINK)
center('FORBIDDEN',cy+52,ImageFont.truetype(FB,44),PINK)
center('E = {t1..t(L-2)}   psi = t(L-1)   tL = psi xor E',880,ImageFont.truetype(FB,31),INK)
center('Lower relations force shifted characters out of support.',940,ImageFont.truetype(FR,30),INK)
center('Two main terms flip sign. Hist equality breaks.',990,ImageFont.truetype(FR,30),INK)
d.line([120,1060,960,1060],fill=GOLD,width=5)
center('PROVED: partition completeness, half margins included.',1095,ImageFont.truetype(FB,33),INK)
center('CHECKED: zero collisions searched. Search is not the proof.',1150,ImageFont.truetype(FB,29),CYAN)
center('OPEN: general tuples outside partition families.',1205,ImageFont.truetype(FB,29),PINK)
center('Crew 6091 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1270,ImageFont.truetype(FR,24),INK)
img.save('poster.png'); print('poster.png',img.size)
