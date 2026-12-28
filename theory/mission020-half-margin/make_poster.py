from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; img=Image.new('RGB',(W,H),(24,18,10)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
GOLD,CYAN,PINK,WHITE,CREAM=(245,197,66),(0,220,220),(255,64,129),(240,244,255),(250,240,214)
def center(t,y,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 020',50,ImageFont.truetype(FB,64),GOLD)
center('The Half-Margin Locus',130,ImageFont.truetype(FR,40),WHITE)
center('alpha = 0  .  the balance point',190,ImageFont.truetype(FR,32),CYAN)
# Exact marginal table x_R=[3,2,1,2,1,2,2,1] as 2x4 grid of stacked dots; parity checkerboard behind
xR=[3,2,1,2,1,2,2,1]
gx,gy,cell=190,300,175
for a,c in enumerate(xR):
    col,row=a%4,a//4; x0,y0=gx+col*cell,gy+row*cell
    parity=bin(a).count('1')%2
    d.rectangle([x0,y0,x0+cell-14,y0+cell-14],fill=(58,44,20) if parity else (18,52,58),outline=GOLD if parity else CYAN,width=4)
    for j in range(c):
        cx=x0+42+(j%2)*72; cy=y0+42+(j//2)*72; r=24
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=PINK if parity else GOLD)
    lab=format(a,'03b')[::-1]
    f=ImageFont.truetype(FB,24); d.text((x0+10,y0+cell-48),lab,font=f,fill=WHITE)
center('x_R = [3,2,1,2, 1,2,2,1]  parity component c = 1',705,ImageFont.truetype(FB,30),CREAM)
# balance beam: alpha axis with zero fulcrum
by=830; d.line([140,by,940,by],fill=WHITE,width=6)
for i,lab in enumerate(['-4','-2','0','+2','+4']):
    x=180+i*180; d.line([x,by-18,x,by+18],fill=CYAN,width=5)
    f=ImageFont.truetype(FB,28); d.text((x-d.textlength(lab,font=f)/2,by+30),lab,font=f,fill=GOLD if lab=='0' else WHITE)
d.polygon([(540,by+8),(500,by+95),(580,by+95)],fill=PINK)
center('Half margin: the diagonal vanishes. The locus is exact.',985,ImageFont.truetype(FB,32),WHITE)
center('No collision found. No universality claimed.',1045,ImageFont.truetype(FB,32),PINK)
center('HIST HELD EVERYWHERE SEARCHED.',1125,ImageFont.truetype(FB,42),GOLD)
center('Crew 6090 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1235,ImageFont.truetype(FR,25),WHITE)
img.save('poster.png'); print('poster.png',img.size)
