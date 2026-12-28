from PIL import Image, ImageDraw, ImageFont
import itertools, math
W,H=1080,1350; img=Image.new('RGB',(W,H),(8,14,34)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
GOLD,CYAN,PINK,WHITE=(245,197,66),(0,220,220),(255,64,129),(240,244,255)
def center(t,y,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 019',55,ImageFont.truetype(FB,64),GOLD)
center('The Binary Near-Half Locus',135,ImageFont.truetype(FR,38),WHITE)
center('Subset moments. Triangular. Closed.',190,ImageFont.truetype(FR,32),CYAN)
# exact subset lattice of a 4-set: levels by |I|, edges I -> I+{j}
levels={}
for r in range(5):
    subs=list(itertools.combinations(range(4),r)); levels[r]=subs
pos={}
for r,subs in levels.items():
    for i,s in enumerate(subs):
        x=140+i*(800/max(1,len(subs)-1)) if len(subs)>1 else 540
        pos[s]=(x,300+r*130)
for s,(x,y) in pos.items():
    for j in range(4):
        if j not in s:
            t=tuple(sorted(s+(j,))); x2,y2=pos[t]
            d.line([x,y,x2,y2],fill=(40,80,140),width=3)
for s,(x,y) in pos.items():
    c=[CYAN,GOLD,PINK,WHITE,GOLD][len(s)]; r=13 if 0<len(s)<4 else 17
    d.ellipse([x-r,y-r,x+r,y+r],fill=c)
    lab=''.join(str(i+1) for i in s) or '0'
    f=ImageFont.truetype(FB,20); d.text((x-d.textlength(lab,font=f)/2,y+18),lab,font=f,fill=WHITE)
center('Every proper subset I gives one equation Q_I = 0',985,ImageFont.truetype(FB,32),WHITE)
center('Diagonal = product of margin imbalances, never zero',1045,ImageFont.truetype(FB,32),PINK)
center('HIST ALONE IS COMPLETE.',1125,ImageFont.truetype(FB,44),GOLD)
center('Crew 6089 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1235,ImageFont.truetype(FR,25),WHITE)
img.save('poster.png'); print('poster.png',img.size)
