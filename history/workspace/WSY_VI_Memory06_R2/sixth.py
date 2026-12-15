"""WSY VI #0006, global frames. Generates a new isolated clip only.
python -B -X utf8 sixth.py still 5382 5421 5464 5509 / python ... sixth.py render
"""
from pathlib import Path
import os, sys, math, random, csv, subprocess as sp, json, hashlib, time
from math import sin,cos,pi,exp,radians
from functools import lru_cache
import numpy as np
import cv2 as cv
from PIL import Image as Im, ImageDraw as Dr, ImageFont as Font, ImageFilter as Fl, ImageChops
cv.setNumThreads(2)
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent
PROJ=Path(os.environ.get("WSY_ROOT",r"./inputs/MV\world. search (you);"))
P=PROJ/'production'
A=P/'preview_v4_1'/'A21_memory'
SRC=A/'A21_I-IX_F0000-8856.mp4'
sys.path.insert(0,str(A))
from pin import tile
W,H=1280,720
S=2
Z=(W*S,H*S)
INK='#101426'; NIGHT='#171932'; G='#ecb855'; PG='#ffe0a3'; WHT='#fff5de'; V='#a58aff'
X0,Y0=640,346
Y,X=np.indices((H,W),np.float32)
reg=np.random.default_rng(68713)
paperNoise=reg.normal(0,1,(H,W)).astype('f')
grain=paperNoise+cv.GaussianBlur(paperNoise,(7,7),1.75)*1.7
def ff(a):return np.uint8(np.clip(a,0,255))
def sat(t):return max(0,min(1,t))
def ease(t):
 t=sat(t);return t*t*(3-2*t)
def rxy(x,y):return round(S*x),round(S*y)
def pts(p):return [rxy(x,y) for x,y in p]
def new(c=None):return Im.new('RGBA',Z,c or (0,0,0,0))
def small(z):return z.resize((W,H),Im.Resampling.LANCZOS)
def line(d,p,c,w=1):d.line(pts(p),c,width=max(1,round(S*w)),joint='curve')
def box(d,x,y,u,v,c=None,o=None,w=1):d.rectangle((*rxy(x,y),*rxy(u,v)),c,o,width=round(w*S))
def poly(d,p,c,o=None,w=1):
 d.polygon(pts(p),c)
 if o:line(d,p+[p[0]],o,w)
def ell(d,x,y,a,b,c=None,o=None,w=1):d.ellipse((*rxy(x-a,y-b),*rxy(x+a,y+b)),c,o,width=max(1,round(w*S)))
def arc(d,x,y,r,a,b,color,w=1):
 d.arc((*rxy(x-r,y-r),*rxy(x+r,y+r)),a,b,color,width=max(1,round(S*w)))
def polar(x,y,r,ang):return x+r*cos(radians(ang)),y+r*sin(radians(ang))
fonts={'m':'consolab.ttf','r':'consola.ttf','s':'BOD_B.TTF','b':'FRAHV.TTF','n':'ARIALNB.TTF','i':'impact.ttf','d':'BOD_BLAR.TTF','t':'BOD_CB.TTF','a':'arialbd.ttf','g':'georgia.ttf'}
@lru_cache(128)
def font(f,sz):
 return Font.truetype(str(Path(os.environ['WINDIR'])/'Fonts'/fonts[f]),round(sz*S))
def tx(d,x,y,text,size,c=WHT,face='m',align='lm',spc=0):
 fo=font(face,size)
 if not spc:d.text(rxy(x,y),str(text),fill=c,font=fo,anchor=align);return
 for ch in text:
  d.text(rxy(x,y),ch,fill=c,font=fo,anchor='lm')
  x+=fo.getlength(ch)/S+spc
@lru_cache(60)
def letters(text,face,w,h):
 fo=font(face,142);x,y,u,v=fo.getbbox(text)
 z=Im.new('L',(u-x+12,v-y+12));Dr.Draw(z).text((6-x,6-y),text,255,font=fo)
 return z.crop(z.getbbox()).resize(rxy(w,h),Im.Resampling.LANCZOS)
def stamp(im,x,y,text,face,w,h,c):
 m=letters(text,face,w,h)
 im.paste(c,(*rxy(x,y),*rxy(x+w,y+h)),m)
def sparkle(d,x,y,r,c):
 poly(d,[(x+(r if j%2==0 else r*.24)*cos(j*pi/4),y+(r if j%2==0 else r*.24)*sin(j*pi/4)) for j in range(8)],c)
def grainprint(z,k=2.4):
 a=np.asarray(z.convert('RGB'),dtype='f')
 return Im.fromarray(ff(a+grain[:,:,None]*k))
def put(z,a,x,y):z.alpha_composite(a,(int(round(x)),int(round(y))))
def pin(z,drop=0,sh=0,hi=68):
 t,r=tile(hi,0,False);xy=(X0-r,Y0-r+drop)
 if sh:
  a=t.getchannel('A').filter(Fl.GaussianBlur(sh))
  z.paste((21,9,33),(xy[0]+2,xy[1]+3,xy[0]+2+t.width,xy[1]+3+t.height),a)
 z.paste(t,xy,t)
 return z
def pointer(z,x,y,a=-19,scale=1,sq=1):
 sheet=Im.new('RGBA',(240,260));d=Dr.Draw(sheet)
 p=[(0,0),(-18,37),(-6,32),(-6,55),(6,55),(6,32),(18,37)]
 pp=[(60+(i*cos(radians(a))-j*sin(radians(a)))*scale,58+(j*cos(radians(a))+i*sin(radians(a)))*scale*sq) for i,j in p]
 poly(d,[(u+2,v+3) for u,v in pp],(5,5,25,95))
 poly(d,pp,'#fffef6','#16132e',3.0)
 sheet=sheet.resize((120,130),Im.Resampling.LANCZOS)
 z.paste(sheet,(round(x)-60,round(y)-58),sheet)
def screw(d,x,y,r,ang=-38):
 for j,col in enumerate(['#100c20','#926442','#ffe8ab','#482829','#926043','#e7ad63']):
  rr=r*(1-j*.115);ell(d,x,y,rr,rr,col)
 arc(d,x,y,r*.68,200,320,'#fff0ae',1.5)
 line(d,[polar(x,y,r*.5,ang),polar(x,y,r*.5,ang+180)],'#291628',max(1,r*.17))
@lru_cache(1)
def midnight():
 # Printed astronomical planisphere and the horizontal line spectrum.
 a=np.array([15,18,37],np.float32)+np.zeros((H,W,3),'f')
 r=np.sqrt((X-452)**2+(Y-346)**2)
 glow=np.exp(-((X-456)**2/230000+(Y-296)**2/116000))
 a+=glow[:,:,None]*[25,21,50]
 a+=((X/W)**2)[:,:,None]*[6,3,10]
 a+=(((X+Y*1.6)%8)<1)[:,:,None]*[1,1.4,3]
 a+=((r<298)*1.)[:,:,None]*[21,5,34]
 z=Im.fromarray(ff(a)).resize(Z).convert('RGBA')
 d=Dr.Draw(z)
 for x in range(0,1280,40):line(d,[(x,0),(x,H)],'#292844',.5)
 for y in range(0,720,40):line(d,[(0,y),(W,y)],'#292844',.5)
 rng=random.Random(358)
 for j in range(990):
  x=rng.uniform(3,1279);y=rng.uniform(3,719)
  col=rng.choice(['#ead3a4','#69588d','#5d5782','#8182a9'])
  if j%53==0:sparkle(d,x,y,rng.randint(2,6),col)
  else:ell(d,x,y,rng.uniform(.3,1),.7,col)
 # Large brass disk. Astronomical line work runs behind the hair.
 cx,cy=444,352
 for r,co,w in [(415,'#39365c',1),(398,'#5f4d68',1),(358,'#927362',1),(350,'#f3c87b',1),(345,'#886351',3),(340,'#fbd088',1),(310,'#ffdd95',1),(307,'#926e58',1),(299,'#ce9755',4),(289,'#eed29a',1),(279,'#664e62',1)]:
  ell(d,cx,cy,r,r,None,co,w)
 for i in range(360):
  p=polar(cx,cy,341,i);q=polar(cx,cy,319 if i%10==0 else 326 if i%5==0 else 334,i)
  line(d,[p,q],PG if i%5==0 else '#c79565',1.4 if i%10==0 else .7)
  if i%15==0:
   line(d,[polar(cx,cy,290,i),polar(cx,cy,74,i)],'#786080',.65)
   sparkle(d,*polar(cx,cy,308,i),4.8,PG)
  if i%30==0 and i not in (0,60,120):
   tx(d,*polar(cx,cy,373,i),f'{i:03d}',13,'#deba89','r','mm')
  if i%2==0:line(d,[polar(cx,cy,353,i),polar(cx,cy,361 if i%10==0 else 356,i)],'#856350',.6)
 for s in [-1,1]:
  points=[]
  for j in range(361):
   u=293*cos(radians(j));v=114*sin(radians(j))
   points.append((cx+.83*u+.555*v*s,cy-.555*u*s+.83*v))
  line(d,points,'#b89572',1.1)
 for i in range(13):arc(d,cx,cy,249-i*3,130,246,'#513e75',1)
 for a0 in (138,212,268,330):
  arc(d,cx,cy,353,a0,a0+12,G,4)
  sparkle(d,*polar(cx,cy,353,a0+12),8,PG)
 # Fine copperplate eclipse inside the zodiac.
 ell(d,cx,cy,246,246,'#221c41','#826172',1.4)
 for y in range(-242,243,3):
  o=math.sqrt(244**2-y**2)
  line(d,[(cx-o,cy+y),(cx+o,cy+y)],'#594070',.65)
 ell(d,cx,cy,217,217,'#12132c','#ddb56d',1)
 for u in range(0,180,6):
  p=polar(cx,cy,270,u);q=polar(cx,cy,270,u+180)
  if u%30==0:line(d,[p,q],'#6b4f68',.5)
 # engraved trim
 for yy in [28,692]:
  line(d,[(25,yy),(1255,yy)],'#a68064',1)
  for j in range(0,1230,9):
   ln=9 if j%45==0 else 4
   line(d,[(25+j,yy),(25+j,yy+(ln if yy<100 else -ln))],'#a88062',.6)
 for xx in [25,1255]:
  line(d,[(xx,28),(xx,692)],'#af856a',1)
  for yy in [28,692]:sparkle(d,xx,yy,10,PG)
 for i in range(44):
  y=102+i*11.7
  line(d,[(30,y),(40+(i%4==0)*8,y)],'#a27a66',.8)
 tx(d,63,61,'ARCHIVE   /   0006',16,PG,'m','lm',1.2)
 tx(d,62,661,'PLAYBACK',13,'#ac9ebf','r','lm',2)
 return z


@lru_cache(5)
def actor(k):
 z=Im.open(A/'vi'/('K%d_clean.png'%k)).convert('RGBA')
 bb=z.getbbox()
 # match K4 strand beneath the pin. The individual plates already animate her eyes.
 px,py=[(630,517),(635,510),(624,493),(619,485)][k-1]
 sc=.671
 z=z.crop(bb)
 z=z.resize((round(z.width*sc*S),round(z.height*sc*S)),Im.Resampling.LANCZOS)
 pos=rxy(X0-(px-bb[0])*sc,Y0-(py-bb[1])*sc)
 layer=new()
 put(layer,z,*pos)
 return layer
@lru_cache(5)
def actorShade(k):
 alpha=actor(k).getchannel('A')
 rim=alpha.filter(Fl.MaxFilter(5));q=new()
 q.paste('#c19280',(0,0,*Z),rim)
 q.alpha_composite(actor(k))
 return q
def spectrum(d,f):
 x,y=844,454;w=369
 for ix in range(0,w,3):
  u=ix/w
  h=3+sum(k*exp(-((u-a)/b)**2) for a,b,k in [(.13,.028,16),(.34,.016,32),(.405,.041,19),(.66,.028,27),(.79,.008,39),(.86,.018,22)])
  h*=1 if f>=5410 else .9+.1*cos(f*.6-u*20)
  line(d,[(x+ix,y),(x+ix,y-h)],G if h>23 else '#ae90f2',1.3)
 line(d,[(x,y+1),(x+w,y+1)],'#ab9479',1)
 for j in range(4):tx(d,x+123*j,y+16,str(700+j*50),12,'#cebba5','r','mm')
def skyline(b,f):
 d=Dr.Draw(b)
 if f>=5394:
  tx(d,1216,61,'SYS_CLK  12.14 23:59:59' if f<5400 else 'SYS_CLK  12.15 00:00:00',18,'#e3d6cc','m','rm')
 # horizon of the stellar instrument: the spectrum contracts into a rule
 x=762;y=362
 if f<5410:
  t=ease((f-5382)/17)
  for j in range(88):
   h=(52+76*sin(j*0.142)**12+16*cos(j*.78))*sin(pi*j/88)
   h=(.03+.97*ease((5410-f)/11))*h*ease((f-5378)/10)
   line(d,[(x+j*5,y-h),(x+j*5,y+1)],'#aa8ae8' if j%4 else PG,1.65)
  line(d,[(x,y),(x+445*t,y)],G,1.7);sparkle(d,x+445*t,y,7,PG)
 else:
  box(d,746,358,1224,399,'#edba60')
  tx(d,760,378,'LAST_SEEN',21,INK,'m','lm',1.15)
  tx(d,960,378,'//',18,'#67402f')
  tx(d,1209,378,'03:12:44',26,INK,'m','rm')
  stamp(b,748,167,'Argon','s',474,178,'#885177')
  stamp(b,745,164,'Argon','s',474,178,WHT)
  line(d,[(751,143),(1220,143)],'#be9868',1)
  sparkle(d,1220,143,5,PG)
 if f<5455:spectrum(d,f)
def verse(b,f):
 d=Dr.Draw(b)
 v=('I’M' if f>=5395 else '')+(' SEARCHING' if f>=5405 else '')+(' FOR' if f>=5420 else '')
 if f>=5432:v='SEARCHING'+(' FOR' if f>=5446 else '')+(' YOU' if f>=5452 else '')
 if v:
  x=1209
  w=round(font('b',39).getlength(v)/S)
  box(d,x-w-17,530,1224,592,'#bb9af7')
  tx(d,x,560,v,39,INK,'b','rm')
  for k in range(3):
   xp=x-w-27-7*k
   line(d,[(xp,530),(xp-9,592)],'#ad8cf3',2)
def rings(f):
 z=midnight().copy()
 d=Dr.Draw(z);a=-17*(1-ease((f-5382)/17))
 for k in range(18):
  u=k*20+6+a
  arc(d,444,352,278,u,u+16,'#f7ba63' if k%3==1 else '#967396',2)
  ell(d,*polar(444,352,278,u),3.7,3.7,INK,PG,.95)
 # small ringed planet on orbit
 x,y=polar(444,352,326,198+a)
 ell(d,x,y,15,15,'#f3b866',WHT,1)
 for j in range(6):arc(d,x,y,14-j,33,174,'#945170',1)
 p=[(x+32*cos(i*pi/60)+2*sin(i*pi/60),y-10*cos(i*pi/60)+5*sin(i*pi/60)) for i in range(121)]
 line(d,p,PG,1.8)
 return z
@lru_cache(38)
def portrait(f):
 k=1+(f>=5390)+(f>=5393)+(f>=5396)
 z=rings(f);skyline(z,f)
 if f>=5455:
  # The word has depth: an outline cut behind the hair, a single solid face in front.
  d=Dr.Draw(z);t=ease((f-5455)/6)
  w=round(1005+173*t);lx=(1280-w)//2
  box(d,1,481,1279,642,'#5c3699')
  for y in range(484,641,5):line(d,[(0,y),(1279,y)],'#9163b9',.7)
  for y in (477,646):line(d,[(0,y),(1279,y)],G,1.8)
  stamp(z,lx,488,'EVERYWHERE','i',w,142,'#b288da')
 z.alpha_composite(actorShade(k))
 d=Dr.Draw(z)
 if f>=5455:
  stamp(z,lx+4,513,'EVERYWHERE','i',w,151,'#211635')
  stamp(z,lx,506,'EVERYWHERE','i',w,151,'#fff0cf')
  line(d,[(865,470),(1220,470)],G,2)
  tx(d,1219,452,'SEARCHING FOR YOU',30,PG,'b','rm')
 else:verse(z,f)
 return grainprint(small(z),2.15)


def quadWood(d,quad,palette,count,seed):
 # four corners s0,t0 s1,t0 s1,t1 s0,t1. Grain follows t.
 rng=random.Random(seed);p0,p1,p2,p3=quad
 def at(u,v):
  return tuple((1-u)*((1-v)*p0[q]+v*p3[q])+u*((1-v)*p1[q]+v*p2[q]) for q in (0,1))
 poly(d,quad,palette[2],INK,2.4)
 for j in range(count):
  pu=(j+.5)/count; x=rng.uniform(0,.88);extent=rng.uniform(.2,.9)
  if j%3==0:x=0;extent=1
  points=[]
  for k in range(46):
   v=min(1,x+extent*k/45)
   u=pu+(.0032*sin(v*31+pu*14)+.007*cos(v*11+pu*7)+.002*sin(v*5+pu*44))*sin(pi*pu)
   points.append(at(u,v))
  line(d,points,rng.choice(palette),rng.choice([.55,.72,1.2,1]))
 for j in range(6):
  u=.1+rng.random()*.8;v=.1+rng.random()*.8
  for rad in [1,1.45,1.85]:
   line(d,[at(u+.005*rad*sin(vv*.12566),v+.014*rad*cos(vv*.12566)) for vv in range(51)],palette[rng.choice([0,1,3])],.55)
 line(d,quad+[quad[0]],INK,2.3)
def copper(d,a,b,w):
 for t,col in [(w+3,INK),(w+1,'#884633'),(w,'#dea35b'),(w*.56,'#ffdd91'),(w*.25,'#ffefbc')]:
  line(d,[a,b],col,t)
wood=['#432433','#78383b','#985045','#b9684d','#e69b61']
walnut=['#281934','#3c2032','#553042','#674050','#a15c4d']
lightwood=['#6a3939','#a75e43','#be7353','#da9363','#ecb574']
def backroom():
 z=new('#efd9b4');d=Dr.Draw(z);rng=random.Random(1431)
 # second plane in afternoon light
 box(d,0,0,1280,359,'#dfaf81')
 poly(d,[(0,0),(610,0),(80,400),(0,400)],'#725567')
 for i in range(0,1279,5):
  line(d,[(i,120),(i-200,350)],'#c69880' if i>440 else '#98706f',.55)
 for j in range(4):
  x=925+105*j
  poly(d,[(x,60),(x+88,60),(x-90,319),(x-176,319)],'#ffefd2')
 for u,v,c in [(300,325,'#ac7061'),(325,330,'#69425a'),(331,339,'#e2a973')]:
  box(d,0,u,1280,v,c)
 # Floor plane, grain follows perspective.
 for i,y in enumerate([339,356,387,443,548,705]):
  w=[0,1,2,3,4,6][i]
  line(d,[(0,y),(1280,y)],'#71485a',1+w*.35)
  line(d,[(0,y+2+w*.27),(1280,y+2+w*.27)],'#fff6d6',1+w*.65)
  x=180-34*i if i%2 else 1027+24*i
  line(d,[(x,y),(x+(-1 if i%2 else 1)*(4+i*8),y+18+4*i*i)],'#ac7160',1.3)
 for i in range(910):
  x=rng.uniform(-190,1260); y=339+380*rng.random()**1.55
  l=rng.uniform(25,339)
  line(d,[(x+l*j/20,y+sin(j*.38)*.6+(j/20-.5)*rng.uniform(-1,1)) for j in range(21)],rng.choice(['#dcb98e','#f6e3bb','#ce9b7b','#bd9170','#ffefd0']),rng.uniform(.5,1))
 # angled shadow printed in translucent ink
 shadow=new();dd=Dr.Draw(shadow)
 poly(dd,[(0,338),(1095,338),(724,448),(291,615),(0,575)],(56,34,74,126))
 poly(dd,[(0,415),(330,425),(860,388),(660,456),(0,467)],(36,19,57,109))
 for j in range(-150,771,5):line(dd,[(j,475),(j-286,607)],(250,209,157,77),.8)
 z.alpha_composite(shadow)
 d=Dr.Draw(z)
 for x,y,w in [(207,373,68),(1074,352,63)]:
  ell(d,x,y,w*1.65,7,'#6b4853')
  ell(d,x,y,w*.7,6,'#271832')
  a=x-w/2
  quadWood(d,[(a-11,40),(a+w+15,40),(a+w,y),(a,y)],walnut,43,x)
  box(d,a-2,y-34,a+w+2,y,'#3e2c4a',INK,2)
  copper(d,(a,y-7),(a+w,y-7),3);copper(d,(a,y-30),(a+w,y-30),2)
 # Under-table structure recedes into the shadows.
 poly(d,[(0,0),(1280,0),(1280,79),(911,181),(0,173)],'#18182b')
 for y in range(15,177,4):line(d,[(0,y),(940,y-84)],'#553449',1.3)
 quadWood(d,[(0,119),(0,175),(1010,172),(1010,97)],walnut,48,37)
 for x in (0,814):
  poly(d,[(x+24,93),(x+119,31),(x+190,43),(x+92,179)],'#442b3d',INK,4)
 for j in range(21):
  line(d,[(0,180+j*6),(1250,177-j*2)],'#432639',.6)
 return z.filter(Fl.GaussianBlur(1.25*S))
@lru_cache(1)
def joinery():
 z=new();d=Dr.Draw(z)
 # Wide rails and the triangular elbow cast a strong occlusion shadow.
 quadWood(d,[(-20,-60),(-20,146),(619,102),(619,-124)],wood,215,10)
 quadWood(d,[(800,-132),(800,130),(1300,-4),(1300,-205)],lightwood,138,29)
 quadWood(d,[(305,130),(400,124),(552,198),(542,238)],walnut,51,85)
 line(d,[(0,139),(537,103)],'#ffcd88',3)
 line(d,[(0,149),(537,113)],'#28172a',8)
 line(d,[(0,161),(538,124)],'#6c4350',6)
 line(d,[(803,125),(1281,-3)],'#201629',7)
 quadWood(d,[(961,84),(1040,60),(810,261),(806,194)],walnut,60,77)
 # Leg front, bevelled side and their joint with the apron.
 quadWood(d,[(500,-96),(767,-52),(750,394),(528,391)],lightwood,220,94)
 quadWood(d,[(767,-52),(852,-107),(819,354),(750,394)],walnut,111,43)
 for x in (521,545,738,751):
  xx=635+(x-635)*.847
  line(d,[(x,0),(xx,349)],'#4b2137',3);line(d,[(x+3,0),(xx+3,349)],'#ffcc8f',2)
 for x in [399,461,749,820]:
  if x<509:screw(d,x,56,15,20 if x==399 else -54)
 # Subtle braces echo the gold engraved chart on the portrait.
 poly(d,[(475,-10),(522,-10),(522,79),(489,80),(476,64)],'#33283d',INK,3)
 copper(d,(480,5),(480,62),3)
 screw(d,501,36,14,40)
 for i in range(9):
  line(d,[(531+5*i,4),(738-4*i,2)],'#955240',1)
 # Dovetail at front foot, shadow and side plate.
 poly(d,[(520,203),(756,205),(824,169),(822,257),(520,263)],'#41233b')
 poly(d,[(755,210),(837,168),(827,362),(751,403)],'#251938',INK,3)
 for j in range(17):
  x=758+4*j
  line(d,[(x,223-j*2.2),(x-5,391-j*2)],'#543457' if j%2 else '#39254c',1.8)
 for y0 in [210,227,242,380,390,399]:
  off=(y0-222)*.028
  copper(d,(754-off,y0),(835-off,y0-42),4 if y0%2==0 else 6)
 for y in [260,352]:screw(d,795-(y-274)*.045,y,9,57)
 # Purple enamel cuff, curved specular cuts, two rolled bronze rims.
 box(d,513,209,759,404,'#201428',INK,3)
 for i in range(239*2):
  v=i/(239*2)
  r=.20+.28*sin(5*v)+.5*exp(-((v-.12)/.055)**2)+.79*exp(-((v-.84)/.054)**2)+.11*sin(545*v)
  col=tuple(int(j) for j in np.clip(np.array([46,29,77])+np.array([63,58,88])*r,0,255))
  line(d,[(517+i*.5,211),(517+i*.5,401)],col,.5)
 for y0 in [219,235,259,392,400]:
  copper(d,(517,y0),(759,y0),7 if y0 in (219,400) else 2)
 for j in range(46):
  xx=520+j*5.2
  line(d,[(xx,239),(xx,251 if j%5 else 256)],'#f6cf8d',1 if j%5 else 2)
 for x in [540,731]:
  for y in [280,370]:
   screw(d,x,y,12,38 if y>340 else -38)
  sparkle(d,x,325,7,'#edbf71')
 for i in range(6):
  r=57+i*3
  arc(d,X0,Y0,r,213,326,'#ab7690',.75)
 for j in [0,1]:
  x1=553+164*j
  line(d,[(x1,278),(x1,381)],'#b78272',1)
  line(d,[(x1+3,278),(x1+3,381)],'#dfb37f',.6)
 for r,c in [(55,INK),(53,'#ffcc7f'),(51,'#a15d48'),(49,'#402149'),(47,'#352248'),(43,'#dda35e'),(41,'#6d414c'),(39,'#181431')]:
  ell(d,X0,Y0,r,r,c)
 for a in range(0,360,5):
  line(d,[polar(X0,Y0,44,a),polar(X0,Y0,48 if a%30 else 50,a)],'#ecc786',.75 if a%30 else 1.8)
 arc(d,X0,Y0,52,164,302,PG,3)
 arc(d,X0,Y0,39,23,122,'#946494',2)
 for th in (0,90,180,270):sparkle(d,*polar(X0,Y0,47,th),4.7,WHT)
 return z
@lru_cache(1)
def distant():return backroom()
@lru_cache(10)
def shoe(drop=0):
 z=distant().copy()
 sh=new();d=Dr.Draw(sh)
 ell(d,624,425,218-drop*2,16-drop*.35,(38,14,37,105+drop*4))
 ell(d,641,416,118+drop,6,(16,14,30,85+min(162,drop*16)))
 z.alpha_composite(sh.filter(Fl.GaussianBlur(max(2,8-drop*.57))))
 put(z,joinery(),0,drop*S)
 if drop>0:z.paste(joinery().crop((0,0,W*S,1)).resize((W*S,drop*S)),(0,0))
 return grainprint(small(z),3.05)


@lru_cache(1)
def ui():
 cap=cv.VideoCapture(str(SRC));cap.set(1,5518)
 z={}
 for f in range(5518,5535):
  ok,v=cap.read();assert ok
  z[f]=Im.fromarray(cv.cvtColor(v,cv.COLOR_BGR2RGB))
 cap.release()
 return z
@lru_cache(1)
def portrait_silent():
 z=rings(5463);z.alpha_composite(actorShade(4))
 return small(z).convert('RGB')
@lru_cache(1)
def wood_soft():
 return cv.GaussianBlur(np.asarray(shoe()),(0,0),sigmaX=34,sigmaY=29)
def load_at(f):
 return 0 if f<5509 else [0,0,1,4,8,12,11,9,7,7,8][min(f-5509,10)]
def dolly(f):return ease((f-5517)/16)
def cursor_y(f):return 413+max(0,load_at(f)-8)
@lru_cache(64)
def mosaic(step,cell):
 # Same tile address in both plates, no geometric displacement, no holes.
 size=(W//cell,H//cell)
 a=np.asarray(portrait(5463).resize(size,Im.Resampling.BOX),'f')
 b=np.asarray(shoe().resize(size,Im.Resampling.BOX),'f')
 amt=step/100.
 c=a*(1-amt)+b*amt
 if step>=53:
  # New plate: no glyph data is sampled here. Keep a warm memory of the face
  # while the frozen tiles acquire the low-frequency palette of the new room.
  v=portrait_silent().resize(size,Im.Resampling.BOX)
  l=np.asarray(v.convert('L'),np.float32)
  # Three terrace-like bands of incidental light through the form.
  xx,yy=np.meshgrid((np.arange(size[0])+.5)*cell,(np.arange(size[1])+.5)*cell)
  o=xx-X0;p=yy-Y0
  theta=.98*np.exp(-((o/410.)**2+(p/379.)**2))
  xx1=X0+np.cos(theta)*o+np.sin(theta)*p
  yy1=Y0-np.sin(theta)*o+np.cos(theta)*p
  light=np.asarray(wood_soft(),'f')
  sc=cv.remap(light,xx1.astype('f'),yy1.astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
  st=np.asarray(v.convert('RGB'),'f')
  c=st*(1-amt)+amt*sc
  if step>=74:
   c+=(l[:,:,None]-62)*(.52 if step==74 else .35)
  c=np.round(c/9.)*9.
 yy,xx=np.indices(c.shape[:2])
 # Emulate limited print density; suppress the underlying pin mark at its centre.
 ink=(c.mean(2,keepdims=True)-102)*.19
 c+=ink
 lum=c.mean(2,keepdims=True)
 c=lum+(c-lum)*1.14
 c[(abs((xx+.5)*cell-X0)<max(45,cell*.7))&(abs((yy+.5)*cell-Y0)<max(35,cell*.65))]=[63+amt*6,38+amt*5,86]
 return Im.fromarray(ff(c)).resize((W,H),Im.Resampling.NEAREST)
def phase(f):
 if f<5471:return (0,0)
 if f<5476:return (0,20)
 if f<5480:return (7,40)
 if f<5484:return (20,80)
 if f<5490:return (53,80)
 if f<5496:return (74,40)
 if f<5509:return (91,20)
 return (100,0)
def caption(z,f):
 if f<5484:return
 text='I'+(' can' if f>=5490 else '')+(' see' if f>=5496 else '')+(' you' if f>=5509 else '')+(' in' if f>=5522 else '')
 # match the next plate's type lock-up
 sz=30; w=round(len(text)*.6*sz)+40;h=44;x=640-w//2;y=594
 m=Im.new('RGBA',((w+10)*2,110));d=Dr.Draw(m)
 box(d,3,4,3+w,4+h,'#475471')
 box(d,0,0,w,h,INK,'#8bcabc')
 fn=Font.truetype(str(P/'fonts'/'NotoSansMono-Bold.ttf'),60)
 d.text((w,h-2),text,font=fn,anchor='mm',fill='#faf7ee')
 t=next(u for u in [5522,5509,5496,5490,5484] if u<=f)
 ln=len(text.split()[-1])*18*sat((f-t+1)/4)
 line(d,[(w-10,h-3),(w-10-ln,h-3)],'#9b51e0',3)
 m=m.resize((w+10,55),Im.Resampling.LANCZOS)
 z.paste(m,(x,y),m)
def frame(f):
 assert 5382<=f<=5534
 drop=0
 if f<5471:
  # Retain quiet holds while the name is read.
  src=f
  for a,b in [(5410,5419),(5420,5431),(5432,5445),(5446,5451),(5452,5454),(5461,5470)]:
   if a<=f<=b:src=a
  z=portrait(src).copy()
  return pin(z,sh=1.9)
 if f<5509:
  z=mosaic(*phase(f)).copy()
  if 5476<=f<=5479:
   # Registered to the opening insertion caret rather than to the star.
   lo,hi=[(319,368),(320,366),(323,358),(329,352)][f-5476]
   a,b=z.getpixel((996,341)),np.float32([155,105,247])
   c=tuple(ff(np.float32(a)+(b-np.float32(a))*[.90,.82,.70,.49][f-5476]))
   Dr.Draw(z).rectangle([995,lo,997,hi],c)
  pin(z)
  if f>=5480:
   sy=413
   pointer(z,640,sy,-18,1.08)
 else:
  drop=load_at(f)
  z=shoe(drop).copy()
  pin(z,drop=drop,sh=2)
  # Pull back over F5518–5533, holding F5534 for the cut.
  t=dolly(f)
  if t>0:
   w=round(1280-244*t);h=round(720-274*t)
   base=ui()[f].copy()
   bg=Im.fromarray(ff(np.asarray(base)*0+np.array([239,236,230])+grain[:,:,None]*1.3))
   base.paste(bg.crop((95,68,1185,568)),(95,68))
   base.paste(bg.crop((362,572,936,658)),(362,572))
   # Uniform camera pullback about the stationary cursor tip.
   u=1-.247*t
   px,py=640,413
   r=cv.warpAffine(np.asarray(z),np.array([[u,0,(1-u)*px],[0,u,(1-u)*py]],'f'),(W,H),flags=cv.INTER_LANCZOS4,borderMode=cv.BORDER_REFLECT101)
   x0=round(640-w/2);y0=round((720-h)/2-29*t)
   # use allowed crop to keep the edge continuous
   x0=max(x0,math.ceil(px*(1-u))+1)
   y0=max(y0,math.ceil(py*(1-u))+1)
   x1=1280-x0;y1=min(y0+h,math.floor(H-(H-py)*(1-u))-1)
   base.paste(Im.fromarray(r[y0:y1,x0:x1]),(x0,y0))
   Dr.Draw(base).rectangle((x0,y0,x1,y1),outline='#4d3b56',width=2)
   z=base
  pointer(z,640,cursor_y(f),-18+max(0,drop-7)*.85,1.08,1-.032*max(0,drop-7))
 caption(z,f)
 return z


def render():
 dest=OUT/'M06_R2_F5382-5534.mp4'
 master=OUT/'M06_R2.mkv'
 # Preserve RGB for the editorial conform. AAC supplied separately on viewing copies.
 args=['ffmpeg','-loglevel','error','-y','-nostdin','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-an','-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','3','-g','30',str(master)]
 p=sp.Popen(args,stdin=sp.PIPE)
 for f in range(5382,5535):
  z=frame(f)
  if f in [5382,5399,5410,5464,5472,5477,5482,5485,5491,5501,5509,5514,5534]:z.save(OUT/f'F{f}.png')
  p.stdin.write(z.tobytes())
  if f%20==0:print(f,flush=True)
 p.stdin.close();assert p.wait()==0
 plan=[(5382,5534,dest,'A21_A_VI.wav'),(5321,5623,OUT/'M06_R2_context_F5321-5623.mp4','A21_VI_context.wav')]
 for a,b,d,au in plan:
  wav=A/'parts'/au
  assert wav.exists()
  args=['ffmpeg','-y','-loglevel','error','-nostdin','-i',str(master),'-i',str(wav)]
  if a==5382:args+=['-map','0:v']
  else:
   args+=['-ss',str(a/30),'-t',str((b-a+1)/30),'-i',str(SRC),'-filter_complex','[2:v]split=2[x][y];[x]trim=end_frame=61,setpts=N/(30*TB)[lead];[0:v]format=yuv420p,setpts=N/(30*TB)[scene];[y]trim=start_frame=214:end_frame=303,setpts=N/(30*TB)[trail];[lead][scene][trail]concat=n=3:v=1:a=0[out]','-map','[out]']
  args+=['-map','1:a','-r','30','-c:v','libx264','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-crf','11','-c:a','aac','-b:a','320k','-video_track_timescale','15360','-movie_timescale','44100','-movflags','+faststart',str(d)]
  sp.run(args,check=True)
  print(d.name,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='render':render()
 elif sys.argv[1]=='still':
  for f in map(int,sys.argv[2:]):frame(f).save(OUT/f'p{f}.png')
