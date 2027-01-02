# the sheet of the pictures for the screen with the rules: 3 x 11 cells of 330 x 220 -> foto/regole.webp
import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
import os
O=sys.argv[1].rstrip('/')+'/'; QUI=os.path.dirname(os.path.abspath(__file__))+'/'; L,A=330,220
def foto(n, box=None, luce=1.0):   # box: x, y, width in pixels of the source (height = 2/3)
    im=Image.open(O+n+'.png').convert('RGB')
    if box: x,y,w=box; im=im.crop((int(x),int(y),int(x+w),int(y+w*2/3)))
    im=im.resize((L,A),Image.LANCZOS)
    if luce!=1: im=Image.fromarray(np.clip(np.asarray(im).astype(float)*luce,0,255).astype('uint8'))
    return im.filter(ImageFilter.UnsharpMask(1.0,60,2))
def viola(i):                       # the three drawings of the arena on a violet evening
    v=Image.open(QUI+'arena_regole.webp').convert('RGBA'); q=v.height; v=v.crop((q*i,0,q*(i+1),q))
    yy,xx=np.mgrid[0:A*2,0:L*2].astype(float); d=np.hypot((xx-L)/(L*1.05),(yy-A*1.02)/(A*1.15)); k=np.clip(1-d,0,1)[...,None]**1.1
    a=np.array([46,26,92.]); b=np.array([150,104,232.]); im=Image.fromarray((a+(b-a)*k).astype('uint8')).convert('RGBA'); v=v.resize((A*2-24,A*2-24),Image.LANCZOS); om=Image.new('RGBA',v.size,(18,6,50,0)); om.putalpha(v.getchannel('A').point(lambda p:int(p*.45))); im.alpha_composite(om.filter(ImageFilter.GaussianBlur(9)),(L-v.width//2,22)); im.alpha_composite(v,(L-v.width//2,8)); return im.convert('RGB').resize((L,A),Image.LANCZOS)
D=3 # the cards: css pixels x 3
R=[[foto('208a',(30,95,580)),foto('208e',(40,30,640)),foto('208c',(130,45,560))],
   [foto('203a'),foto('203b2',(150,110,480)),foto('203c',(60,60,560))],
   [viola(0),viola(1),viola(2)],
   [foto('201a',(40,10,600)),foto('201b',(20,0,620)),foto('201c',(90,40,560))],
   [foto('30a',(20,40,620)),foto('30b1',(20,60,600)),foto('30c1',(70,50,600))],
   [foto('89a',(10,40,640)),foto('89b0',(90,120,540)),foto('89c1',(90,90,580))],
   [foto('p204_2',(36*D,612*D,330*D)),foto('p204_2',(72*D,559*D,244*D)),foto('p204_5',(70*D,484*D,300*D))],
   [foto('p205_0a',(77*D,431*D,235*D)),foto('p205_v430',(8*D,246*D,300*D)),foto('p205_f',(10*D,258*D,345*D))],
   [foto('p206_0a',(0*D,394*D,390*D)),foto('p206_y',(96*D,392*D,290*D)),foto('p206_0b',(96*D,710*D,198*D))],
   [foto('207a',(24,8,690)),foto('207b',(30,40,660)),foto('207c',(20,10,690))],
   [foto('209a',(160,172,462)),foto('209b',(40,20,620)),foto('209c',(62,2,628))]]
im=Image.new('RGB',(L*3,A*len(R)))
for r,riga in enumerate(R):
    for c,f in enumerate(riga): im.paste(f,(c*L,r*A))
im.save(QUI+'../../game/foto/regole.webp',quality=73,method=6)
print(im.size, os.path.getsize(QUI+'../../game/foto/regole.webp'))
