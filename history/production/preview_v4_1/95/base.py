from pathlib import Path
import sys,os,subprocess as sp,csv,json
from math import *
from functools import lru_cache
import numpy as np,cv2 as cv
from PIL import Image as I,ImageDraw as ID,ImageFilter
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
os.chdir(D)
P=D.parents[1]
import finish_v4_1 as fx
M=json.loads(Path('shots_manifest_prod.json').read_text('utf8'))
shots=[s for s in M['shots'] if s['segment']in ('IX-1','IX-2')]
assert len(shots)==9 and sum(s['frames'] for s in shots)==584
song=D/'song.mp3'
N='#191e30';W='#f6f2ea';G='#8bcabc';H='#dfc8ff';V='#9b51e0';U='#664383';S='#726d70';B='#364157';T='#c3b8a7';A='#974838';L=fx.L
def prog(f,a,z):
 t=min(1,max(0,(f-a)/(z-a)));return t*t*(3-2*t)
def seq(f,*args):return round(np.interp(f,args[::2],args[1::2]))
def tick(f,a=0):return a+int(floor((f-a)*.4)*2.5+.5)
def box(b,x,y,w,h,c=None,o=None,k=1):ID.Draw(b).rectangle((x,y,x+w-1,y+h-1),c,o,k)
def ln(b,p,c=N,w=1):ID.Draw(b).line(p,c,w,joint='curve')
def poly(b,p,c,o=None,k=1):ID.Draw(b).polygon(p,c,o,k)
def oval(b,x,y,r,h,c=None,o=None,k=1):ID.Draw(b).ellipse((x-r,y-h,x+r,y+h),c,o,k)
def dot(b,x,y,r,c=None,o=None,k=1):oval(b,x,y,r,r,c,o,k)
def tx(b,x,y,t,s=16,c=N):fx.text(b,x,y,str(t),s,c)
def put(b,a,x,y):b.paste(a,(round(x),round(y)),a if a.mode=='RGBA' else None)
def polar(x,y,r,a):return round(x+r*cos(radians(a))),round(y+r*sin(radians(a)))
def dash(b,x,y,z,v,c=T):
 n=ceil(hypot(z-x,v-y)/12)
 for i in range(n):ln(b,[(x+(z-x)*t/n,y+(v-y)*t/n) for t in (i,i+.52)],c)
@lru_cache(32)
def art(n):return I.open('cache/'+n+'.png').convert('RGBA')
@lru_cache(40)
def silver(w,h):
 a=fx.steel(w,h);return I.fromarray(np.uint8(np.clip(np.asarray(a)*[.83,.94,1.04]+[0,4,10],0,255)))
def rail(b,x,y,w,h=16,gold=True):
 put(b,(silver if gold else fx.steel)(w,h),x,y);box(b,x,y,w,h,None,N)
 for i in range(8,w-6,5):ln(b,[x+i,y+1,x+i,y+(h*.72 if (i-8)%25==0 else h*.32)])
def paper(w,h):return stock.crop((0,0,w,h))
stock=fx.stock(1280,720,[243,238,228],39,3.6)
old=fx.stock(1280,720,[239,236,230],84,2.7)
fx.G=G
desk=I.blend(fx.paper,stock,.34)
def panel(b,x,y,w,h,title=''):
 fx.drop(b,x,y,w,h);box(b,x+4,y+4,w,h,N);put(b,fx.raised_card(paper(w,h)),x,y)
 box(b,x,y,w,h,None,N,2)
 if title:
  box(b,x+2,y+2,w-4,31,N);fx.text(b,x+14,y+16,title,17,W,False)
  controls(b,x+w-70,y+8)
bar=np.array(fx.bar)
bm=cv.inRange(cv.cvtColor(bar,cv.COLOR_RGB2HSV),(15,80,126),(33,255,255))>0
bar[bm]=np.uint8(np.clip(bar[bm,0:1].astype('f')*[.53,.81,.78],0,255))
bar=I.fromarray(bar)
def dialface(b,x,y,r,t,lab='',gold=True):
 for dr,c in [(0,N),(2,A),(5,H),(7,A),(10,N),(12,W),(14,'#ece3d0')]:dot(b,x,y,r-dr,c)
 for i in range(61):
  a=148+4.4*i;ln(b,[polar(x,y,r-16,a),polar(x,y,r-(27 if i%5==0 else 20),a)],U if i>=48 else N,2 if i%5==0 else 1)
 for i in range(0,61,10):
  if r>=92:tx(b,*polar(x,y,r-40,148+4.4*i),i,14)
 for j in range(8):
  dr=r-11+j;ID.Draw(b).arc((x-dr,y-dr,x+dr,y+dr),200,245,H if j<4 else W)
 a=148+t*264
 poly(b,[polar(x,y,r-17,a),polar(x,y,5,a+90),polar(x,y,16,a+180),polar(x,y,5,a-90)],U,N)
 dot(b,x,y,9,G,N,2);fx.rivet(b,x,y)
 if lab:tx(b,x,y+r*.47,lab,16)
def arrow(b,x,y,a=0,size=1,wag=0):
 pts=[(0,0),(-18,36),(-6,31),(-6+wag,54),(6+wag,54),(6,31),(18,36)]
 def draw(d,s):
  u=radians(a);p=[(round((68+size*(i*cos(u)-j*sin(u)))*s),round((68+size*(i*sin(u)+j*cos(u)))*s)) for i,j in pts]
  d.polygon([(i+3*s,j+3*s) for i,j in p],(25,21,40,90));d.polygon(p,'#fffefa');d.line(p+[p[0]],N,3*s,joint='curve')
 fx.aa(b,round(x)-68,round(y)-68,136,136,draw)
def controls(b,x,y):
 for i in range(3):
  k=x+21*i;put(b,silver(17,16),k,y)
  if i==0:ln(b,[k+4,y+11,k+12,y+11],N,2)
  if i==1:box(b,k+4,y+4,9,8,None,N)
  if i==2:ln(b,[k+4,y+4,k+12,y+12]);ln(b,[k+12,y+4,k+4,y+12])
def pipe(b,p,w=12):
 for j,c in [(0,N),(3,'#7e4c4a'),(6,'#d38a73'),(9,'#fbd3bf')]:
  ln(b,p,c,max(1,w-j))
@lru_cache(1)
def darkroom():
 y,x=np.ogrid[:720,:1280]
 sh=np.clip(((x-803)/860)**2+((y-329)/534)**2,0,1)
 a=np.clip(np.asarray(old,dtype='f')+(4-26*sh)[:,:,None],0,255)
 z=I.fromarray(np.uint8(a))
 for i in [9,1256]:
  for j in range(18,700,29):ID.Draw(z).rounded_rectangle((i,j,i+12,j+16),3,fill='#aaa6a3')
 return z
import math
from PIL import Image,ImageDraw
def lock73(b,x,y,gap=0,flash=False):
 # Datum at top left of 160 x 75 body. Right leg captive throughout.
 T=fx.text;G='#f8b640';B='#914838';H='#fff3c9';d=ImageDraw.Draw(b)
 b.paste(fx.steel(138,26),(x+11,y-12))
 for i in (20,140):fx.rivet(b,x+i,y-5)
 for i in (46,114):d.ellipse((x+i-13,y-10,x+i+13,y+4),N,B,2)
 def bow(p,s):
  for width,col,off in [(22,N,2),(19,'#704321',1),(16,'#c08026',0),(12,G,-1),(6,'#ffe99b',-3),(2,'#fffde0',-4)]:
   pts=[(46+off,-gap)]
   for a in range(180,361,2):
    r=34-off
    pts.append((80+r*math.cos(math.radians(a)),-16-gap+r*math.sin(math.radians(a))))
   pts.append((114-off,4))
   p.line([(round(u*s),round((v+90)*s)) for u,v in pts],col,width*s,joint='curve')
  if gap>=9:p.line((37*s,(86-gap)*s,55*s,(86-gap)*s),B,3*s)
 fx.aa(b,x,y-90,160,96,bow)
 def path(a=0,dx=0,dy=0):
  return [(x+i+dx,y+j+dy) for i,j in [(9,a),(150,a),(159-a,9),(159-a,65),(150,74-a),(9,74-a),(a,65),(a,9)]]
 for dx,dy,c in [(4,7,'#766171'),(2,5,N),(1,4,B),(0,0,N)]:d.polygon(path(0,dx,dy),c)
 m=Image.new('L',(160,75))
 ImageDraw.Draw(m).polygon([(u-x,v-y) for u,v in path(2)],255)
 b.paste(fx.metal(160,75,92),(x,y),m)
 d.line(path(4)[-1:]+path(4)[:3],H,2)
 d.line(path(4)[2:7],B,2)
 for j in range(10,66,3):d.line((x+7,y+j,x+11,y+j),B)
 for i in (18,142):fx.rivet(b,x+i,y+16,5)
 d.ellipse((x+73,y+8,x+87,y+22),N,H)
 d.polygon([(x+78,y+17),(x+82,y+17),(x+86,y+29),(x+74,y+29)],N)
 d.rectangle((x+13,y+34,x+147,y+61),outline=H)
 d.rectangle((x+12,y+33,x+146,y+60),outline=B)
 T(b,x+81,y+48,'DO_NOT_EVICT',18,H)
 T(b,x+80,y+47,'DO_NOT_EVICT',18,N)
 if flash:d.polygon([(x+113,y+2),(x+151,y+1),(x+158,y+9),(x+144,y+5)],'white')




