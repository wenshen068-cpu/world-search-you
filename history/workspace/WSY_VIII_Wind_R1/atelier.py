"""Wind • independent Act VIII print and animation tools, 1280 x 720 at 30."""
from prepare import out,c,v,m,sys,os,csv,json,Path,sp
sys.path.insert(0,str(m/'lib'));sys.path.insert(0,str(c/'WSY_VI_Climax_R2/src'))
import press as ps
from press import *
from functools import lru_cache
from PIL import Image
rng=random.Random
SRC=out/'src'
paper='#f7edd7';cream='#fff3cd';milk='#fffaed';dark='#222039';wood='#80452f';brown='#64362b';gold='#d28a32';foil='#ffce68';plum='#592769';iris='#9954cc';inkb='#374866';mint='#99c4b6';sea='#234458';leaf='#34736b';fern='#588367';sea2='#153647';sky='#78bcbc';clay='#c3593e';rose='#e58557';peach='#ffc18a';wheat='#e8bd78'
def brass(x,y,w,h):return grad(x,y,x+w,y+h,wood,gold,cream,foil,'#ae5a28',foil,'#ce7634',wood)
def circlepath(x,y,r,ry=None):
 p=sk.Path();p.addOval(rect(x-r,y-(ry or r),2*r,2*(ry or r)));return p
def bez(x,y,*d):
 p=sk.Path();p.moveTo(x,y)
 for i in range(0,len(d),6):p.cubicTo(*d[i:i+6])
 return p
def bolt(x,y,s=5):
 dot(x,y,s,brass(x-s,y-s,2*s,s),dark,1.1);line(x-s*.53,y+s*.44,x+s*.53,y-s*.44,brown,1)
def hatch(x,y,u,h,step,col,w=1):
 p=sk.Path()
 for i in range(0,int(u+h)+1,step):
  p.moveTo(x+i-h,y+h);p.lineTo(x+i,y)
 path(p,None,col,w)
def track(s,x,y,h,col=dark,font='m',mx=1100):
 if not s:return
 _,bb=typepath(s,font,0);word(s,x,y,min(mx,h*bb.width()/bb.height()),h,col,font)
def lozenge(x,y,w,h,cut=9):
 return [(x+cut,y),(x+w-cut,y),(x+w,y+cut),(x+w,y+h-cut),(x+w-cut,y+h),(x+cut,y+h),(x,y+h-cut),(x,y+cut)]
def label(x,y,w,h,main=dark):
 poly(lozenge(x-w/2+3,y-h/2+4,w,h),a(N,.33))
 poly(lozenge(x-w/2,y-h/2,w,h),main,dark,2)
 poly(lozenge(x-w/2+4,y-h/2+4,w-8,h-8,6),None,foil,1)
 for j in (-1,1):bolt(x+j*(w/2-14),y,3)
@contextmanager
def group(alpha):
 if alpha>=1:
  with tr():yield
 else:
  ps.b.saveLayer(None,sk.Paint(Alphaf=sat(alpha)))
  try:yield
  finally:ps.b.restore()
@lru_cache(14)
def asset(name):
 f=(SRC/(str(name)+'.png')) if isinstance(name,int) else Path(name)
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy(f.read_bytes()))
def layer(w,h,func,scale=1.5):
 old=ps.b;surf=sk.Surface(int(w*scale),int(h*scale));ps.b=surf.getCanvas();ps.b.clear(0);ps.b.scale(scale,scale)
 try:func()
 finally:ps.b=old
 return surf.makeImageSnapshot()
def frameskin(f,key,lab,opacity=1):
 with group(opacity):
  box(0,0,1280,45,N);box(0,42,1280,3,brass(0,0,1280,3));box(18,8,126,26,'#e6d6c2');track('VIII / '+key,81,21,14,dark,'m',117)
  track(lab,231,21,14,milk,'m',154)
  for i in range(70):
   active=i<=round((f-7013)/1259*69)
   box(365+8*i,12 if i%5==0 else 16,5,18 if i%5==0 else 11,(mint if i%5 else foil) if active else '#4c5268')
  xx=367+(f-7013)/1259*552
  poly([(xx-4,6),(xx,2),(xx+4,6),(xx,10)],foil)
  s=f//30
  track(f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',1102,21,15,milk,'m',282)
  pic(asset(v/'98/bar.png'),0,674)
  box(145,681,232,28,W);track('[ '+lab+' ]',261,694,16,dark,'m',216)
  t=s-180;box(1039,682,207,28,N);track(f'12.15 00:{t//60:02}:{t%60:02}',1143,695,18,W,'m',196)
def corners(f):
 for s in [-1,1]:
  with tr(640,360,0,s,1):
   line(618,-294,618,293,a(dark,.51),.85)
   for y in range(-280,284,8):line(617,y,617-(11 if y%40==0 else 4),y,a(dark,.34),.85)
   for y in [-295,293]:
    line(577,y,619,y,dark,1.3);star(618,y,7)
   y=-278+556*(f-7013)/1260
   poly([(609,y),(601,y-4),(601,y+4)],gold)
words=list(csv.reader((v/'96/lyrics.csv').open(encoding='utf-8-sig')))[1:]
def sung(f):
 l=[i for i in words if int(i[6])<=f<=int(i[7])]
 return ' '.join(i[3] for i in l)
def lyric(f):
 st=sung(f)
 if not st:return
 if 7350<=f<=7419:
  pref="You're the only"; main=st[len(pref):].strip().upper()
  h=37;sp=4+14*q(f,7350,7376)
  _,bb=typepath(main,'b',sp);w=min(763,h*bb.width()/bb.height());left=640-(w+207)/2
  label(640,89,w+265,68);track(pref,left+96,87,18,paper,'m',184);line(left+10,105,left+188,105,foil,1)
  for dy,color in [(3,wood),(0,cream)]:word(main,left+211+w*.5,87+dy,w,h,color,'b',space=sp)
 else:
  per=16.0;w=per*len(st);x=640-w*.5
  label(640,84,round(w+74),50)
  tail=st.split(' ')[-1];tw=len(tail)*per
  box(x+w-tw-4,70,tw+8,28,foil,None,1,3)
  for i,s in enumerate(st):
   if s!=' ':
    p,bb=typepath(s,'m',0)
    with tr(x+i*per+8,91,0,.133):
     with tr(-bb.centerX(),0):path(p,dark if i>=len(st)-len(tail) else milk)
def windline(f,x,y,w,rise,s=1,col=milk):
 for j in range(2):
  p=sk.Path()
  for k in range(60):
   t=k/59;xx=x+t*w;yy=y+t*rise+sin(t*6+f*.053+j*.45)*15*s+5*j
   if k==0:p.moveTo(xx,yy)
   else:p.lineTo(xx,yy)
  path(p,None,a(col,.52 if j==0 else .28),1.2*s)
def mote(f,n=19):
 for j in range(n):
  x=(j*283+f*(.44+j%4*.29))%1430-60;y=117+(j*131+29*sin(j+f*.033))%480
  r=1+sin(.05*f+j*13)
  if j%6==0:star(x,y,1+2.7*r,cream)
  else:dot(x,y,r,a(milk,.77))
def printFrame(n,fn,mag=1):
 surf=sk.Surface(int(1280*mag),int(720*mag));ps.b=surf.getCanvas();ps.b.scale(mag,mag);ps.b.clear(rgb(paper));fn(n)
 assert ps.b.getSaveCount()==1
 ar=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
 if mag!=1:ar=cv.resize(ar,(1280,720),interpolation=cv.INTER_AREA)
 raw=cv.cvtColor(ar,cv.COLOR_RGBA2RGB);cv.add(raw,grain(),dst=raw,dtype=cv.CV_8U)
 return raw
@lru_cache(1)
def grain():
 return (stock()*.76).astype('int16')

