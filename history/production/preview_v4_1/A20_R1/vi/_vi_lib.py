from pathlib import Path
import sys,os,subprocess as sp,csv,json
from math import *
from functools import lru_cache
import numpy as np,cv2 as cv
from PIL import Image as I,ImageDraw as ID,ImageFilter
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parents[2]/'93'

P=D.parents[1]
import _vi_finish as fx
M=json.loads((D/'shots_manifest_prod.json').read_text('utf8'))
shots=[s for s in M['shots'] if s['segment']=='VI']
assert len(shots)==9 and sum(s['frames'] for s in shots)==900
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
def art(n):return I.open(D/('cache/'+n+'.png')).convert('RGBA')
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

ANGLE_TILT_E2=-11.5
X=[400,560,720,880];Y=386
K='#141928';J='#475471';F='#8993ae';C='#366c68';Q='#dfac4b';PAPER='#efece6'
def txt(b,x,y,s,n=30,c=W): 
 if s:fx.text(b,x,y,s,n,c,False)
def ruler(b,x,y,w,c=F):
 ln(b,[x,y,x+w,y],c)
 for j in range(0,w,6):ln(b,[x+j,y,x+j,y+(11 if j%60==0 else 7 if j%12==0 else 3)],c)
def casing(b,x,y,w,h,label='',bright=False):
 box(b,x+6,y+8,w,h,'#b5afa8' if bright else K)
 box(b,x,y,w,h,PAPER if bright else N,N if bright else F,2)
 box(b,x+5,y+5,w-10,h-10,None,T if bright else J)
 if label:
  put(b,silver(w-4,32),x+2,y+2);txt(b,x+15,y+18,label,21,N);controls(b,x+w-71,y+9)
 for u in [x+12,x+w-13]:fx.rivet(b,u,y+h-12,4)
def corner(b,x,y,w,h,s,c):
 for i,u in [(x,1),(x+w,-1)]:
  for j,v in [(y,1),(y+h,-1)]:ln(b,[(i+u*s,j),(i,j),(i,j+v*s)],c,3)
def gear(b,x,y,r,a):
 p=[polar(x,y,r-(j%4<2)*6,a+360*j/64) for j in range(64)]
 poly(b,p,F,N,2)
 for k,c in [(8,N),(10,J),(13,K)]:dot(b,x,y,r-k,c)
 for j in range(6):ln(b,[(x,y),polar(x,y,r-11,a+60*j)],F,5)
 dot(b,x,y,10,G,N,2);fx.rivet(b,x,y)
@lru_cache(None)
def board(light=False):
 b=old.copy() if light else fx.stock(1280,720,[33,39,61],14,1.25)
 c='#e0ded7' if light else '#343b56'
 for x in range(0,1280,40):ln(b,[x,0,x,720],c)
 for y in range(0,720,40):ln(b,[0,y,1280,y],c)
 for x in [22,1241]:
  for y in range(81,611,12):box(b,x,y,16 if y%60==21 else 8,2,T if light else J)
 corner(b,47,65,1186,549,36,S if light else F)
 for x in (67,1213):
  for y in (85,595):dot(b,x,y,5,None,S);ln(b,[x-9,y,x+9,y],S);ln(b,[x,y-9,x,y+9],S)
 if not light:
  for x in [115,1165]:
   for r in range(53,213,9):
    ID.Draw(b).arc((x-r,340-r,x+r,340+r),0,360,'#37405b')
   for i in range(80):ln(b,[polar(x,340,166,4.5*i),polar(x,340,181 if i%4 else 198,4.5*i)],J)
  for y in [102,581]:
   ruler(b,148,y,984,J)
   for x in [128,1152]:fx.rivet(b,x,y)
  for j in range(9):
   ln(b,[(152+i,548+9*sin(i*.023+j*.32)+5*cos(i*.045)) for i in range(978)],J)
 return b
def clock(f):
 s=(23*3600+57*60+f//30)%86400
 return f'{s//3600:02}:{s//60%60:02}:{s%60:02}'
def chrome(b,f,name,light=False):
 b.paste(bar,(0,674));box(b,145,681,232,28,W);tx(b,261,695,'[ '+name+' ]',21)
 s=f//30;box(b,1039,682,207,28,N);tx(b,1143,696,('12.14 ' if f<5400 else '12.15 ')+clock(f),24,W)
 box(b,0,0,1280,39,PAPER if light else N);ln(b,[0,38,1280,38],F,2)
 txt(b,33,19,'06 / '+name,23,N if light else W)
 tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B if light else W)
 for i in range(51):box(b,395+i*9,14,5,10,C if i<=(f-5321)/18 else F)
def slots(b,f,light=False):
 for j,x in enumerate(X):
  lock=j%2 and (4910<=f<4972 or f>=5299)
  c=(U if lock else S) if light else (G if lock else F)
  for i in range(1+2*bool(lock)):
   a=x-66+i;v=Y-79+i;w=132-2*i;h=158-2*i
   if lock and not light:box(b,a,v,w,h,None,W if 4956<=f<=4959 else c)
   else:
    for p in [(a,v,a+w,v),(a,v+h,a+w,v+h),(a,v,a,v+h),(a+w,v,a+w,v+h)]:dash(b,*p,c)
  corner(b,x-66,Y-79,132,158,13,c)
  if 4881<=f<4910 and f%16<8:box(b,x-1,Y-23,2,46,F)
@lru_cache(None)
def glyph(ch):
 z=I.new('RGBA',(272,424))
 paths={'L':[[(10,3),(10,94),(61,94)]],'V':[[(8,4),(32,97),(57,4)]],'D':[[(10,94),(10,9),(38,9),(56,25),(56,78),(40,94),(5,94)]],
 'P':[[(10,100),(10,9),(42,9),(56,23),(56,43),(43,55),(10,55)]],
 'O':[[(21,9),(43,9),(56,23),(56,80),(43,94),(21,94),(9,80),(9,23),(21,9),(27,9)]],
 'E':[[ (v[0]*.59,v[1]*.57) for v in part] for part in [json.loads((D/'w4.json').read_text())['E'][:4],json.loads((D/'w4.json').read_text())['E'][5:]]]}
 for j,c in [(3,U),(0,W)]:
  for path in paths[ch]:ln(z,[(4*(x+j),4*(y+j)) for x,y in path],c,56)
 return z.resize((68,106),L)

parts=json.loads((D/'parts/map.json').read_text())
@lru_cache(None)
def group(which):
 layers={'finger':['left_cuff','index'],'cradle':['right_cuff_R37','cradle'],'sleeper':['behind_leg','tail_under','curl','ear_far_V','ear_near_V','nose_V','folded_V'],'paw':['loose','heart_toes','front_V'],'over':['fingertips']}
 a=I.new('RGBA',(1774,887))
 for n in layers[which]:
  x,y,*_=parts[n];a.alpha_composite(I.open(D/'parts'/(n+'.png')).convert('RGBA'),(x,y))
 x,y,u,v=a.getbbox()
 return a.crop((x,y,u,v)),x-727,y-454
def printpart(b,name,x,y,s,dx=0,dy=0,rot=0,trim=0):
 z,u,v=group(name)
 if trim:
  z=z.crop((0,0,trim,z.height))
  a=np.asarray(z).copy();yy,xx=np.mgrid[:z.height,:z.width]
  a[:,:,3]*=(xx<trim-65)|(((xx-trim+65)/64)**2+((yy-86)/54)**2<1)
  z=I.fromarray(a)
 if rot:
  z=z.crop((0,0,z.width,413))
 w,h=round(z.width*s),round(z.height*s)
 if not rot:
  x0=round(x+dx+u*s);y0=round(y+dy+v*s)
  if y0>=b.height or y0+h<0:return
  b.alpha_composite(z.resize((w,h),L),(x0,y0))
 else:
  c=cos(radians(rot))*s;d=sin(radians(rot))*s
  mat=np.array([[c,-d,x+dx+c*u-d*v],[d,c,y+dy+d*u+c*v]])
  b.alpha_composite(I.fromarray(cv.warpAffine(np.asarray(z),mat,b.size,flags=cv.INTER_CUBIC)))
def curve(p,n=40):
 a,b,c,d=np.array(p,float)
 return [tuple(np.rint(a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3).astype(int)) for t in np.linspace(0,1,n)]
@lru_cache(None)
def foreleg():
 # The lower 112 source rows retain the original heart, pads and fur. The
 # proximal contour continues across a curved overlap rather than a butt joint.
 z,dx,dy=group('paw');b=I.new('RGBA',(350,540));ink='#153678'
 left=curve([(75,439),(94,349),(144,206),(156,-4)],160)
 right=curve([(144,439),(187,346),(259,131),(272,-4)],160)
 poly(b,left+right[::-1],'#f5f3ee')
 for t in range(7,95,4):
  pts=[]
  for i in range(161):
   r=i/160;v=431-int(436*r)
   ids=[min(p,key=lambda a:abs(a[1]-v))[0] for p in (left,right)]
   a=int(ids[0]+(ids[1]-ids[0])*t/100+sin(r*17+t*.12)*2)
   if (i+t)%29<22 and (t<28 or t>68 or i%58<12):pts.append((a,v))
   elif pts:
    ln(b,pts,'#a3acbf' if t%3 else '#879abb');pts=[]
 ln(b,left,ink,2);ln(b,right,ink,2)
 # Cut inside the fur at variable heights, retaining a continuous outer silhouette.
 a=np.array(z);yy,xx=np.mgrid[:z.height,:z.width]
 a[:,:,3]*=yy>=np.rint(35+2*np.sin(xx*.25)+2*np.cos(xx*.36))
 b.alpha_composite(I.fromarray(a),(99+dx,539+dy))
 for x in [75,144]:
  ln(b,[(x+(6 if x==75 else 12),413),(x+2,433),(x,439)],ink,2)
 for j in range(10):
  u=82+j*6
  ln(b,curve([(u,437-(j*11)%17),(u+2,420),(u+4,416),(u+9,405-j%3*10)]),'#8497bd')
 return b
@lru_cache(24)
def zoomarm(k):
 z=foreleg()
 return z.resize((round(350*k),round(540*k)),L)
def imprint(b,x,y,k):
 z=zoomarm(k)
 b.alpha_composite(z,(round(x-99*k),y-z.height+1))
def approach(b,f):
 t=prog(f,5776,5798);k=1140/1774+(1.48-1140/1774)*t
 b=I.blend(b,I.new('RGB',b.size,PAPER),min(1,t*2))
 x=640;y=380;left=round(95-170*t);bottom=round(570+275*t)
 top=round(79-180*t)
 box(b,left,top,1280-2*left,bottom-top,PAPER,N,3)
 if f<=5792:
  for j,l in enumerate('TRANSFORMING'):
   u=round(160+82*j+1110*prog(f,5776,5792));h=round(22*sin(j*1.65+(f-5741)*.18))
   poly(b,[(u,185+h),(u+82,185-h),(u+82,297-h),(u,297+h)],J if j%2 else U)
   tx(b,u+41,240,l,90,W)
 a=I.new('RGBA',b.size)
 v=prog(f,5778,5797);dx=round(156*v);dy=-round(548*v)
 hand=prog(f,5776,5790)
 printpart(a,'finger',x,y,k,14-round(105*hand),round(404*hand))
 printpart(a,'cradle',x,y,k,dx,dy)
 if f>=5780:
  arm=I.new('RGBA',b.size)
  imprint(arm,x,y,k)
  # The shoulder starts inside the curled body. Its top stays hidden until
  # the sleeping cat and supporting hand pass beyond the gate.
  cut=max(0,round(y+dy-152*k))
  arm.paste((0,0,0,0),(0,0,1280,cut))
  a.alpha_composite(arm)
 printpart(a,'sleeper',x,y,k,dx,dy)
 if f<=5784:printpart(a,'paw',x,y,k)
 printpart(a,'over',x,y,k,dx,dy)
 r=(max(0,left+2),max(0,top+2),min(1280,1278-left),min(720,bottom))
 put(b,a.crop(r),r[0],r[1])
 if bottom<720:rail(b,left-1,bottom,1282-2*left,13)
 dot(b,x+round(69+45*t),y+round(37+18*t),round(4+t),N)
 return b
def limbs(b):
 # Coordinates are in the same plate as the curled sleeper. Render at 4x
 # to preserve tapered cuff and fingertip contours through the first pull.
 arm=I.open(D/'arms.png').convert('RGBA').resize((290,146),L)
 b.alpha_composite(arm,(320,170))
def kitty(b):
 for n in ['sleeper','paw']:printpart(b,n,460,280,476/1774)
 # Match only the original two fingertips in front of the cat to the palm.
 tip=I.new('RGBA',b.size)
 printpart(tip,'over',460,280,476/1774)
 t=np.array(tip);v=t[:,:,0].astype(float)/255
 t[:,:,:3]=np.uint8(np.array([25,21,39])+v[:,:,None]*[230,198,145])
 b.alpha_composite(I.fromarray(t))
 dot(b,481,290,2,N)

@lru_cache(None)
def egg():
 z=I.open(D/'../74/cache/plate2x.png').convert('RGBA').resize((278,130),L)
 # Register the fine scratch to the painted face of the II-1 fruit.
 mark=I.open(D/'../74/cache/hook.png').convert('RGBA').crop((582,694,610,713)).resize((19,13),L)
 z.alpha_composite(mark,(201,42))
 return z
def spoon(b,x,y,u,v,r,h):
 dx,dy=u-x,v-y;length=hypot(dx,dy);nx=-dy/length;ny=dx/length
 def pos(a,d):return (round(x+dx*a+nx*d),round(y+dy*a+ny*d))
 for w,c in [(21,N),(17,J),(11,F),(8,B),(3,W)]:ln(b,[pos(.04,0),pos(1,0)],c,w)
 for j in range(7,41):
  t=j/43
  ln(b,[pos(t,-8),pos(t+.012,-4)],N if j%3 else W)
 for j in range(4):ln(b,[pos(.882+j*.012,-8),pos(.882+j*.012,8)],T,2)
 dot(b,u,v,11,B,N,2);dot(b,u,v,5,PAPER,N,2)
 oval(b,x+2,y+3,r,h,U);oval(b,x,y,r,h,F,N,3)
 for j in range(4,h-1,3):
  ID.Draw(b).arc((x-r+j*2,y-h+j,x+r-j*2,y+h-j),7,172,B)
  ID.Draw(b).arc((x-r+j*2,y-h+j,x+r-j*2,y+h-j),208,325,W)
 for j in range(-6,8):ln(b,[x+j*4,y-3,x+j*4-6,y+2],J)
def planter(b,a):
 x=920+a
 for j in range(7):
  r=radians(194+j*23);u,v=polar(x,340,86,194+j*23)
  for w,c in [(6,N),(4,C),(1,G)]:ln(b,[x,340,u,v],c,w)
  def pos(t,k):
   q=45*t-12;h=20*max(0,sin(t*pi))**.72*k
   return (round(u+q*cos(r)-h*sin(r)),round(v+q*sin(r)+h*cos(r)))
  ts=np.linspace(0,1,25)
  poly(b,[pos(t,1) for t in ts]+[pos(t,-1) for t in ts[::-1]],C,N,2)
  for k in range(-4,5):ln(b,[pos(t,k/5) for t in ts[1:-1]],G if k in (-3,-2,0) else B)
 z=I.new('RGBA',(180,98))
 poly(z,[(23,10),(157,10),(140,92),(40,92)],'#af7365',N,3)
 for i in range(30,157,3):ln(z,[i,17,90+(i-90)*.76,88],B if i>107 else '#e7bfa6')
 for j in [30,36,71,78]:ln(z,[22+j*.21,j,158-j*.21,j],N if j%2 else W,2)
 box(z,16,5,148,18,A,N,3);oval(z,90,6,72,5,N);ln(z,[25,13,155,13],T,2)
 for i in range(5):poly(z,[(48+i*21,54),(55+i*21,42),(62+i*21,54),(55+i*21,66)],B,W)
 put(b,z.resize((205,116),L),x-102,326)

keys=[[5321,5326,5338,5355,5360,5375],[5384,5400,5410,5455,5474,5476],[5489,5504,5521,5535,5560,5589],[5595,5622,5633,5645,5661,5681],[5683,5722,5760,5776,5784,5797],[5799,5822,5836,5848,5879,5890],[5891,5929,5966,5968,5973,5981],[5997,6018,6044,6069,6083,6095],[6102,6136,6146,6168,6214,6220]]
lines=[l.split(']',1)[1].replace(' can stop',' [can/can’t] stop') for l in (D/'v27.lrc').read_text('utf8').splitlines() if '[02:57.350]'<=l<'[03:27.141]' and l.split(']')[-1] and l.startswith('[0')]
cues=[[5321],[5395,5405,5420],[5432,5446,5452,5458],[5484,5490,5496,5509,5522,5535,5548],[5597,5607,5622],[5635,5648,5655,5661],[5685,5691,5710,5723,5735,5748],[5800,5810,5824,5836,5850,5862,5876],[5890,5904,5916,5930,5942,5956],[5968],[6009,6018,6032,6044,6058,6070,6084],[6098,6104,6111,6124,6137,6150,6163,6176,6189],[6227,6242,6256,6262,6279,6288,6293,6306,6313]]
ends=[5369,5431,5479,5583,5634,5683,5797,5889,5966,5986,6093,6205,6331]
def lineat(f):return next((i for i,c in enumerate(cues) if c[0]<=f<=ends[i]),None)
def phrase(f):
 j=lineat(f)
 if j is None:return ''
 return ' '.join(('...' if '[' in w else w) for w,a in zip(lines[j].split(),cues[j]) if a<=f)
def loglyrics():
 assert len(lines)==len(cues)
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['line','word','estimated_in','to_next_or_tail','line_last','note'])
  for l,c,e in zip(lines,cues,ends):
   assert len(l.split())==len(c),(l,c)
   for a,z,t in zip(c,c[1:]+[e+1],l.split()):
    if a<=6242:w.writerow([l,t,a,z-1,6334 if a>=6227 else e,{5321:'5321 / 5332 / 5344 / 5355',5723:'D09 omit',5458:'graphic F5455; star-only exit from F5476',6227:'91 Each',6242:'91 one + landing'}.get(a,'mix estimate')])
def clock_layer(f):return 'inherited' if f==5321 else 'removing' if 5777<=f<=5787 else 'bar' if 5321<f<=5364 or 5480<=f<=5776 or f>=6008 else 'flip' if 5394<=f<=5418 else 'hidden'
def pose(f):return 1+(f>=5390)+(f>=5393)+(f>=5396)
def words(b,f,y=616,x=640,n=30):
 t=phrase(f)
 if not t:return
 j=lineat(f);a=max(k for k in cues[j] if k<=f)
 width=round(len(t)*.6*n)+40
 h=n+14
 box(b,x-width//2+3,y-h//2+4,width,h,J)
 box(b,x-width//2,y-h//2,width,h,N,G,1)
 tx(b,x,y,t,n,W)
 u=x+width//2
 ln(b,[u-10,y+h//2-3,u-10-len(t.split()[-1])*.6*n*prog(f,a-1,a+3),y+h//2-3],G,3)
def stroke(b,p,c=N,w=2,dashed=True):
 if not dashed:ln(b,p,c,w);return
 d=0
 for (x,y),(u,v) in zip(p,p[1:]):
  r=hypot(u-x,v-y)
  for k in range(ceil(d),ceil(d+r)):
   if k%17<10:
    ln(b,[(round(x+(u-x)*(i-d)/r),round(y+(v-y)*(i-d)/r)) for i in (k,k+1)],c,w)
  d+=r
def cross(b,x,y,c=U):
 for a in range(0,360,90):ln(b,[polar(x,y,6,a),polar(x,y,24,a)],c,2)
 dot(b,x,y,13,None,c)
up=I.open(D/'F5320.png').convert('RGB')
root=P/'art_fill_v4_1'
def love(f):
 b=up.copy()
 if f==5321:
  chrome(b,f,"INPUT",True);return b
 chrome(b,f,'INPUT',True)
 b.paste(up.crop((210,367,269,459)),(273,367))
 box(b,962,126,147,46,PAPER);tx(b,1034,150,f'T-{5400-f:03} F',22,B)
 for j,x in enumerate(X):
  t=prog(tick(f,5322),5322+j*5,5330+j*5) if j%2==0 else 0
  h=round(106*max(.06,abs(1-2*t)))
  z=glyph(('DOPE' if t<.5 else 'LOVE')[j]).copy()
  a=np.array(z);a[:,:,:3]=np.where((a[:,:,0:1]>150),[25,30,48],[169,150,191]);z=I.fromarray(a)
  put(b,z.resize((68,h),L),x-34,Y-h//2)
  if j%2==0:
   for u in (x-62,x+54):fx.rivet(b,u,Y,4)
   if 0<t<1:ln(b,[x-54,Y,x+49,Y],J,2)
 tx(b,264,340,'"',49,U);tx(b,973,340,'"',49,U)
 if f>=5343:tx(b,1010,seq(f,5343,320,5349,392,5352,386),'?',76,U)
 for i,start in enumerate([5332,5344,5355]):
  if f>=start:
   x=552+60*i;ln(b,[x-36,225,x-12,225],U,4);tx(b,x+6,225,'o',44,U)
 if f<5359:
  box(b,194,523,266,36,C);tx(b,327,541,'GROUNDING: 0_HITS',22,W)
 y=531+6*(f>=5359)
 box(b,843,536,196,48,N);put(b,silver(196,46),843,y);box(b,843,y,196,46,None,N,2)
 tx(b,914,y+23,'ENTER',32);ln(b,[(1016,y+13),(1016,y+27),(979,y+27)],N,2)
 poly(b,[(977,y+27),(990,y+19),(990,y+35)],N)
 t=prog(f,5340,5353)
 if f<5365:arrow(b,round(306+688*t),round(386+134*t+34*prog(f,5358,5361)),round(-22+22*t))
 else:
  t=prog(f,5364,5381);w=round(28+612*t);h=round(1+359*t)
  box(b,640-w,360-h,2*w,2*h,K)
  corner(b,640-w,360-h,2*w,2*h,25,G)
  if 5368<=f<=5372:tx(b,640,360,'LOVE?',42,W)
 return b
@lru_cache(None)
def actor(k,star=False):
 if star:
  z=I.new('RGBA',(1516,1037))
  z.alpha_composite(I.open(P/f'art_batch01_v4_1/NAI_0006_K4_run01/v001/K{k}_star.png').convert('RGBA'),[(522,237),(528,227),(519,215),(512,208)][k-1])
 else:z=I.open(root/f'repair_R1_3_43/0006_K{k}_RGBA.png').convert('RGBA')
 return z.resize((979,670),L)
@lru_cache(None)
def dial(k):return I.open(D/f'dial{k}.png').convert('RGBA').resize((1280,720),L)
flight=I.open(D/'../76/flight.png').convert('RGBA')
pad=I.open(D/'pad.png').convert('RGBA')
cat0=I.open(root/'repair_R1_3_37/CAT_T send_violet_R37.png').convert('RGB')
def cap(b,x,y,w):
 put(b,flight.resize((w,w),L),x-w/2,y-w*.44)
def leg(b,x,y,w,h):
 box(b,x-w//2,y-h,w,h,'#ae7969',N,3)
 for i in range(6,w-4,5):
  ln(b,[(x-w//2+i+sin(k*.042+i)*2,y-k) for k in range(4,h-3,4)],'#795351' if i%2 else '#dfada0')
 for v in [y-h+4,y-28]:
  rail(b,x-w//2-4,v,w+8,20);fx.rivet(b,x,v+10)
 box(b,x-w//2,y-10,w,10,N)
@lru_cache(48)
def cat(w):
 return cat0.resize((w,round(w/2)),L)
def oldtouch(f):
 b=board(True).copy();chrome(b,f,'ALIGN',True)
 if f<=5681:
  windows(b,1-prog(f,5594,5616))
  x=seq(f,5594,640,5609,405,5617,405,5632,640,5636,640,5657,572);y=seq(f,5594,380,5611,202,5617,202,5632,380)
  if f>=5610:
   d=round(28*prog(f,5610,5616))
   for u in [-42+d,1276-d]:
    box(b,u,314,46,76,Q,N,2);fx.rivet(b,u+23,346,8)
   ln(b,[d+3,378,x,y+53],'#cba974')
  cross(b,640,380);arrow(b,x,y)
  words(b,f,93);return b
 if f>=5777:
  b=approach(b,f)
  if f<=5797:words(b,f,626)
  arrow(b,572,380)
  return b
 if f<5712:
  windows(b,prog(f,5682,5701));casing(b,425,231,430,268,'',True)
  if f<5692:leg(b,640,424,70,148)
  elif f<5702:put(b,egg(),501,308)
  else:cap(b,640,390,155)
 else:
  y=seq(f,5712,290,5721,307,5745,373,5752,380)
  bottom=450+round(120*prog(f,5720,5752))
  box(b,95,79,1090,bottom-79,PAPER,N,3)
  if f>=5748:
   for j,l in enumerate('TRANSFORMING'):
    x=round(160+82*j-1100*(1-prog(f,5747,5755)))
    h=round(22*sin(j*1.65+(f-5741)*.18))
    poly(b,[(x,185+h),(x+82,185-h),(x+82,297-h),(x,297+h)],J if j%2 else U)
    tx(b,x+41,240,l,90,W)
  z=cat(1140);dy=y-292
  m=np.asarray(z);mask=np.uint8((np.max(abs(m.astype('i')-[239,236,230]),axis=2)>13)*255)
  contours,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
  cv.drawContours(mask,[c for c in contours if cv.contourArea(c)>60],-1,255,-1)
  v=max(0,bottom-dy)
  if v:b.paste(z.crop((0,0,1010,v)),(173,dy),I.fromarray(mask[:v,:1010]))
  rail(b,94,bottom,1092,13)
  dot(b,709,y+37,4,N)
 cross(b,640,380);words(b,f,93 if f<=5683 else 626)
 arrow(b,574 if 5756<=f<=5761 else 572,380,0)
 return b
@lru_cache(None)
def cabin(k,t):
 b=paper(103,80);box(b,0,0,103,80,None,K,2);put(b,silver(97,15),3,3);tx(b,49,10,['PRN','MOV','CHK','RET'][k],13)
 for x in [9,94]:fx.rivet(b,x,10,4)
 box(b,3,19,97,57,B,K);box(b,7,22,89,50,'#777785',N)
 for i in range(11):ln(b,[9+i*8,23,9+i*8,70],S)
 for x in [19,81]:
  dot(b,x,50,15,N);dot(b,x,50,12,T,B)
  for i in range(6):ln(b,[polar(x,50,4,60*i+t*15),polar(x,50,12,60*i+t*15)],N,2)
  fx.rivet(b,x,50,4)
 box(b,0,39,103,13,W,N)
 for x in range(4+t*2,100,9):box(b,x,42,4,6,S)
 if k==0:
  box(b,32,25,39,12,N);put(b,silver(31,11),36,23+t*2);box(b,37,50,28,7+4*t,W,N)
  for i in range(t+1):ln(b,[41,52+4*i,60,52+4*i],U)
 if k==1:
  x=27+13*t;rail(b,23,23,58,9);ln(b,[x,28,x,39],K,5);box(b,x-12,36,25,18,H,N,2);fx.rivet(b,x,42)
 if k==2:
  x=38+t*7;ln(b,[x,45,x+21,66],N,6);dot(b,x,45,15,G,K,3);dot(b,x-5,41,4,W);ln(b,[x-6,46,x,50,x+7,40],N,2)
 if k==3:
  d=3*t;ln(b,[64,31,64,59,31+d,59],N,9);ln(b,[64,31,64,59,31+d,59],W,5);poly(b,[(22+d,59),(37+d,50),(37+d,68)],G,K)
 return b
M97=D.parent/'97'
steel='#a2aec1';blue='#413654';plum='#4d385f';chalk='#d6d1c8'
def riv(b,x,y,r=6):
 for dr,c in [(1,K),(0,S),(-1,steel),(-2,J),(-3,W)]:dot(b,x,y,r+dr,c)
 ln(b,[x-r*.45,y+r*.45,x+r*.45,y-r*.45],N,2)
def dialring(b,x,y,r,phase=0,c=steel):
 for i in range(72):
  a=phase+i*5
  ln(b,[polar(x,y,r,a),polar(x,y,r-(10 if i%6==0 else 5 if i%2==0 else 3),a)],c,2 if i%6==0 else 1)
def machined(b,x,y,w,h,vertical=False):
 box(b,x+4,y+5,w,h,'#100f21')
 z=silver(h,w).transpose(I.Transpose.ROTATE_90) if vertical else silver(w,h)
 put(b,z,x,y)
 box(b,x,y,w,h,None,K,2);box(b,x+2,y+2,w-4,h-4,None,'#dfd8ce')
 box(b,x+5,y+5,w-10,h-10,None,J)
def race(b,y):
 machined(b,37,y,1206,49)
 box(b,46,y+8,1188,29,K)
 for x in range(48,1231,12):
  poly(b,[(x,y+9),(x+1,y+18),(x+8,y+18),(x+9,y+9)],steel)
  ln(b,[x+1,y+10,x+1,y+17],W)
  poly(b,[(x,y+35),(x+1,y+27),(x+8,y+27),(x+9,y+35)],J)
  ln(b,[x+1,y+27,x+7,y+27],F)
 ln(b,[48,y+22,1231,y+22],F)
 for x in range(61,1220,72):riv(b,x,y+43,4)
def knurl(b,x,y,w,h):
 box(b,x,y,w,h,K,F,1)
 for j in range(4,h-3,5):
  ln(b,[x+3,y+j,x+w-4,y+j],J)
  ln(b,[x+3,y+j+1,x+w-4,y+j+1],S)
@lru_cache(None)
def back():
 b=I.new('RGBA',(1280,720))
 for y in (22,646):
  race(b,y)
  box(b,486,y-3,308,54,K,B,3)
  box(b,497,y+2,286,44,None,F)
  for j in (506,773):riv(b,j,y+24)
 for x in (21,1220):
  machined(b,x,93,38,536,True)
  knurl(b,x+8,109,22,504)
  for yy in range(120,620,72):riv(b,x+19,yy)
 for x in (98,1182):
  for y in (134,578):
   for r,c in [(59,K),(54,F),(51,N),(45,blue),(41,K),(24,J),(19,N),(9,W)]:dot(b,x,y,r,c)
   dialring(b,x,y,49,0)
   for a in range(0,360,60):riv(b,*polar(x,y,32,a),4)
   riv(b,x,y,8)
 for x in range(185,1110,22):
  ln(b,[x,74,x,82 if x%2 else 80],F)
  ln(b,[x,633,x,641],F)
 for i in [128,1152]:
  for y in [216,488]:machined(b,i-84,y,168,21)
 return b
@lru_cache(4)
def deck(t):
 yy,xx=np.ogrid[:720,:1280]
 # Two engraved line screens; the second is pitched 5.2 degrees.
 k=(xx%9<4).astype(float)+((xx+yy*tan(radians(5.2))-t*2)%9<4)
 a=np.uint8([23,27,45]+k[...,None]*[8,9,14])
 if 5<=t<=12:
  d=np.abs(xx-576)+np.abs(yy-360)*.14
  a+=np.uint8((np.abs(d-(t-4)*86)<57)[:,:,None]*[17,28,36])
 b=I.fromarray(a)
 put(b,back(),0,0)
 return b
@lru_cache(None)
def jaw(right):
 a=I.open(M97/'claw.png').convert('RGBA').resize((151,252),L)
 return a.transpose(I.Transpose.FLIP_LEFT_RIGHT) if right else a
@lru_cache(None)
def sheet():
 z=I.open(M97/'print.png').convert('RGB')
 for i,c in [(0,N),(2,T),(4,N),(11,S)]:box(z,i,i,920-2*i,520-2*i,None,c,2 if i==0 else 1)
 for x in (25,894):
  for y in (27,492):
   dot(z,x,y,10,None,J);ln(z,[x-14,y,x+14,y],J);ln(z,[x,y-14,x,y+14],J)
  for y in range(60,461,5):ln(z,[x-4,y,x+(7 if y%25==0 else 0),y],F)
 for x in range(51,872,9):
  for y,d in [(15,1),(504,-1)]:ln(z,[x,y,x,y+d*(7 if x%45==6 else 3)],J)
 return z
def cable(b,x,y,u,v,release):
 # Cord on glass is initially taut. The released end recoils into the drum.
 q=1-release
 points=[]
 for t in np.linspace(0,q,54):
  points.append((round(x+(u-x)*t),round(y+(v-y)*t+sin(t*pi)*release*170+release*8*sin(t*24))))
 for c,w in [(N,7),('#803e28',5),('#f9b742',3),('#ffeabd',1)]:ln(b,points,c,w)
 for j in range(4,len(points)-2,6):
  tx,ty=points[j];ln(b,[tx-2,ty-2,tx+1,ty+2],A,1)
 if q<1:dot(b,*points[-1],5,Q,N,2)
def oldspring(b,f):
 t=prog(f,6111,6129)
 p=[(245,495),(207,201),(1023,131),(1061,425),(245,495)]
 q=prog(f,6156,6173)
 
 if f<=6156:
  # A dry frame rolls outward along both sides from the old stroke's endpoint.
  for path in [(p[2],p[3],p[4]),(p[2],p[1],p[0])]:
   for k,(a,z) in enumerate(zip(path,path[1:])):
    u=min(1,max(0,t*2-k))
    if not u:continue
    pt=tuple(round(i+(j-i)*u) for i,j in zip(a,z))
    ln(b,[a,pt],'#aa6632',5)
    for j in range(15):
     v=(j+.32)/15
     x,y=[round(i+(q-i)*v) for i,q in zip(a,pt)]
     ln(b,[x-2,y+1,x+4,y-2],'#db995c')
  for a in p[:4]:
   if t>.95:dot(b,*a,5,'#b56d32')
 if 6128<=f<=6156:
  x=seq(f,6128,5,6136,208,6141,217,6143,232,6146,217,6149,232,6151,217,6156,-60)
  rail(b,-98,477,x+98,27)
  box(b,-96,477,x+92,8,Q,N)
  for i in range(-3,x-12,7):ln(b,[i,483,i,479],N)
  poly(b,[(x-43,445),(x,471),(x+13,506),(x-43,525)],Q,N,3)
  dot(b,x-22,489,14,N);fx.rivet(b,x-22,489,8)
  for i in range(4):ln(b,[x-39+i*6,460+i*3,x-39+i*6,468+i*3],N,2)
 if f>=6157:
  u=prog(f,6186,6201);v=prog(f,6201,6219)
  for j,x in enumerate([360,920]):
   points=[]
   for i in range(361):
    a=radians(i);co,si=cos(a),sin(a);r=max(abs(co),abs(si))
    dx,dy=co/r,si/r
    X0=640+204*(2*j-1+dx)+19*dy;Y0=313-17.5*(2*j-1+dx)+147*dy
    px=(1-q)*X0+q*(x+176*(dx*(1-v)+co*v))
    py=(1-q)*Y0+q*((318+dy*145+max(0,dy)*46*u)*(1-v)+(194+si*34)*v)
    points.append((round(px),round(py)))
   stroke(b,points,N,2,j)
   if 6160<=f<=6185:
    box(b,x-157,286,314,52,N);tx(b,x,312,['CASTOR // TWIN_A','POLLUX // 0xNULL'][j],28,W)
  if 6160<=f<=6186:
   for i in range(21):
    x=round(738+19*i+prog(f,6160,6186)*129)
    if i>=(f-6160)*.73:ln(b,[x,617-x*.5,x+14,610-x*.5],F,2)
