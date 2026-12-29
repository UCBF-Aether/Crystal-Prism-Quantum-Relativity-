from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1350
img=Image.new('RGB',(W,H),(16,18,24)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK,GOLD,CYAN,PINK=(245,240,225),(230,180,60),(60,200,220),(240,90,140)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 023',40,ImageFont.truetype(FB,62),GOLD)
center('Chirality and Outer Automorphisms',112,ImageFont.truetype(FB,40),INK)
center('Exact loss. Minimal restoration. Detector falsified.',164,ImageFont.truetype(FR,29),CYAN)
# Mirrored D4 Dynkin diagrams: central node + 3 outer, left gold right pink, mirror line
def dynkin(cx,cy,col,labels):
    pts=[(cx,cy-110),(cx-120,cy+80),(cx+120,cy+80)]  # outer
    for p in pts: d.line([cx,cy,p[0],p[1]],fill=col,width=6)
    d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=INK)
    for p,lab in zip(pts,labels):
        d.ellipse([p[0]-30,p[1]-30,p[0]+30,p[1]+30],outline=col,width=6)
        f=ImageFont.truetype(FB,30)
        d.text((p[0]-d.textlength(lab,font=f)/2,p[1]-18),lab,font=f,fill=col)
dynkin(270,420,GOLD,['a','b','c'])
dynkin(810,420,PINK,['a','c','b'])
for y in range(260,600,28): d.line([540,y,540,y+14],fill=(120,125,140),width=4)
center('triality mirror: same Aut-orbit, different W-orbit',590,ImageFont.truetype(FB,29),INK)
# Fiber size bars f = 1,2,3,6
center('fiber f_X = [Out : P_X]  W-orbits per Aut-orbit',660,ImageFont.truetype(FB,31),GOLD)
for i,(lab,fv,col) in enumerate([('E7,E8: 1',1,CYAN),('split Z/2: 2',2,GOLD),('D4 A3: 3',3,PINK),('D4 triple: 6',6,PINK)]):
    y=720+i*72
    d.text((90,y),lab,font=ImageFont.truetype(FB,29),fill=INK)
    d.rounded_rectangle([360,y+2,360+fv*95,y+38],10,fill=col)
center('one bit: exact in split Z/2, insufficient in D4',1030,ImageFont.truetype(FB,32),CYAN)
center('DETECTOR FALSIFIED: D6 + D8 chirality-zero, J* collides',1090,ImageFont.truetype(FB,31),PINK)
center('8,975/8,975 exhaustive pairs separated first',1142,ImageFont.truetype(FR,28),INK)
center('J_Phi frame still complete. Atlas 1.0 frozen.',1194,ImageFont.truetype(FB,29),GOLD)
center('Crew 6093 - DOI 10.5281/zenodo.25718183',1258,ImageFont.truetype(FR,23),INK)
img.save('poster.png'); print('poster.png',img.size)
