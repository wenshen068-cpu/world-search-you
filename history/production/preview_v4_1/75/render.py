from pathlib import Path
import sys,ast,csv,subprocess as sp
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
P=D.parents[1]
R=D.parent/'r03'
sys.path[:0]=[str(R),str(P)]
import finish_v4_1 as fx
from runtime_v41 import dial
from PIL import Image as I,ImageDraw as ID,ImageFilter
from math import *
from functools import lru_cache as cache
import numpy as np
for node in ast.parse((R/'optics.py').read_text('utf8')).body:
 if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','') in ('LINES','WEIGHTS'):
  globals()[node.targets[0].id]=ast.literal_eval(node.value)
assert len(LINES)==len(WEIGHTS)==28
N='#10172d'; K='#080f20'; B='#232e4b'; M='#445377'; S='#94a4c3'; W='#f4f0e9'; V='#ba9aff'; G='#f8b640'
def ease(t):return fx.ink.ease(t)
def txt(b,x,y,t,s=16,c=W):fx.text(b,x,y,str(t),s,c)
def box(b,x,y,w,h,c=None,o=None,k=1):ID.Draw(b).rectangle((x,y,x+w-1,y+h-1),c,o,k)
def ln(b,pts,c,w=1):ID.Draw(b).line(pts,c,w)
def circ(b,x,y,r,c=None,o=None,k=1):ID.Draw(b).ellipse((x-r,y-r,x+r,y+r),c,o,k)
def polar(a,r,x=640,y=360):return round(x+r*cos(a)),round(y+r*sin(a))
def panel(b,x,y,w,h,base=B,edge=S):
 fx.drop(b,x,y,w,h);box(b,x+4,y+5,w,h,K);box(b,x,y,w,h,base,edge,2)
 box(b,x+4,y+4,w-8,h-8,None,K);ln(b,[x+5,y+5,x+w-6,y+5],M)
def chrome(b,f):
 b.paste(fx.bar,(0,674));box(b,145,681,210,28,W);txt(b,250,695,'[ RADAR_SCAN ]',18,N)
 box(b,1039,682,207,28,fx.N);txt(b,1143,696,f'12.14 23:58:{f//30-60:02}',24)
 box(b,0,0,1280,35,K);ln(b,[0,34,1279,34],S)
 txt(b,141,17,'02   /   SPECTROMETER',17)
 txt(b,1118,17,f'00:{f//1800:02}:{f//30%60:02}.{f%30:02}   //   F{f}',16,S)
 for i in range(129):
  x=320+i*5;ln(b,[x,10,x,23 if i%8==0 else 16],(S if f>=2464 else V if f>=2367 else G) if i==(2457 if 2458<=f<=2463 else f)%129 else M)
@cache(8)
def silver(w,h):
 a=np.array(fx.guilloche_border(w,h))
 a[a[:,:,0]>a[:,:,2],:3]=(155,175,211)
 return I.fromarray(a)
def silver_lace(b,x,y,w,h):
 p=silver(w,h);b.paste(p,(x,y),p)
sky=fx.stock(1280,720,[20,28,51],amp=2.7)
for x in range(0,1280,20):ln(sky,[x,0,x,675],B if x%80 else '#303c58')
for y in range(0,675,20):ln(sky,[0,y,1280,y],B if y%80 else '#303c58')
for x in range(0,1280,80):
 for y in range(80,675,80):
  ln(sky,[x-4,y,x+4,y],M);ln(sky,[x,y-4,x,y+4],M)
silver_lace(sky,9,41,1262,626)
def drum(b,marked=True):
 for r in [303,299,284,278,262,258,247,217,181,143,103,58]:
  circ(b,640,360,r,None,W if r==278 else M,2 if r in (278,258) else 1)
 for i in range(540):
  a=i*tau/540
  ln(b,[polar(a,283),polar(a,297 if i%5==0 else 289)],S if i%5==0 else M)
  if i%30==0:
   ln(b,[polar(a,55),polar(a,246)],M)
   ln(b,[polar(a,250),polar(a,277)],G,4)
   if marked:txt(b,*polar(a,232),f'{i//30+1:02}',16,W)
 for j in range(8):
  ln(b,[polar(t/100,199+9*sin(t*.32+j*.4)) for t in range(630)],'#43456d')
 ln(b,[0,360,1280,360],S);ln(b,[640,35,640,674],S)
base=sky.copy();drum(base)
radial=sky.copy();drum(radial,False)
# Square-cut modular type, including the diagonal web of N and leg of R.
paths={
'S':[(94,32),(94,16),(16,16),(16,90),(94,90),(94,164),(16,164),(16,147)],
'E':[(94,16),(16,16),(16,164),(94,164),None,(16,90),(80,90)],
'A':[(16,180),(16,16),(94,16),(94,180),None,(16,97),(94,97)],
'R':[(16,180),(16,16),(94,16),(94,89),(16,89),None,(55,90),(98,174)],
'C':[(94,50),(94,16),(16,16),(16,164),(94,164),(94,130)],
'H':[(16,0),(16,180),None,(94,0),(94,180),None,(16,90),(94,90)],
'I':[(0,16),(66,16),None,(33,16),(33,164),None,(0,164),(66,164)],
'N':[(16,180),(16,4),None,(16,8),(94,172),None,(94,176),(94,0)],
'G':[(94,47),(94,16),(16,16),(16,164),(94,164),(94,96),(55,96)]}
def typeplate():
 mask=I.new('L',(2356,416));d=ID.Draw(mask);x=3
 for ch in 'SEARCHING':
  prev=None
  for p in paths[ch]:
   if p is not None and prev is not None:
    a,h=prev;u,v=p
    if a==u or h==v:
     dx=16 if a==u else 0;dy=16 if h==v else 0
     if h==v and abs(u-a)==78:dx=16
     d.rectangle(((x+min(a,u)-dx)*2.2,26+(min(h,v)-dy)*2,(x+max(a,u)+dx)*2.2,26+(max(h,v)+dy)*2),255)
    else:d.line(((x+a)*2.2,26+h*2,(x+u)*2.2,26+v*2),255,64)
   prev=p
  x+=125 if ch!='I' else 81
 edge=mask.filter(ImageFilter.MaxFilter(11))
 return [im.resize((1178,208),fx.L) for im in (mask,edge)]
letters,outline=typeplate()
clip=I.new('L',(2560,1440));circ(clip,1280,720,556,255);clip=clip.resize((1280,720),fx.L)
def word(b,f):
 gap=round(665*ease((f-2084)/26))
 # The subject seats on the third type shoulder, clipping against the same glass.
 x=311-gap;top=181+{2045:-14,2046:-4,2047:3,2048:1,2056:3}.get(f,0)
 if x+160>0:
  box(b,x+4,top+6,160,62,K)
  plate=fx.stock(160,62,[54,40,96],amp=3)
  box(plate,0,0,160,62,None,W,2)
  box(plate,5,5,150,52,N,V)
  for i in (11,148):
   for j in range(12,54,6):box(plate,i-3,j,7,2,V if f>=2049 else S)
  txt(plate,80,30,"I'm",48,'#f3f6ff')
  inv=I.fromarray(255-np.array(plate))
  inv=I.blend(inv,I.new('RGB',plate.size,'#d9ddff'),.12)
  plate.paste(inv,(0,0),clip.crop((x,top,x+160,top+62)))
  b.paste(plate,(x,top))
 if f<2055 or f>=2110:return
 y=239 if f==2055 else 259 if f==2056 else 256
 for j,(left,right) in enumerate(((0,545),(545,1178))):
  x=51+left+(2*j-1)*gap
  w=right-left
  if x>=1280 or x+w<=0:continue
  rect=(left,0,right,208);m=letters.crop(rect);o=outline.crop(rect)
  b.paste(K,(x+4,y+7),o);b.paste(W,(x,y),o)
  face=I.new('RGB',m.size,'#8659cc' if 2063<=f<=2066 else '#6941a1');inv=I.new('RGB',m.size,W)
  for t in range(0,w,6):
   ln(face,[t,0,t,208],'#7954ae');ln(inv,[t,0,t,208],'#e7e2de')
  face.paste(inv,(0,0),clip.crop((x,y,x+w,y+208)))
  a=np.array(face,dtype='int16');fx.ink.impression(a,np.asarray(m)/255)
  b.paste(fx.ink.rgb(a),(x,y),m)

@cache(None)
def column(i):
 b=fx.stock(64,442,[42,52,79],seed=i,amp=3)
 b.paste(fx.steel(6,442),(0,0));b.paste(fx.steel(5,442),(59,0))
 for j in range(7):
  y=2+j*63
  occupied=(j>=3 or i in (0,17) or (j>0 and (i==1 or i>=12)))
  box(b,5,y,54,59,K if not occupied else B,M)
  for yy in range(y+4,y+54,4):
   for x in range(9+(yy*(1 if i%2 else -1)//4)%4,57,4):b.putpixel((x,yy),(65,73,103))
  if occupied:
   for t in range(3):
    a=t*pi/3+i*.15
    ln(b,[(32+17*cos(q/10)*cos(a)-6*sin(q/10)*sin(a),y+30+17*cos(q/10)*sin(a)+6*sin(q/10)*cos(a)) for q in range(65)],'#647398')
   circ(b,32,y+30,3,S)
   n=[1,3,11,19,37,55,87][j]+i-(16 if j==0 and i else 10 if j in (1,2) and i>=12 else 0)+(14 if j>=5 and i>2 else 0)
   box(b,7,y+2,24,14,N);txt(b,19,y+9,f'{n:02}',12,S)
  for k in range(6):
   circ(b,11+k*8,y+54,2,K,M);box(b,34+4*k,y+3,2,5,'#b49061')
  ln(b,[7,y+58,57,y+58],S)
 for y in (12,430):fx.rivet(b,3,y,3)
 return b
def racks(b,f):
 for i in range(18):
  a=(i-8.5)*tau/18
  p=ease((f-2098-abs(i-8.5)*1.45)/15)
  if p==0:continue
  w=max(1,round(64*p));h=442
  x=640+round((i-8.5)*66*p);y=394
  tile=column(i).resize((w,h),I.Resampling.BILINEAR).convert('RGBA')
  b.paste(tile,(x-tile.width//2,y-tile.height//2),tile)
  fx.rivet(b,x,y-h//2+6,4)
def trace(b,pts,t,c,w):
 if t<=0:return
 for u,v in zip(pts,pts[1:]):
  p=min(1,t);t-=1
  pt=tuple(round(i+p*(j-i)) for i,j in zip(u,v))
  ln(b,[u,pt],c,w)
  if c in (G,"#bbaaff"):circ(b,*pt,4,W,G)
  if t<=0:break

def bank(dst,f):
 G="#bbaaff"
 step=(min(f,2246)-2127)*2//5*2.5+2127
 release=ease((f-2246)/10)
 for i,(x,on,s) in enumerate(zip((290,640,990),(2140,2175,2210),('01 H','06 C','10 Ne'))):
  start=(2127,2140,2175)[i]
  dock=on-9
  if f<start:continue
  # Lead extends from the left jack. Its nose seats in the top bezel.
  path=[(49,83+i*15),(x-140,83+i*15),(x-100,127),(x,127)]
  travel=min(1,(f-start+1)/(dock-start+1))
  for c,w in ((K,7),(M,3),(G,2)):
   trace(dst,path,3*travel*(1-release),c,w)
  if f<dock:continue
  hot=f>=on
  if hot:
   ret=[(x,293),(x,320+i*14),(x+41,361+i*14),(1168,361+i*14),(1201,328),(1201,333)]
   length=5*ease((f-on+1)/12)*(1-ease((f-2246)/7))
   for c,w in ((K,7),(M,3)):trace(dst,ret,length,c,w)
   trace(dst,ret,min(length,(step-2210)/7),G,3)
  q=min(ease((f-dock+1)/9),1-ease((f-2246-i)/8))
  if q<=0:continue
  b=dst.copy() if q<1 else dst
  panel(b,x-129,127,258,168,N,G if hot else M)
  if hot:
   b.paste(fx.steel(250,156,min(40,f-on)*.015),(x-125,133))
  box(b,x-119,139,238,144,B if hot else N)
  silver_lace(b,x-118,140,236,142)
  for u in (x-111,x+111):
   for v in (148,274):fx.rivet(b,u,v)
  c=W if hot else M
  txt(b,x-44,195,s,34,c);box(b,x-101,235,109,26,G if hot else B)
  txt(b,x-47,248,'ONLINE' if hot else 'STANDBY',18,N if hot else S)
  cx=x+57;cy=207
  if i==1:
   for j in range(7):
    xx,yy=polar(j*pi/3,27 if j<6 else 0,cx,cy)
    ln(b,[polar(pi/6+u*pi/3,16,xx,yy) for u in range(7)],c,2)
    if hot:circ(b,xx,yy,3,G)
  else:
   for r,n in ([(33,1)] if not i else [(18,2),(39,8)]):
    circ(b,cx,cy,r,None,c,2)
    if hot:
     for j in range(n):circ(b,*polar(j*tau/n+step*.046,r,cx,cy),5,G,W)
   circ(b,cx,cy,6,c)
  for j in range(12):box(b,x-79+j*14,296,7,7,G if hot else S)
  if q<1:
   half=round(6+141*ease(q*1.6));bottom=127+round(188*q)
   rect=(x-half,127,x+half,bottom)
   dst.paste(b.crop(rect),rect)
   ln(dst,[x-half, bottom,x+half-1,bottom],G,2)
   circ(dst,x,127,4,W,G)
 # Group terminal unrolls from the return bend. The bus lifts from the OS bar.
 if f>=2210:
  q=min(ease((f-2209)/7),1-release)
  if q>0:
   b=dst.copy()
   box(b,1175,301,53,58,N,G,2);txt(b,1201,330,'18',24)
   h=max(1,round(29*q));rect=(1175,330-h,1228,330+h)
   dst.paste(b.crop(rect),rect)
 shift=round(55*(1-min(ease((f-2126)/11),1-release)))
 b=dst.copy() if shift else dst
 panel(b,42,620,1196,39,N,M)
 txt(b,151,639,'BUS   /   GROUP 18',16,S)
 for i in range(105):box(b,270+i*9,631,6,16,G if (i-step//2)%35<4 else M)
 if shift:dst.paste(b.crop((26,607,1260,674)),(26,607+shift))
def arm(b,a,r,inner=0):
 for k in range(10):
  u=a-k*.022
  ln(b,[polar(u,inner),polar(u,r)],'#4e4778' if k%2 else '#706498')
 ln(b,[polar(a,inner),polar(a,r)],W,3)
 circ(b,*polar(a,r),6,G,W)
def opening(f):
 b=base.copy()
 if f<=2056:
  r=round(12+266*ease((f-2045)/11))
  circ(b,640,360,r,None,V,5);circ(b,640,360,r-4,None,'#eff8ff',2)
  for j in range(12):ln(b,[polar(j*tau/12,r),polar(j*tau/12,r+7)],W,2)
 if f>=2069 and f<=2098:
  a=(f-2069)*tau/30-pi/2;arm(b,a,276)
 racks(b,f)
 word(b,f)
 if 2069<=f<=2098:
  x,y=polar(a,250);y= min(y,165) if y<360 else max(y,495);box(b,x-38,y-13,76,26,V);txt(b,x,y,f'{(f-2069)*12:03} DEG',16,N)
 if f>=2127:
  bank(b,f)
 return b
def instrument(dst,f):
 level=sum(f>=h-3 for h in HITS)
 dead=f>=2464
 G=S if dead else V if level else '#f8b640'
 for side in (0,1):
  x=42+side*904
  # Only extend the drawer behind the travelling leaves, after rack collapse.
  edge=42 if not side else 1237
  rail=ease((f-2258-side)/7)
  if rail<=0:continue
  q=ease((f-2264-side)/13)
  if q<1:
   top=360-round(283*rail);end=360+round(173*rail)
   ln(dst,[edge,top,edge,end],S,3)
   for y in (top,end):circ(dst,edge,y,3,G)
   if q<=0:continue
  b=dst.copy() if q<1 else dst
  panel(b,x,77,292,457,N,M);silver_lace(b,x+6,83,280,445)
  txt(b,x+146,111,('PHASE  /  L','PHASE  /  R')[side],18,S)
  for i in range(6):
   y=144+57*i
   box(b,x+19,y,254,49,B,M)
   for j in range(0,245,9):ln(b,[x+23+j,y+4,x+23+j,y+10],M)
   if dead:ln(b,[x+24,y+26,x+263,y+26],S,2)
   elif level:
    def wave(k):
     phase=k*(.014+.009*level)+f*(.09+.046*level)+i*.32+side*.23
     return round((10+2.7*level)*(.32*sin(phase*tau)+.68*(2*(phase%1)-1)))
    ln(b,[(x+24+k,y+26+wave(k)) for k in range(240)],W if i==f%6 else V,2)
   else:ln(b,[(x+24+k,y+26+int(min(21,14*load(f))*sin(k*.09+f*.19+i)*cos(k*.03+i+side))) for k in range(240)],V if i==f//6%6 else S)
   box(b,x+21,y+3,39,18,N);txt(b,x+40,y+12,'%03d'%((f*3+i*19+side)%360),13,G)
  for j in range(16):fx.rivet(b,x+26+j*16,506,5)
  if q<1:
   w=round(292*q)
   left=x if not side else x+292-w
   rect=(left,65,left+w,551)
   dst.paste(b.crop(rect),rect)
   lip=left if side else left+w-1
   ln(dst,[lip,77,lip,533],M,4)
   ln(dst,[lip,77,lip,533],S)
   for y in (86,360,524):fx.rivet(dst,lip,y,4)
def scope(b,f):
 level=sum(f>=h-3 for h in HITS)
 G=S if f>=2464 else V if level else '#f8b640'
 panel(b,124,564,1032,98,N,S)
 txt(b,208,603,'700–850 nm',19);txt(b,208,632,'28 LINES',16,G)
 for i in range(151):
  x=301+i*5;ln(b,[x,640,x,650 if i%10==0 else 644],S)
 if f>=2464:
  ln(b,[301,637,1051,637],S,2);txt(b,1101,611,'0.0',18,S)
  return
 for nm,w in zip(LINES,WEIGHTS):
  x=301+round((nm-700)*5)
  h=(9+round((7+w*8)*(.65+.35*sin(.66*f+nm))) if f<2367 else 5+min(59,round(load(f)*(7+w*8)*(.65+.35*sin(.66*f+nm)))))
  if level:
   phase=(nm*.73+f*(.09+.053*level))%1
   h=min(63,round((12+level*10+w*3)*(.25+.75*phase)))
  ln(b,[x,637,x,637-h],S if w<3 else V if w<5 else W,1 if w<3 else 4)
 t=301+(f*13)%750;ln(b,[t,572,t,640],G,2)
 txt(b,1101,611,f'{700+(t-301)/5:.1f}',18)

import cv2 as cv
HITS=(2386,2408,2430,2452)
def load(f):
 if f<2367:return 1
 if f>=2464:return .18+.15*exp(-(f-2464)/5)
 k=sum(f>=h-3 for h in HITS)
 return .42 if not k else .42+k*.20+.28*exp(-abs(f-HITS[k-1])/4)

# A travelling hinge carries seven independent leaves. Tangent and curvature
# are expressed in its local frame. The final centreline is exactly R278.
@cache(36)
def leaf(i,j):
 return column(i).crop((0,j*63,64,j*63+63))
def fold(b,f):
 for i in range(18):
  u=i-8.5; a=u*tau/18
  t=ease((f-2246)/34)
  bend=ease((f-2263)/17)
  # Collapse first, then sweep down the port and starboard arcs.
  sweep=ease((f-2258)/22)
  X,Y=polar(a-pi/2,278)
  x=round((640+66*u)*(1-sweep)+X*sweep+copysign(48*sin(pi*sweep)*abs(u)/9,u))
  y=round(394+(Y-394)*t-65*sin(pi*t)*cos(a))
  heights=[round(63-57*ease((f-2246-j*1.2-abs(u)*.13)/10)) for j in range(7)]
  w=round(64-35*sin(pi*sqrt(sweep))+29*bend);h=sum(heights)
  z=I.new('RGB',(w,h));v=0
  for j,hh in enumerate(heights):
   z.paste(leaf(i,j).resize((w,hh),I.Resampling.BILINEAR),(0,v))
   if hh<52:
    ln(z,[0,v,w,v],S);ln(z,[0,v+hh-1,w,v+hh-1],K)
    if hh<16:
     for k in range(5):box(z,6+k*6,v+1,3,hh-2,M if k!=j%5 else '#b49061')
   v+=hh
  if bend:
   yy,xx=np.mgrid[-h//2-6:h//2+7,-w//2-6:w//2+7].astype('f')
   r=278/bend
   mx=np.arctan2(xx,r-yy)*r+w/2
   my=r-np.hypot(xx,r-yy)+h/2
   z=I.fromarray(cv.remap(np.asarray(z.convert('RGBA')),mx,my,cv.INTER_LINEAR))
  else:z=z.convert('RGBA')
  if sweep:z=z.rotate(-degrees(a)*sweep,expand=True,resample=I.Resampling.BICUBIC)
  b.paste(z,(x-z.width//2,y-z.height//2),z)
  hot=2278+(i*5)//18
  if f>=2273:
   xx,yy=polar(a,25,x,y)
   box(b,xx-13,yy-10,27,21,N,G if hot<=f<=hot+3 else S)
   txt(b,xx,yy,f'{i+1:02}',16,W)
  if hot<=f<=hot+3:
   circ(b,x,y,13,G);circ(b,x,y,10,W)
   ln(b,[polar(a+pi/2,20,x,y),polar(a-pi/2,20,x,y)],G,3)
  elif f>=2278:circ(b,x,y,10,N,G,2)
  fx.rivet(b,x,y,8 if f>=2273 else 5)

@cache(None)
def ring():
 b=I.new('RGBA',sky.size);fold(b,2287);return b
def sectors(b,f):
 if f<2287:fold(b,f)
 else:b.paste(ring(),(0,0),ring())

# Cubic engraving paths in a 240 x 180 plate. Blank cheek and profile.
def curve(*p):
 a=np.asarray(p,float).reshape(-1,2);out=[]
 for i in range(0,len(a)-3,3):
  A,B0,C,D0=a[i:i+4]
  for t in np.linspace(0,1,17):
   out.append(tuple((1-t)**3*A+3*t*(1-t)**2*B0+3*t*t*(1-t)*C+t**3*D0))
 return out
@cache(None)
def engraving():
 import xml.etree.ElementTree as ET
 arc=dict(center=[640,359],radius=104,start=301,end=334,width=2)
 path=ET.fromstring(dial.vectors([(dial.at(2312),dict(shortArc=arc,darkPurple='#644584'))])[0])[0]
 b=I.new('RGBA',(960,720));d=ID.Draw(b)
 def art(c,w,*p,fill=None):
  pts=[(round(x*4),round(y*4)) for x,y in curve(*p)]
  if fill:d.polygon(pts,fill)
  d.line(pts,c,round(w*4),joint='curve')
 purple='#ba8aff';mid='#8860bf';deep='#604482';ink='#282042'
 # swept rear locks / back of the neck / shoulder
 art(purple,1.8,87,58,78,88,83,108,46,130,57,130,65,128,71,124,65,134,53,137,50,146,62,140,65,150,86,133,81,143,69,148,66,154,80,153,95,143,102,139,89,150,83,157,83,165,112,179,154,176,178,161,177,147,151,145,139,133,136,129,137,123,139,119,152,120,157,118,157,111,160,109,157,107,160,105,159,102,163,101,161,99,165,98,170,96,167,93,163,88,161,84,162,79,169,86,172,82,175,78,166,76,176,55,161,45,167,34,168,19,166,13,157,22,146,23,138,33,129,30,116,30,106,34,98,23,90,21,85,13,83,28,81,40,87,58,fill=ink)
 for j in range(10):
  art(mid if j%3 else purple,.75,89+j*2,65,83+j*2,111,92+j*2,109,54+j*3,138+j*1.2)
 # chignon
 d.ellipse((54*4,42*4,94*4,83*4),ink,purple,6)
 for j in range(7):
  art(mid if j%2 else purple,.7,89,65,82-j,38+j*2,50+j*2,42+j,62+j*2,70-j,66+j,80-j,83,82-j,89,65)
 for j in range(5):
  art(mid,.85,87+j,20+j*3,88+j*2,32+j,88+j*2,43+j,94+j,52)
  art(mid,.85,164-j,19+j*2,161-j,33,162-j,40,158-j,44)
 # large bent forelock, wisps, face kept unmarked
 art(purple,1.25,131,34,146,0,102,-2,100,24,108,7,139,12,131,34,fill=mid)
 for j in range(8):
  art(purple if j%3==0 else mid,.85,133-j*2,35,100-j*2,49,123-j*3,110,133-j*2,104+j*2)
 for j in range(6):
  art(mid,.85,133+j,36,161+j*2,45,141+j*4,71,146+j*4,80-j)
 art(purple,1.2,132,37,129,55,145,65,137,81,150,73,154,66,153,57)
 art(purple,1.4,103,80,102,128,140,125,159,156,135,140,106,142,103,80,fill=ink)
 for j in range(5):art(mid,.9,91+j*3,161,95+j*3,140,119+j,137,129+j,166)
 art(purple,1.3,131,138,139,148,145,160,145,171)
 art(mid,1,136,136,150,146,150,157,158,168)
 r=float(path.get('d').split('A')[1].split(',')[0])
 d.arc(tuple(round(v*4) for v in (120-r,89-r,120+r,89+r)),211,244,path.get('stroke'),int(path.get('stroke-width'))*4)
 return b.resize((240,180),fx.L)

@cache(None)
def glass():
 z=fx.stock(224,224,[25,32,56],amp=2)
 for i in range(0,224,8):
  ln(z,[i,0,i,223],B);ln(z,[0,i,223,i],B)
 for r in (53,77,97,108):circ(z,112,112,r,None,'#374362')
 for i in range(96):
  a=i*tau/96;ln(z,[polar(a,98,112,112),polar(a,106 if i%4==0 else 101,112,112)],M)
 return z
def iris(b,f):
 p=ease((f-2366)/16)
 radius=round(65+45*ease((f-2260)/22)+27*p)
 # transparent lens
 z=I.blend(b.crop((528,248,752,472)),glass(),.87)
 mask=I.new('L',z.size);circ(mask,112,112,min(111,radius),255)
 b.paste(z,(528,248),mask)
 for i in range(8):
  a=i*pi/4+.24*(110-radius)/45
  def strip(k):
   return [polar(a+t*.785+.18*t*(1-t),radius+(138-radius)*t+k*sin(t*pi)) for t in np.linspace(0,1,31)]
  pts=strip(0)+[polar(a+.785-t*.785,138) for t in np.linspace(0,1,22)]+list(reversed([polar(a-pi/4+t*.785+.18*t*(1-t),radius+(138-radius)*t) for t in np.linspace(0,1,31)]))
  # blade bounded by two swept edges and concentric lips
  pts+= [polar(a-pi/4+t*.785,radius) for t in np.linspace(0,1,22)]
  ID.Draw(b).polygon(pts,'#414d69' if i%2 else '#384462')
  for j in range(1,6):ln(b,strip(-j*1.9),M)
 for i in range(8):
  a=i*pi/4+.24*(110-radius)/45
  pts=[polar(a+t*.785+.18*t*(1-t),radius+(138-radius)*t) for t in np.linspace(0,1,31)]
  ln(b,pts,N,4);ln(b,pts,S)
 for r,c,w in [(radius,K,4),(radius,S,1),(138,N,4),(140,W,2),(142,M,2),(146,S,2),(148,N,1)]:
  circ(b,640,360,r,None,c,w)
 for j in range(120):
  a=j*tau/120;ln(b,[polar(a,141),polar(a,146 if j%5==0 else 143)],G if j%5==0 else S)
 for sx in (-1,1):
  for sy in (-1,1):
   x=640+sx*77;y=360+sy*71
   ln(b,[(x-sx*15,y),(x,y),(x,y-sy*15)],S)
 if 2312<=f<=2323:
  assert dial.at(f)['kind']=='inner-arc'
  pic=engraving();b.paste(pic,(520,270),pic)
  for i in range(14):
   y=291+(i*31+f*13)%143
   for x in range(593+i%5,687,6):box(b,x,y,2,1,'#8659b6')
 else:
  txt(b,640,355,'18',66);txt(b,640,412,'[ VACANT ]',16,S)
 if 2284<=f<=2347:
  x=round(393+181*ease((f-2284)/15)-92*ease((f-2299)/12)-65*ease((f-2324)/23))
  y=round(265+38*ease((f-2284)/15)+68*ease((f-2299)/12)+116*ease((f-2324)/23))
  if 553<=x<=577 and y<=313:
   m=I.new('L',(54,38));circ(m,x-548,y-285,8,255)
   tag=b.crop((548,285,602,323));txt(tag,27,19,'Ar…',22,V);b.paste(tag,(548,285),m)
  fx.cursor(b,x,y)
@cache(None)
def latch():
 z=fx.metal(30,18,123);box(z,0,0,30,18,None,K,2)
 for i in range(5):ln(z,[5+i*3,3,5+i*3,14],G if i%2 else '#896132')
 fx.rivet(z,23,9,5);return z
def locks(b,w=286,h=286,p=0):
 for i in range(4):
  a=i*pi/2;r=(h if i%2 else w)/2
  if p:
   ln(b,[polar(a,135),polar(a,r)],N,13);ln(b,[polar(a,135),polar(a,r)],S,6);ln(b,[polar(a,135),polar(a,r)],M,3)
  x,y=polar(a,r)
  z=latch().rotate(-90*i,expand=True)
  b.paste(z,(x-z.width//2,y-z.height//2))
def radar(f):
 b=radial.copy();instrument(b,f)
 if f>=2260:
  under=b.copy()
  a=-pi/2+tau*1.85*(1-ease((f-2260)/106))
  for u in [a,pi-a]:arm(b,u,251,147)
  iris(b,f);locks(b)
  if f<2273:b=I.blend(under,b,ease((f-2259)/14))
 sectors(b,f)
 if f<2256:bank(b,f)
 if f>=2283:
  # slide the tray up after the last lock pulse
  q=ease((f-2283)/13)
  tray=b.copy();scope(tray,f)
  b.paste(tray.crop((110,551,1176,674)),(110,551+round(123*(1-q))))
 return b


@cache(None)
def ticket():
 b=fx.stock(720,320,[41,51,77],amp=3.2)
 silver_lace(b,6,6,708,308)
 for x in (19,701):
  for y in range(28,298,14):circ(b,x,y,4,K,S)
 for y in (54,142,273):b.paste(fx.steel(648,5),(36,y))
 txt(b,132,33,'FORM_FILTER',18,S);txt(b,355,33,'[ 18 ]',24,W);txt(b,567,33,'OUTPUT REGISTER',17,S)
 panel(b,46,68,628,63,K,M);txt(b,153,100,'OUT_LIMIT:',24);txt(b,600,100,'TOK',24,S)
 for x in (39,680):
  for y in (32,289):fx.rivet(b,x,y,6)
 return b
@cache(64)
def flap(s,hot):
 b=fx.stock(85,100,[236,230,217] if hot else [26,32,52],amp=2.6)
 txt(b,42,49,s,79,N if hot else W)
 box(b,0,50,85,2,K);box(b,0,52,85,1,S)
 for x in (1,78):box(b,x,44,6,13,M,K)
 return b
def register(f):
 G=V
 b=ticket().copy()
 n=round(1000000*(1-(1-min(1,(f-2367)/18))**2))
 for i,ch in enumerate(f'{n:09,}'):
  x=255+i*29
  box(b,x,76,27,48,B,M)
  if ch.isdigit() and f<2385:
   t=round(46*((f*0.37+i*.13)%1)*(1-ease((f-2381)/4)))
   wheel=I.new('RGB',(25,92),B);txt(wheel,12,23,ch,32);txt(wheel,12,69,str((int(ch)+1)%10),32)
   b.paste(wheel.crop((0,t,25,t+46)),(x+1,77))
  else:txt(b,x+13,100,ch,32)
  ln(b,[x,100,x+26,100],N)
 k=sum(f>=h for h in HITS)
 pre=next((f-h+3 for h in HITS if -3<=f-h<0),None)
 attempt=k+int(pre is not None)
 age=f-HITS[k-1] if k else -1
 if attempt and f<2464:
  t=min(1,(min(f,2457)-HITS[attempt-1]+3)/14)
  for y in (69,128):
   x=49+round(620*t)
   ln(b,[49,y,671,y],'#5d488c',2)
   ln(b,[max(49,x-94),y,x,y],G,3)
   ln(b,[max(49,x-26),y,x,y],W,2)
 for j,s in enumerate('0MATCH'):
  x=62+j*94+(41 if j else 0)
  box(b,x-3,155,91,108,K,M)
  if not j and pre is not None:
   z=flap('??1'[pre],False).copy()
   ghost=flap('0?1'[pre],False)
   z=I.blend(z,ghost.transform(z.size,I.Transform.AFFINE,(1,0,0,0,1,17),fillcolor=N),.24)
   b.paste(z,(x,159));continue
  if not k:
   b.paste(flap('-',False),(x,159));continue
  if not j and k==4 and f<2464:
   # Hold the upper 55 percent exposed. Vibrate only the moving assembly.
   box(b,x,159,85,100,N,M)
   h=55 if f>=2458 else round(100-45*ease((age+1)/6))
   yy=159+h
   tile=flap('1',False).copy()
   box(tile,0,0,85,100,'#453371',V)
   txt(tile,42,49,'1',86,'#fff9ec')
   b.paste(tile.crop((0,0,85,h)),(x,159))
   b.paste(fx.steel(85,7),(x,yy))
   for i,c in enumerate(('#704bae','#9469e7',V,'#f7faff')):
    ln(b,[x+6,yy-4+i,x+78,yy-4+i],c)
   for xx in (x+4,x+80):fx.rivet(b,xx,yy+3,5)
   if f>=2458:
    tile=b.crop((x,159,x+85,259))
    b.paste(tile.transform(tile.size,I.Transform.AFFINE,(1,0,0,0,1,(-1)**f*1.5),I.Resampling.BICUBIC,fillcolor=N),(x,159))
   continue
  val=flap(s,j==0 and f<2464)
  b.paste(val,(x,159))
  if j and age<5:
   old=flap(s if k>1 else '-',False)
   b.paste(old.crop((0,50,85,100)),(x,209))
   t=(age+1)/6;h=round(50*abs(cos(pi*t)))
   if h:
    piece=old.crop((0,0,85,50)) if t<.5 else val.crop((0,50,85,100))
    b.paste(I.blend(piece.resize((85,h)),I.new('RGB',(85,h),M),.55*sin(t*pi)),(x,209-h if t<.5 else 209))
   box(b,x,206,85,5,K);box(b,x,207,85,1,S)
 cold=f>=2464
 state=('ARMING','PASS 01 // 0_HIT','PASS 02 // DEEP_SCAN','PASS 03 // OVERDRIVE','PASS 04 // FINAL_TRY')[k]
 box(b,55,280,247,26,M if cold else N,S if cold else V)
 txt(b,178,293,'EXHAUSTED' if cold else state,17,W)
 for j in range(4):
  x=323+j*48
  box(b,x,288,39,11,M if cold else V if j<k else K,S if cold else M)
  if j<k and not cold:ln(b,[x+4,290,x+34,290],W)
 txt(b,599,293,f'{k:02} / 04',16,S if cold else W)
 if 2385<=f<2458:
  for i in range(1+k):
   y=9+((f*(13+k*4)+i*37)%124)
   for x in (28,674):
    ln(b,[x,y,x+18,y],V,2);ln(b,[x,y,x+9,y],W)
   ln(b,[49,72+(y%53),670,72+(y%53)],'#8676be')
 if f in (*HITS,2464):
  ln(b,[38,149,680,149],'#effaff',3)
 return b
def ear(b,x,s,dy):
 z=I.new('RGBA',(260,168));d=ID.Draw(z)
 def draw(c,w,*p,fill=None):
  pts=[(round(4*(15+s*a if s>0 else 50+s*a)),round(4*(4+y))) for a,y in curve(*p)]
  if fill:d.polygon(pts,fill)
  d.line(pts,c,w,joint='curve')
 draw(W,8,-10,36,-8,22,-5,0,0,0,6,0,35,18,43,36,fill=N)
 draw(S,5,-5,36,-4,25,-2,12,2,7,11,10,22,21,28,35,fill=B)
 for j in range(10):
  draw(W if j%3==0 else S,3,-4+j*3,33,-2+j*3,26,1+j*2,18+j,2+j*1.7,11+j*1.45)
 z=z.resize((65,42),fx.L).crop((0,5,65,42))
 b.paste(z,(x-(15 if s>0 else 50),286-dy),z)
 b.putpixel((x,286-dy),(244,240,233))
def impact(f):
 return sum(a*{0:1,1:-.46,2:.22,3:-.09}.get(f-h,0) for a,h in zip((3,3.5,4,4,5),(*HITS,2464)))
gy,gx=np.mgrid[-360:360,-640:640]
shade=I.fromarray((255*np.minimum(1,((gx/640)**2+(gy/360)**2)*.63)).astype('uint8'))
def last(f):
 p=ease((f-2366)/16);u=ease((f-2464)/10)
 tick=min(f,2457) if f<2464 else 2464
 b=radial.copy();instrument(b,tick);sectors(b,tick);scope(b,tick)
 if p<1:
  arm(b,-pi/2,251,147);iris(b,f)
 pressure=sum(ease((f-h+3)/6) for h in HITS)/4
 b=I.blend(b,sky,.45*p)
 if pressure:
  b.paste(K,(0,0,1280,720),shade.point(lambda v:round(v*.4*pressure*(1-u))))
 for j in range(18):
  a=tau*j/18+.012*sin(tick*.36)
  ln(b,[polar(a,241),polar(a,253)],S,2)
 z=register(f)
 if p<1:
  w=round(286+434*p);h=round(286+34*p)
  x=640-w//2;y=360-h//2
  m=I.new('L',(w,h));r=round(143*(1-p))
  ID.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,255)
  face=z.crop((360-w//2,160-h//2,360-w//2+w,160-h//2+h))
  ID.Draw(face).rounded_rectangle((0,0,w-1,h-1),r,outline=W,width=2)
  locks(b,286+(w+24-286)*p,286+(h+24-286)*p,p)
  b.paste(face,(x,y),m.point(lambda v:round(v*ease((p-.08)/.72))))
  return b
 scale=1+sum(a*ease((f-h+3)/3) for a,h in zip((0,.04,.04,.05),HITS))*(1-u)
 w=round(720*scale);h=round(320*scale)
 x=640-w//2;y=360-h//2+round(86*u)
 shift=impact(f);y+=floor(shift)
 if 2385<=f<2458 and f not in HITS:
  x+=(-1)**f*(1+int(f>=2430))
 if f==2486:assert (x,y,w,h)==(280,286,720,320)
 if f>=2475:
  for xx,s in ((500,1),(780,-1)):ear(b,xx,s,round(2+25*ease((f-2475)/11)))
 if f<2386:
  retract=round(62*ease((f-2382)/4))
  locks(b,w+24-retract,h+24-retract,1)
 fx.drop(b,x,y,w,h);box(b,x+4,y+4,w,h,K)
 z=z.resize((w,h),fx.L);box(z,0,0,w,h,None,W,2)
 if shift%1:z=I.fromarray(cv.warpAffine(np.asarray(z),np.float32([[1,0,0],[0,1,shift%1]]),(w,h),borderMode=cv.BORDER_REPLICATE))
 b.paste(z,(x,y))
 return b
keys=[2045,2056,2064,2098,2110,2126,2317,2386,2451,2461,2464,2486]

def count(a):
 return np.array([cv.countNonZero(cv.inRange(a,c,c)) for c in [(0,0,0),(225,68,92)]])
lum=np.arange(256,dtype='f')/255
lum=np.where(lum<=.04045,lum/12.92,((lum+.055)/1.055)**2.4)
lut=[lum*w for w in (.2126,.7152,.0722)]
data={'source':[],'decoded':[]}
prev={}
def measure(a,f,mode):
 g=cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255)))/9216
 y=sum(cv.LUT(c,l) for c,l in zip(cv.split(a),lut))
 v=cv.countNonZero(cv.compare(cv.absdiff(y,prev.get(mode,y)),.1,cv.CMP_GE))/9216
 prev[mode]=y
 data[mode].append((f,g,v,*count(a)))
def run():
 counts=np.zeros(2,dtype=np.int64)
 song=P.parent/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={2045*1470}:end_sample={2487*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-crf','10','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart',str(D/'75.mp4')]
 with sp.Popen(cmd,stdin=sp.PIPE) as proc, (D/'frames.csv').open('w',newline='',encoding='utf-8-sig') as out:
  tab=csv.writer(out);tab.writerow(['F','local','shot','sample_in','sample_out_exclusive','beat','key','glimpse','jam','ears'])
  for f in range(2045,2487):
   b=opening(f) if f<2247 else radar(f) if f<2367 else last(f)
   chrome(b,2457 if 2458<=f<=2463 else f)
   arr=np.array(fx.clean(b))
   cv.max(arr,(16,23,45,0),dst=arr)
   measure(arr,f,'source')
   if f==2458:still=arr.copy()
   if 2459<=f<=2463:
    diff=cv.absdiff(still,arr);diff[345:480,292:410]=0
    assert not diff.any()
   counts+=count(arr)
   b=I.fromarray(arr)
   shot='II-2a' if f<2127 else 'II-2b'
   key=''
   if f in keys:
    key=f'keys/{shot}/F{f}.png';(D/key).parent.mkdir(exist_ok=True,parents=True);b.save(D/key)
    print(f,flush=True)
   tab.writerow([f,f-2045,shot,f*1470,(f+1)*1470,(f-2127)//120+1,key,int(2312<=f<=2323),int(2458<=f<=2463),int(f>=2475)])
   proc.stdin.write(b.tobytes())
 if proc.returncode:raise RuntimeError(proc.returncode)
 print('source black/red',counts,flush=True)
 decoded=np.zeros_like(counts)
 with sp.Popen(['ffmpeg','-v','error','-i',str(D/'75.mp4'),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as pipe:
  for f in range(2045,2487):
   a=np.frombuffer(pipe.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3)
   measure(a,f,'decoded');decoded+=count(a)
  assert not pipe.stdout.read(1)
 with (D/'metrics.csv').open('w',newline='') as file:
  wr=csv.writer(file);wr.writerow(['mode','F','gold_pct','delta_Y_ge_0.1_pct','black','red'])
  for mode,rows in data.items():
   for row in rows:wr.writerow([mode,*row])
   for group in (rows[:82],rows[82:]):
    a=np.array(group);print(mode,group[0][0],a[:,1].mean(),a[:,1].max(),a[:,2].max(),a[a[:,2].argmax(),0])
   print('30f max',np.convolve(np.array(rows)[:,2]>=25,np.ones(30),'valid').max())
 print('decoded black/red',decoded)
 assert not pipe.returncode and not counts.any() and not decoded.any()
if __name__=='__main__':run()


