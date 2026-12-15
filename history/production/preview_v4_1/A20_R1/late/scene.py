from motif import relic
"""WSY R1, #7–9 and return to the windowsill. Global inclusive cues."""
from PIL import Image as I,ImageDraw as D,ImageFont as FT,ImageOps
from math import *
from functools import lru_cache
from pathlib import Path
import cv2 as cv
import numpy as np
from motif import star,line
HERE=Path(__file__).resolve().parent
V=HERE.parents[1]
ranges=[(6500,6644),(7214,7420),(7727,7857),(8273,8426)]
N='#211f31';P='#f4eddd';W='#fffaf2';U='#674289';Q='#826aa1';C='#4e7a7f';S='#f7d2b6';T='#deb092'
L=I.Resampling.LANCZOS
def q(f,a,b):
 t=min(1,max(0,(f-a)/(b-a)));return t*t*(3-2*t)
def interp(f,*keys):return float(np.interp(f,keys[::2],keys[1::2]))
def put(b,a,x,y):
 at=(round(x),round(y))
 if b.mode=='RGBA':b.alpha_composite(a,at)
 else:b.paste(a,at,a)
def ln(b,pts,c=N,w=2):D.Draw(b).line(pts,c,w,joint='curve')
def el(b,x,y,r,h,c=None,o=N,w=2):D.Draw(b).ellipse((x-r,y-h,x+r,y+h),c,o,w)
def poly(b,pts,c,o=N,w=2):
 D.Draw(b).polygon(pts,c)
 if o:ln(b,pts+[pts[0]],o,w)
@lru_cache(None)
def font(sz):return FT.truetype(str(V/'95/NotoSansMono-Bold.ttf'),sz)
def txt(b,x,y,t,sz=22,c=N,anchor='mm'):D.Draw(b).text((x,y),t,c,font(sz),anchor=anchor)
def lyrics(b,f,words,x=59,y=73):
 for n,(a,w) in enumerate(words):
  if f<a:break
  width=font(31).getlength(w)
  hot=n==len(words)-1 or f<words[n+1][0]
  if hot:D.Draw(b).rectangle((x-5,y-19,x+width+5,y+21),U)
  txt(b,x,y,w,31,W if hot else N,'lm');x+=width+17
def pointer(b,x,y,ang=0,k=1):
 a=radians(ang);poly(b,[(x+k*(u*cos(a)-v*sin(a)),y+k*(v*cos(a)+u*sin(a))) for u,v in [(0,0),(34,37),(17,35),(25,57),(15,61),(7,39),(-5,50)]],W,N,3)
def clear():return I.new('RGBA',(1280,720))
@lru_cache(50)
def art(p,w=0):
 a=I.open(V/p).convert('RGBA')
 return a.resize((w,round(w*a.height/a.width)),L) if w else a
def blocks(a,p):
 return a.resize((ceil(a.width/p),ceil(a.height/p)),I.Resampling.BOX).resize(a.size,I.Resampling.NEAREST)
def fade(a,f,start,end,face=None):
 if f<start:return a
 p=10 if f<start+(end-start)*.35 else 22 if f<start+(end-start)*.72 else 40
 z=blocks(a,p)
 if face:
  m=I.new('L',z.size);D.Draw(m).ellipse(face,255);z.paste(a,(0,0),m)
 z.putalpha(z.getchannel('A').point(lambda i:round(i*(1-.89*q(f,start+2,end+1)))))
 return z
@lru_cache(4)
def sheet(kind):
 rng=np.random.default_rng(204)
 y,x=np.mgrid[:720,:1280]
 t=(rng.normal(0,3,x.shape)+1.6*rng.normal(size=(720,1))+1.4*rng.normal(size=(1,1280)))
 if kind==9:t+=np.sin(y*.86+np.sin(x*.03)*1.4)*1.8+np.sin(y*.38+x*.02)*2
 b=I.fromarray(np.uint8(np.clip(np.array({7:(235,230,217),8:(246,231,202),9:(236,222,200)}[kind])+t[:,:,None],0,255)))
 d=D.Draw(b,'RGBA')
 if kind==9:
  for y0 in [184,250,333,441,586,711]:
   d.line((0,y0,1280,y0),fill=(78,45,42,88),width=2);d.line((0,y0+2,1280,y0+2),fill=(255,250,235,202),width=2)
   for x0 in range(-220,1630,230):
    d.line((x0,y0,640+(x0-640)*1.12,y0+min(143,y0*.32)),(78,45,42,33),1)
  for i in range(48):
   x0=rng.integers(0,1280);y0=rng.integers(180,720);d.ellipse((x0,y0,x0+int(rng.integers(50,700)),y0+int(rng.integers(1,8))),outline=(94,54,44,23))
  d.polygon([(0,0),(1280,0),(1280,181),(0,181)],(254,250,238,207))
  for x0 in (250,612,996):d.polygon([(x0,0),(x0+114,0),(x0-167,720),(x0-420,720)],(255,254,236,57))
 elif kind==7:
  for j in range(0,1280,30):d.line((j,0,j,720),(76,87,88,19))
  for j in range(0,720,30):d.line((0,j,1280,j),(76,87,88,19))
 return b
def hand(b,x,y,angle=0,s=1):
 # elongated index leading, grouped knuckles, thumb and the contrasting french cuff
 def p(pts):
  a=radians(angle)
  return [(x+s*(u*cos(a)-v*sin(a)),y+s*(u*sin(a)+v*cos(a))) for u,v in pts]
 poly(b,p([(-390,-77),(-99,-48),(-96,26),(-390,62)]),N)
 poly(b,p([(-146,-59),(-92,-50),(-92,31),(-156,38),(-143,17)]),'#f3e2c0')
 poly(b,p([(-91,-44),(-69,-48),(-48,-42),(-8,-18),(0,-9),(0,-3),(-5,1),(-17,-2),(-39,-11),(-26,9),(-29,18),(-37,22),(-43,30),(-56,34),(-85,24),(-101,21),(-101,-40)]),S)
 poly(b,p([(-98,11),(-72,19),(-52,19),(-31,10),(-30,17),(-48,31),(-58,32),(-98,21)]),T,None)
 for j in range(3):ln(b,p([(-39-j*9,-11+j*7),(-27-j*9,9+j*6),(-33-j*9,15+j*6)]),'#8e5a55',1)
 ln(b,p([(-15,-6),(-6,-3)]),W,3)
 poly(b,p([(-141,-54),(-103,-51),(-104,29),(-139,34)]),'#a77eb6')
 for i in [-28,-8,12]:ln(b,p([(-138,i-12),(-107,i+4)]),P)
 poly(b,p([(-177,-28),(-170,-14),(-159,-9),(-170,-6),(-177,9),(-181,-6),(-193,-9),(-181,-14)]),'#f6c566')
def tank(b,x,y,right):
 for r,c,o in [(216,'#b8b3ac',None),(213,'#d1c3ad',N),(205,'#fbf5dd',N),(198,'#817a7b',N),(189,'#c9baab' if right else '#628d94',N),(170,'#ebdeca' if right else '#85acb0','#616066')]:
  el(b,x,y,r,r,c,o,3)
 for i in range(120):
  a=i*pi/60;r=199 if i%5 else 195
  ln(b,[(x+r*cos(a),y+r*sin(a)),(x+206*cos(a),y+206*sin(a))],N,1)
 for i in [-1,1]:
  el(b,x+211*i,y,14,23,'#adb3b1');el(b,x+211*i,y,7,8,P)
 for rr in (182,185,208):D.Draw(b).arc((x-rr,y-rr,x+rr,y+rr),186,279,W,2)
 if right:
  for j in range(-10,11):
   w=sqrt(160**2-(15*j)**2);ln(b,[(x-w,y+j*15),(x+w,y+j*15)],'#d7cab7',1)
def water(f,base):
 b=sheet(7).copy()
 u=q(f,6573,6603);x=round(364+23*(q(f,6500,6522)-u));y=round(362-16*(1-u))
 tank(b,x,y,False);tank(b,924,362,True)
 for a in (0,1):
  txt(b,357+a*565,626,('CASTOR   /   01','POLLUX   /   02')[a],18,C)
 for j in range(4):
  r=((f-6500+j*11)*4)%177
  if r>4:D.Draw(b).arc((x-r,y-r,x+r,y+r),35+j*80,136+j*80,'#d9eee5',2)
 if f<6619:
  z=clear()
  # Mirror on the left water surface.
  a=art('91/cache/p0.png',470).crop((76,0,406,313)).transpose(I.Transpose.FLIP_TOP_BOTTOM)
  m=I.new('L',a.size);D.Draw(m).ellipse((8,1,320,309),178)
  a.putalpha(I.fromarray(cv.bitwise_and(np.asarray(a.getchannel('A')),np.asarray(m))))
  put(z,a,x-165,y-156)
  if f<6580:
   touch=q(f,6516,6528)-q(f,6533,6545)
   place=q(f,6531,6546)-q(f,6549,6555)
   hand(z,467-65*touch+171*place,-21+332*touch+251*place,107,1.05)
   t=q(f,6532,6549);s=q(f,6568,6580)
   # thumb moves over a single bead on the outer right rim
   a2=q(f,6550,6565)
   ex=908+149*t+54*a2+130*s;ey=-23+228*t+68*a2-220*s
   if f<6559:
    el(b,1095,239,10,13,'#5d909e');el(b,1093,235,4,4,W,None)
   hand(z,ex,ey,140,1.1)
  z=fade(z,f,6605,6618);put(b,z,0,0)
 # spoon comes to rest at side
 w=q(f,6529,6548);sx=552+73*w;sy=266+128*w
 for k,c in [(20,N),(14,'#b4bacc'),(5,W)]:ln(b,[(sx,sy),(sx+20,sy-191)],c,k)
 el(b,sx,sy,28,46,'#c6cbce');el(b,sx,sy,21,37,'#7c8290');el(b,sx-8,sy-15,4,11,W,None)
 if f<6523 or f>=6573:
  pointer(b,x+201+19*u,y+101+89*u,79-99*u)
 if f<=6634:star(b,x+43,y+26,26,1-.59*q(f,6623,6634))
 relic(b,7,f)
 if 6510<=f<=6538:D.Draw(b).rectangle((49,48,787,98),P)
 if f<=6538:lyrics(b,f,[(6433,'Some'),(6442,'of'),(6450,'us'),(6461,'empty,'),(6486,'some'),(6495,'of'),(6501,'us'),(6513,'filled'),(6521,'up')])
 if f<6523:
  r=round(10+1580*q(f,6500,6523));cx=round(55+330*q(f,6500,6523));m=I.new('L',b.size);D.Draw(m).ellipse((cx-r,350-r,cx+r,350+r),255)
  base.paste(b,(0,0),m);el(base,cx,350,r,r,None,W,3);return base
 if f>=6625:
  t=q(f,6625,6634)
  for j in range(9):
   for k in [0,1]:
    u0=760+(j-4)*60;w0=round(232*t)
    ln(b,[(u0,580-w0),(u0,580+w0)] if k==0 else [(760-w0,580+60*(j-4)),(760+w0,580+60*(j-4))],Q,1)
 if f>=6635:return I.blend(b,base,q(f,6634,6644))
 return b

@lru_cache(1)
def sill():
 return I.open(HERE.parent/'early/sill_bare.png').convert('RGB')
def garden(f,base):
 b=sill().copy()
 # original opening bloom registered to the returned sill
 flower=base.crop((359,186,562,382));a=np.array(flower).astype('f')
 alpha=np.uint8(np.clip(np.minimum(a[:,:,2]-a[:,:,1]-10,a[:,:,0]-a[:,:,1]-1)*7,0,255))
 mask=cv.morphologyEx(np.uint8(alpha>48)*255,cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
 cnt,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
 mask[:]=0
 for c in cnt:
  if cv.contourArea(c)>400:cv.drawContours(mask,[c],-1,255,-1)
 flower.putalpha(I.fromarray(cv.GaussianBlur(mask,(3,3),.65)))
 put(b,flower,280,151)
 if 7295<=f<=7370:
  # caliper stays in the present. Pointer intercepts its shank before it reaches the bloom
  hold=q(f,7317,7338);push=max(0,(f-7346)/24);cx=round(1292-554*hold+865*push)
  crop=base.crop((max(546,cx-324),70,1280,483))
  z=np.asarray(crop).astype('f');m=np.uint8((z.min(2)<158)|(z.max(2)-z.min(2)>43))*255
  # preserve the complete jaw silhouette but remove old pointer
  contours,_=cv.findContours(m,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE);m[:]=0
  for c in contours:
   x,y,w,h=cv.boundingRect(c)
   if h>112 or w>=86:cv.drawContours(m,[c],-1,255,-1)
  crop.putalpha(I.fromarray(m));put(b,crop,max(546,cx-324),70)
 t=q(f,7214,7244);u=q(f,7326,7342);v=q(f,7346,7360);a=q(f,7360,7387)
 x=62+578*t+99*u+505*v-604*a;y=571+69*sin(pi*t)-35*t-221*u+221*a
 if 7341<=f<=7360 and x<1210:x=cx-4
 if not 7348<=f<=7360:pointer(b,x,y,14-58*t+115*u-120*a,1.16)
 if f>=7386:
  z=q(f,7386,7416);x0=381+237*z;y0=243+254*z
  leaf=I.new('RGBA',(110,95))
  poly(leaf,[(5,60),(12,36),(35,24),(67,23),(94,32),(70,54),(32,62)],'#ac77de')
  for i in (0,5,10):ln(leaf,[(8,59),(38,40+i),(87,33)],U,1)
  put(b,leaf.rotate(z*255,I.Resampling.BICUBIC),x0-55,y0-47)
 b.paste(base.crop((0,0,1280,46)),(0,0));b.paste(base.crop((0,672,1280,720)),(0,672))
 return I.blend(base,b,q(f,7214,7221)) if f<7221 else b

@lru_cache(1)
def hairclip():
 cap=cv.VideoCapture(str(V/'98/h.mp4'));out=[]
 for i in range(27):
  ok,a=cap.read();assert ok;out.append(I.fromarray(cv.cvtColor(a,cv.COLOR_BGR2RGB)))
 cap.release();return out
@lru_cache(1)
def room():
 b=sheet(8).copy()
 d=D.Draw(b,'RGBA')
 for x in (45,265,485,705,925,1145):
  d.rectangle((x,55,x+202,518),fill=(255,252,234,199),outline=N,width=3)
  d.rectangle((x+5,60,x+197,513),outline='#bbab96',width=2)
  for j in range(4):ln(b,[(x+42+j*9,60),(x+4,198+j*12)],'#ebdaca',3)
 for y in [184,490]:d.rectangle((0,y,1280,y+14),'#ccafa0',N,width=2)
 d.rectangle((0,514,1280,720),'#bd8d69',N,width=4)
 for j in range(30):d.line((0,524+j*7,1280,524+j*7),fill=(92,62,41,47),width=1)
 for x in [102,505,866]:d.polygon([(x,0),(x+145,0),(x+378,720),(x-50,720)],(255,250,205,68))
 return b
def capkey(b,x,y,ang,letter='M',size=108,h=0):
 z=I.new('RGBA',(148,150));d=D.Draw(z)
 d.rounded_rectangle((9,21,139,146),17,'#432b49',N,width=4)
 d.rounded_rectangle((9,13+h,139,138),14,'#aa8ab7',N,width=3)
 d.rounded_rectangle((14,11+h,133,120+h),13,'#fbebd2',N,width=3)
 d.rounded_rectangle((19,17+h,128,114+h),10,None,'#d2aa9c',2)
 txt(z,74,61+h,letter,78,U)
 for j in range(6):ln(z,[(34+j*16,126+h),(30+j*16,131+h)],N,1)
 z=z.rotate(ang,I.Resampling.BICUBIC,expand=True)
 z=z.resize((round(z.width*size/108),round(z.height*size/108)),L)
 put(b,z,x-z.width/2,y-z.height/2)
def room8(f,base):
 if f<=7753:return hairclip()[f-7727].copy()
 if f>=7832:
  z=clear();capkey(z,round(445+172*q(f,7832,7847)),round(561-182*q(f,7832,7847)),11.5,size=round(87-52*q(f,7832,7847)))
  z.putalpha(z.getchannel('A').point(lambda x:round(x*(1-q(f,7846,7857)))))
  put(base,z,0,0);return base
 # Keep one physical keyboard. Rotation is about its M key.
 lev=q(f,7756,7763);flip=q(f,7764,7768);camera=q(f,7773,7782);lift=q(f,7766,7775)
 ang=11.5*(1-lev+flip)+4*sin(pi*q(f,7766,7771))
 px,py=445,561
 b=room().copy();z=clear()
 if f<7810:
  k=1+sum(f>=j for j in [7763,7766,7784,7788,7792])
  actor=art(f'../art_fill_v4_1/repair_R1_3_42/0008_K0{k}_ACTOR.png',1218)
  dx=round(142-14*q(f,7784,7791));dy=round(-7-11*sin(q(f,7790,7796)*pi)-6*sin(q(f,7796,7802)*pi))
  put(z,actor,dx,dy)
  
  if f>=7795:z=fade(z,f,7795,7809,(605,130,886,421) if f<=7802 else None)
  put(b,z,0,0)
 # keyboard lip in front hides the natural lower bust contour; hand drawn above key below
 d=D.Draw(b)
 d.rounded_rectangle((16,478,1258,692),26,'#835b62',N,width=4)
 d.rounded_rectangle((18,478,1256,675),26,'#dbb99d',N,width=4)
 for x,l in zip([116,273,608,765,922,1079],['B','N',',','.','/','?']):capkey(b,x,561,0,l,102)
 capkey(b,px,py,ang,'M',112,round(6*(lev-flip)))
 if f<7775:
  # index returns behind the desk lip, never running over her face
  arm=clear();hx=px+5+184*lift;hy=py-127+99*lev-143*lift
  hand(arm,hx,hy,147,1.33)
  ax=round(hx+194);ay=round(hy-117)
  m=I.new('L',arm.size);d0=D.Draw(m);d0.rectangle((0,0,ax,720),255)
  d0.ellipse((ax-72,ay-70,ax+65,ay+78),255)
  arm.putalpha(I.fromarray(cv.bitwise_and(np.array(arm.getchannel('A')),np.array(m))).point(lambda t:round(t*(1-lift))))
  put(b,arm,0,0)
 # camera tilts clockwise, cancelling the off-level key only
 A=cv.getRotationMatrix2D((px,py),-11.5*camera,1)
 b=I.fromarray(cv.warpAffine(np.asarray(b),A,b.size,flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE))
 dx=round(142-14*q(f,7784,7791));dy=round(-7-11*sin(q(f,7790,7796)*pi)-6*sin(q(f,7796,7802)*pi))
 sx,sy=A@np.array([dx+694,dy+220,1]);star(b,sx,sy,31,1-.92*q(f,7814,7831))
 relic(b,8,f)
 if f<=7829:D.Draw(b).rectangle((34,31,597,84),P)
 if f<=7829:lyrics(b,f,[(7735,"You're"),(7742,'the'),(7749,'only'),(7759,'perfect'),(7786,'human'),(7808,'for'),(7819,'me')],42,57)
 x=round(375-215*q(f,7772,7784))
 D.Draw(b).rounded_rectangle((x-92,169,x+92,223),7,N)
 txt(b,x,193,'(^  M)',30,W)
 ln(b,[(x-9,197),(x-9,181),(x-18,190),(x-9,181),(x,190)],W,3)
 return b

def pet(n,w=0):return art('95/cache/'+n+'.png',w)
def pup(b,f):
 # Front plane is a separate character; never use this alpha for the recording.
 t=q(f,8273,8311);step=q(f,8327,8344);x=round(-475+465*t+48*step)
 y=round(315-7*sin(t*4*pi)-11*sin(step*pi))
 turn=q(f,8343,8354)
 def pos(i,j):return round(x+i*.269),round(y+j*.269)
 def piece(n,i,j):
  a=pet(n);put(b,pet(n,round(a.width*.269)),*pos(i,j))
 el(b,x+239,y+291,215,10,'#a48c79',None)
 piece('tail',22,199)
 poly(b,[pos(i,j) for i,j in [(691,601),(798,570),(1018,602),(1133,823),(903,921),(632,761)]],'#df814a')
 piece('body',114,572)
 if f<8348:
  piece('head',962,180)
  piece('ear_L',729,252);piece('ear_R',1270,222)
 else:
  a=pet('turn',185);put(b,a.rotate(7*(1-turn),I.Resampling.BICUBIC),*pos(823,130))
 piece('collar',1033,612)
 xx,yy=pos(1175,703)
 ln(b,[(xx,yy-5),(xx-76,yy+17)],N,3)
 tag=I.new('RGBA',(205,54))
 poly(tag,[(2,19),(16,5),(201,5),(201,51),(16,51),(2,40)],'#f1bc9c',N,3)
 el(tag,17,27,6,6,P)
 txt(tag,114,27,'FOREST_PUPPY',22,N)
 put(b,tag.rotate(2+7*sin(4*pi*t)+10*sin(step*pi),I.Resampling.BICUBIC),xx-106,yy-2)
 # A beat of empty space under the lifted paw, then settle beyond the cursor
 ax,ay=pos(1358,838);s=sin(pi*step)
 paw=pet('paw_R',72).rotate(-27*s,I.Resampling.BICUBIC,center=(4,44))
 if f<8344:pointer(b,round(486-100*q(f,8304,8326)),round(482+116*q(f,8304,8326)),18,.92)
 else:pointer(b,386-39*q(f,8344,8352),598+35*q(f,8344,8352),18,.92)
 put(b,paw,ax,ay-34*s)
def last(f,base):
 b=sheet(9).copy()
 if f<8379:
  z=clear()
  # Lowered gaze held throughout. Retain the old pet, cuff and hand as independent plates.
  x=443;y=28;w=684
  a=pet('K1under',w)
  el(z,798,663,282,23,'#a88e7d',None)
  v=q(f,8279,8302);t=q(f,8304,8320);u=q(f,8327,8368)
  # The forepaw rises from the old cuff. Wrist stays hinged at the sleeve.
  ay,ax=np.mgrid[0:200,0:259].astype('f')
  wgt=np.clip((ay-74)/82,0,1)*np.exp(-((ax-78)/33)**2)
  old=a.copy();r=(200,429,459,629)
  old.paste(I.fromarray(cv.remap(np.asarray(a.crop(r)),ax-8*u*wgt,ay+26*u*wgt,cv.INTER_LINEAR)),r[:2])
  put(z,old,x,y)
  hx=round(x+470-32*v-30*t-9*u);hy=round(y+547+5*v+7*t-15*u)
  # the narrow gold piping and the hand pivot together, without stretching fingers
  poly(z,[(x+477,y+483),(x+493,y+521),(x+460,y+568),(hx-8,hy+20),(hx-9,hy-28)],'#260f37','#1c0f2b',2)
  ln(z,[(x+489,y+518),(x+464,y+551),(hx-4,hy+12)],'#cf9a58',2)
  pad=pet('K1pet',w).crop((275,407,530,667))
  hand9=pad.rotate(14*v+9*t-6*u,I.Resampling.BICUBIC,center=(195,140))
  put(z,hand9,hx-195,hy-140)
  put(z,pet('K1over',w),x,y)
  z=z.resize((960,540),L)
  stage=clear();put(stage,z,302,179);z=fade(stage,f,8360,8379)
  put(b,z,0,0)
 if f<=8413:star(b,965,339,24,1-.94*q(f,8387,8413))
 relic(b,9,f)
 if f<8348:pup(b,f)
 else:
  # Match the live-dog drawing on the cut to the first bark
  u=q(f,8348,8359);x=round(98+64*u);y=604
  a=pet('ruff1').copy()
  D.Draw(a).polygon([(230,0),(394,0),(394,137),(340,218),(212,191)],(0,0,0,0))
  D.Draw(a).polygon([(351,154),(385,140),(394,111),(394,200),(360,254),(336,230)],(0,0,0,0))
  D.Draw(a).polygon([(309,167),(394,140),(394,239),(333,214)],(0,0,0,0))
  put(a,pet('turn').resize((250,264),L),142,4+13*(1-u))
  h=round(247+46*u);y-=h
  el(b,x+132,604,145,7,'#a48c79',None)
  put(b,a.resize((264,h),L),x,y)
  ln(b,[(x+156,y+110),(x+189,y+152)],N,3)
  D.Draw(b).rounded_rectangle((x+120,y+148,x+284,y+185),5,'#f1bc9c',N,width=2)
  txt(b,x+202,y+165,'FOREST_PUPPY',18,N)
  pointer(b,420,560,18,.92)
 if f<=8343:lyrics(b,f,[(8279,'If'),(8316,"you're"),(8323,'a'),(8328,'dog')])
 elif f<=8409:lyrics(b,f,[(8366,'A'),(8372,'little'),(8386,'puppy')])
 elif f>=8418:lyrics(b,f,[(8418,'Going')])
 return b

def render(f,base):
 if 6500<=f<=6644:return water(f,base)
 if 7214<=f<=7420:return garden(f,base)
 if 7727<=f<=7857:return room8(f,base)
 if 8273<=f<=8426:return last(f,base)
 return base



