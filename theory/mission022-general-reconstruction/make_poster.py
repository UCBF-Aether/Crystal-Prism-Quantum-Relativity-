from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1350
img=Image.new('RGB',(W,H),(18,20,28)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
INK,GOLD,CYAN,PINK=(245,240,225),(230,180,60),(60,200,220),(240,90,140)
def center(t,y,f,fill=INK): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
center('MISSION 022',44,ImageFont.truetype(FB,64),GOLD)
center('General Subsystem Reconstruction',118,ImageFont.truetype(FB,42),INK)
center('One Weyl orbit of frames. Nothing lost.',172,ImageFont.truetype(FR,30),CYAN)
# Exact D4 Cartan Gram grid
G=[[2,-1,0,0],[-1,2,-1,-1],[0,-1,2,0],[0,-1,0,2]]
x0,y0,cell=300,250,120
for i in range(4):
    for j in range(4):
        v=G[i][j]; col=GOLD if v==2 else PINK if v==-1 else (70,74,90)
        d.rounded_rectangle([x0+j*cell+6,y0+i*cell+6,x0+(j+1)*cell-6,y0+(i+1)*cell-6],18,outline=col,width=5)
        f=ImageFont.truetype(FB,44); t=str(v)
        d.text((x0+j*cell+(cell-d.textlength(t,font=f))/2,y0+i*cell+34),t,font=f,fill=INK)
center('fixed simple basis alpha0: Gram = Cartan',760,ImageFont.truetype(FB,30),INK)
# W-orbit ring of encodings
cx,cy,R=540,960,120
for i in range(24):
    a=2*math.pi*i/24; x,y=cx+R*math.cos(a),cy+R*math.sin(a)
    col=[GOLD,CYAN,PINK][i%3]; d.ellipse([x-13,y-13,x+13,y+13],fill=col)
center('E_w(S) for w in W',cy-24,ImageFont.truetype(FB,34),INK)
center('J_Phi(S) = J_Phi(S\')  iff  S\' = wS',1120,ImageFont.truetype(FB,40),GOLD)
center('PROVED: general tuples, every k. Depth-r frames.',1180,ImageFont.truetype(FB,29),CYAN)
center('OPEN: J* completeness, efficient invariant.',1228,ImageFont.truetype(FB,29),PINK)
center('Crew 6092 - Atlas 1.0 frozen - DOI 10.5281/zenodo.25718183',1288,ImageFont.truetype(FR,23),INK)
img.save('poster.png'); print('poster.png',img.size)
