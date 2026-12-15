"""WSY • Act V • The letterpress that holds its breath.
Standalone 30 fps A23 RGB overlay. Uses the same vector drawing grammar and
mono face as WSY_VI_Climax_R2/src/press.py (local copied primitives below).
All timing is absolute, with no interest in the order in which frames arrive.
"""
from pathlib import Path
from math import *
from functools import lru_cache as cache
from contextlib import contextmanager
import re, sys
import numpy as np
import cv2 as cv
AS=Path(__file__).resolve().parent
try:
 import skia as sk
except ImportError:
 sys.path.insert(0,str(AS))
 try: import skia as sk
 finally: sys.path.pop(0)
RANGES=[(4910,5112),(5314,5363)]

N='#151930'; B='#242c50'; K='#141928'; W='#f8f2e5'; P='#eee9df'; V='#9c68fc'; H='#d3baff'; U='#563087'; D='#39245f'; G='#ffb542'; L='#ffdf86'; R='#b46927'; A='#8596cc'; F='#c3cadb'; T='#65597d'; C='#66bdbd'
S='SEARCHING FOR'

def e(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def q(t,l,h):return e((t-l)/(h-l))
def sat(v):return min(1,max(0,v))
def mix(a,b,t):return a+(b-a)*t
def seq(f,*keys):
 for i in range(0,len(keys)-2,2):
  if f<keys[i+2]:return mix(keys[i+1],keys[i+3],q(f,keys[i],keys[i+2]))
 return keys[-1]
def pol(x,y,r,a):return (x+r*cos(radians(a)),y+r*sin(radians(a)))
def rgb(c):
 if isinstance(c,int):return c
 return 0xff000000|int(c[1:],16)
def a(c,t):return (rgb(c)&0xffffff)+(int(sat(t)*255)<<24)
def grad(x,y,u,v,*cols,stops=None):
 return sk.GradientShader.MakeLinear([(x,y),(u,v)],[rgb(c) for c in cols],stops)
def rad(x,y,r,*cols):
 return sk.GradientShader.MakeRadial((x,y),r,[rgb(c) for c in cols])
def paint(cl,w=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(cl,sk.Shader):p.setShader(cl)
 else:p.setColor(rgb(cl))
 if w:
  p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(sk.Paint.kRound_Join);p.setStrokeCap(sk.Paint.kRound_Cap)
 return p
@contextmanager
def tr(x=0,y=0,r=0,s=1,sy=None):
 b.save();b.translate(x,y)
 if r:b.rotate(r)
 if s!=1 or sy!=None:b.scale(s,s if sy is None else sy)
 try:yield
 finally:b.restore()
@contextmanager
def project(w,h,pts):
 b.save();mat=cv.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(pts));b.concat(sk.Matrix.MakeAll(*mat.flat))
 try:yield
 finally:b.restore()
def rect(x,y,w,h):return sk.Rect.MakeXYWH(x,y,w,h)
def clip(x,y,w,h):b.clipRect(rect(x,y,w,h),True)
def crop(path):b.clipPath(path,True)
def path(p,cl=None,o=None,w=1):
 if cl is not None:b.drawPath(p,paint(cl))
 if o is not None:b.drawPath(p,paint(o,w))
 return p
def polygon(ps,close=True):
 z=sk.Path();z.moveTo(*ps[0])
 for pt in ps[1:]:z.lineTo(*pt)
 if close:z.close()
 return z
def poly(ps,*args):return path(polygon(ps),*args)
def ln(ps,col=N,w=1):path(polygon(ps,False),None,col,w)
def line(x,y,x1,y1,col=N,w=1):b.drawLine(x,y,x1,y1,paint(col,w))
def box(x,y,u,v,cl=None,o=None,w=1,r=0):
 rec=rect(x,y,u,v)
 def go(p):
  if r:b.drawRoundRect(rec,r,r,p)
  else:b.drawRect(rec,p)
 if cl!=None:go(paint(cl))
 if o!=None:go(paint(o,w))
def oval(x,y,u,v,cl=None,o=None,w=1):
 rec=rect(x-u,y-v,u*2,v*2)
 if cl!=None:b.drawOval(rec,paint(cl))
 if o!=None:b.drawOval(rec,paint(o,w))
def dot(x,y,r,*args):oval(x,y,r,r,*args)
def arc(x,y,r,t,d,c,w=1,h=None):
 h=h or r;b.drawArc(rect(x-r,y-h,2*r,2*h),t,d,False,paint(c,w))
@cache(200)
def svg(st):
 pts=iter(re.findall('[MLQCZ]|-?[0-9.]+',st));p=sk.Path()
 for op in pts:
  if op=='Z':p.close();continue
  {'M':p.moveTo,'L':p.lineTo,'Q':p.quadTo,'C':p.cubicTo}[op](*[float(next(pts)) for i in range(dict(M=2,L=2,Q=4,C=6)[op])])
 return p
def draw(st,*args):return path(svg(st),*args)
@cache(None)
def face(font):
 name={'i':'impact.ttf','b':'ariblk.ttf','r':'rockeb.ttf','c':'consolab.ttf','m':'mono.ttf','d':'bahnschrift.ttf','g':'georgiab.ttf'}[font]
 ft=sk.Typeface.MakeFromData(sk.Data.MakeWithCopy(((AS if font=='m' else Path('./inputs/Windows/Fonts'))/name).read_bytes()))
 ff=sk.Font(ft,200);ff.setLinearMetrics(True);ff.setSubpixel(True)
 return ff
@cache(350)
def typepath(txt,font,space):
 f=face(font);ids=f.textToGlyphs(txt)
 p=sk.Path();x=0
 for i,wid in zip(ids,f.getWidths(ids)):
  char=f.getPath(i)
  if char is not None:p.addPath(char,x,0)
  x+=wid+space
 return p,p.computeTightBounds()
def ink(txt,x,y,w,h,font='i',space=0):
 p,bb=typepath(txt,font,space)
 sx,sy=w/bb.width(),h/bb.height()
 return sk.Path().addPath(p,sk.Matrix.MakeAll(sx,0,x-sx*bb.centerX(),0,sy,y-sy*bb.centerY(),0,0,1))
def word(txt,x,y,w,h,c=N,font='i',o=None,k=1,space=0):
 return path(ink(txt,x,y,w,h,font,space),c,o,k)
def tag(txt,x,y,h,c=N,font='m'):
 p,bb=typepath(txt,font,0);return word(txt,x,y,h*bb.width()/bb.height(),h,c,font)
def star(x,y,r,c=G):
 with tr(x,y,0,r):
  for t,k in [(1,R),(.94,c),(.68,L),(.32,W)]:
   poly([(0,-t),(.18*t,-.18*t),(.83*t,0),(.18*t,.18*t),(0,t),(-.18*t,.18*t),(-.83*t,0),(-.18*t,-.18*t)],k)
def cross(x,y,r=15,c=U):
 line(x-r,y,x+r,y,c,1.5);line(x,y-r,x,y+r,c,1.5);dot(x,y,r*.6,None,c)
def cursor(x,y,deg=0,s=1,down=False):
 with tr(x,y,deg,s):
  pts=[(0,0),(-18,36),(-6,31),(-6,54),(6,54),(6,31),(18,36)]
  with tr(3,4):poly(pts,a(K,.54),a(K,.54),4)
  if down:
   ln([(-7,43),(7,43)],G,4)
   for i in [-1,1]:line(i*17,35,i*11,46,G,2.8)
  poly(pts,'#fffefa',N,3)
  if down:box(-4.5,46,9,6,G)
def tick(x,y,r,n,rot,col,width=1,step=5,d=15):
 z=sk.Path()
 for i in range(n):
  ang=rot+i*360/n;z.moveTo(*pol(x,y,r,ang));z.lineTo(*pol(x,y,r-(d if i%step==0 else d*.37),ang))
 path(z,None,col,width)
def grid(dark=True,k=40,off=0):
 c=a(A,.16) if dark else a(N,.1)
 for x in range(-k,1281,k):line(x+off%k,0,x+off%k,720,c,.75)
 for y in range(0,721,k):line(0,y,1280,y,c,.75)
def dial(x,y,r,t=0,cl=G):
 for u,col,w in [(1,cl,1),(.97,cl,.6),(.89,cl,1.2),(.76,a(cl,.6),.75),(.745,a(cl,.5),.5)]:
  dot(x,y,r*u,None,col,w)
 tick(x,y,r*.969,180,t,cl,.9,5,r*.08)
 for i in range(12):
  z,v=pol(x,y,r*.89,i*30+t)
  if i%3:dot(z,v,2,cl)
  else:star(z,v,r*.047)
 for j in range(3):arc(x,y,r*1.014,t+j*120,44,cl,3.6)
def bolt(x,y,r):
 dot(x,y,r+1,K);dot(x,y,r*.87,grad(x-r,y-r,x+r,y+r,G,W,R,L,B),N,.7)
 line(x-r*.51,y+r*.51,x+r*.51,y-r*.51,N,max(1,r*.19))


# ---- Local paper stock and corner hardware -------------------------------
W='#faf5e9';IND='#253250';DARK='#171b35';AZ='#516782';LIL='#c9b7df'
BERRY='#983e35';PUR='#4b2a60';BRASS='#9b6038';TEA='#6eb5b0';GILT='#e4b96e';SMOKE='#e1d5bc'

def copper(x,y,X,Y):
 return grad(x,y,X,Y,'#63382f','#cd8a42','#f1bf6d','#fff6cc','#c7904d','#aa653f','#f7d58c','#7d4a30')
def silver(x,y,X,Y):
 return grad(x,y,X,Y,'#374763','#96a5bf','#fbfbf0','#8192ac','#bdccd6','#515f78')
def roundbolt(x,y,r):
 dot(x,y,r+.9,DARK);dot(x,y,r,copper(x-r,y-r,x+r,y+r),DARK,.65)
 line(x-.45*r,y+.5*r,x+.45*r,y-.5*r,DARK,max(1,r*.25))
def polyline(x,y,r,h):
 return [(x,y-h),(x+r,y),(x,y+h),(x-r,y)]
def punch(x,y,r,cl=IND):
 dot(x+.6,y+1,r+.4,a(W,.68));dot(x,y,r,cl);arc(x,y,r-.65,193,134,a(DARK,.65),.9)

def stripes(x,y,w,h,step,deg,col,width=1):
 if w<1 or h<1:return
 with tr(x,y):
  clip(0,0,w,h)
  p=sk.Path();dx=h*tan(radians(deg));xx=-1-max(0,dx)
  while xx<w+1+max(0,-dx):
   p.moveTo(xx,-.35);p.lineTo(xx+dx,h+.35)
   xx+=step
  path(p,None,col,width)

def interference(x,y,w,h,tension,phase=0,level=1.):
 # The two linear screens are both printed at the page, not composited
 # as a moving texture over the image. At zero tension the pitch coincides.
 if w<3 or h<3:return
 with tr():
  clip(x,y,w,h)
  stripes(x-8,y,w+16,h,4.6,0,a(IND,.49*level),1.7)
  stripes(x-8+phase,y,w+16,h,4.6-.44*tension,6.5*tension,a(PUR,.60*level),1.90)
def ridges(x,y,w,h,n=3,c=IND):
 for k in range(n):
  box(x+k*3,y+k*3,w-k*6,h-k*6,None,a(c,.64),1 if k==0 else .65)
def ends(x,y,w,cl=BRASS):
 for s in (-1,1):
  with tr(x,y,0,s,1):
   line(12,0,w-14,0,cl,1)
   line(15,3,w-30,3,cl,.7)
   poly([(w-24,0),(w-31,-3),(w-31,3)],cl)
   poly(polyline(w-8,0,3,4),cl)
 poly(polyline(x,y,6,6),cl);dot(x,y,1.6,W)
def rot_tick(x,y,r,deg,cl=IND):
 dot(x,y,r,None,cl,1)
 for i in range(8):
  with tr(x,y,deg+45*i):line(0,-r+1,0,-r+4,cl,1.2)
 dot(x,y,r-7,None,cl,.95);star(x,y,r*.36,GILT)
def framebounds(f):
 x=seq(f,4972,1206,4983,812,4997,693,5006,748,5018,397,5025,278,5032,373,5040,244,5046,311,5057,166)
 if f>=5058:x=seq(f,5058,166,5065,139,5070,155,5082,80,5086,94,5099,43)
 right=seq(f,4972,1283,4986,1248,5030,1207,5039,1241,5047,1191,5057,1214,5099,1245)
 return x,right

def trimmer(f,x,r):
 # Seat the unmodified resizing cursor in a brass slide. The two halves
 # of the rail stop behind its shoulder, leaving the native hit-point.
 u=q(f,4976,4992)
 if u<.02:return
 dx=x+7
 for s in [1,-1]:
  with tr(dx,346,0,u,s):
   length=209*u
   box(3,33,23,length,a(N,.23))
   box(0,29,20,length,silver(0,0,20,0),N,1.2,1.5)
   box(2,29,14,length,copper(2,0,16,0),N,.8)
   line(17,31,17,length+27,W,.8)
   for i in range(4,int(length)-3,6):
    line(2,29+i,12 if (i-4)%30==0 else 8,29+i,IND,.8)
   for y in [29,28+length]:
    box(-2,y-7,24,13,silver(-2,0,22,0),N,.9,2)
    roundbolt(10,y,4.5)
   if length>94:
    box(0,64,17,65,IND,N,.9,2)
    with tr(8.5,96,-90,1,s):
     word('18×18',0,0,48,10,W,'m')
   if length>160:
    for i in range(8):
     pt=i*7+144
     poly([(18,pt),(24,pt+3.5),(18,pt+7)],AZ,IND,.5)
 # W2 is fixed in the recessed rails of the archive, off the type.
 w=r-x-148
 tension=(.12+.88*q(f,4994,5055))*(1-q(f,5093,5099))
 if f<5058:
  for y in (145,539):
   with tr(x+54,y):
    box(0,-.4,w,16,a('#ded6c7',.96),a(AZ,.53),.65)
    interference(1,.7,w-2,13.6,tension,tension*2.6,.88*u)
    for end in [0,w]:
     box(end-4,-2,8,20,silver(end-4,0,end+4,0),IND,.8,1)
     dot(end,8,1.8,N)
 # Supply a tangible edge at the archive's right-hand anchor.
 with tr(r-15,346):
  box(-8,-87,14,174,copper(-8,0,6,0),N,1,2)
  for y in (-77,77):roundbolt(-1,y,4)
  box(-8,-51,13,102,IND,N,1)
  for i in range(9):line(-6,-45+11*i,3,-41+11*i,GILT,.95)

def jaw(x,y,side,tension):
 with tr(x,y,0,side,1):
  # Pivot, backplate, two folded-in paper grippers.
  poly([(-6,-36),(15,-44),(24,-34),(24,34),(15,44),(-6,36)],a(N,.39))
  poly([(-11,-42),(10,-49),(20,-42),(20,42),(10,49),(-11,42)],silver(-8,-50,15,41),N,1.45)
  for s in (-1,1):
   with tr(0,0,0,1,s):
    poly([(-9,17),(30,54),(26,64),(-11,42)],copper(-3,24,23,64),N,1.1)
    box(7,48,31,15,copper(8,48,10,62),N,.9,2)
    line(10,51,34,51,W,.9)
    roundbolt(16,56,3.5)
  dot(0,0,14,IND,N,1)
  for t in range(10):
   with tr(0,0,36*t+90*tension):box(-1.75,13,3.5,4,GILT,IND,.6)
  dot(0,0,11,copper(-8,-8,8,8),N,.9)
  with tr(0,0,-52*tension):line(-6,5,6,-5,N,2)
def satin(f,x,r):
 # One printed word on a single eight-panel accordion. A shared baseline
 # and identical hinge coordinates prevent gaps as the wind folds or opens.
 w=r-x; t=(w-755)/348
 t=min(1,max(.02,t))
 load=.26+.74*t
 left=x+68;right=r-70
 length=right-left
 y=408-4*load
 # Conceal only the old scattered glyphs under a fresh archival insert.
 box(x+38,298,w-100,237,grad(x,0,r,0,'#e5dece','#faf6ed','#f7f1e6','#e3daca'))
 box(x+42,301,w-108,230,None,a(BRASS,.55),.8)
 box(x+46,305,w-116,222,None,a(BRASS,.35),.7)
 for h in (314,518):
  for j in range(4):
   ln([(left+k,h+1.9*sin(.054*k+j*1.7)) for k in range(0,int(length),5)],a(AZ,.54),.6)
  for h2 in (-1,1):
   bx=(left+right)*.5+h2*length*.37
   poly(polyline(bx,h,5,3),BRASS)
 # The 4 letters strain against the two clamps whenever the watch retracts.
 nodes=[]
 for i in range(9):
  k=i/8
  damp=exp(-(f-5024)/6)
  bounce=sin(pi*k)*(6*sin(.53*(f-5024)-1.8*k)*damp+2.6*cos(k*4+f*.51))
  bend=(1-load)*sin(pi*k)*13.5+bounce
  z=((i%2)*2-1)*(.45+.55*(1-load))
  dx=0 if i in (0,8) else (5*cos(k*pi*2+f*.21)+4*(k-.5))*(1-load)
  nodes.append((left+length*k+dx,y-74-11*z+bend,y+74+11*z+bend))
 for i in range(8):
  l,top,bot=nodes[i];rr,right_top,right_bottom=nodes[i+1]
  pts=[(l,top),(rr,right_top),(rr,right_bottom),(l,bot)]
  poly([(X+3,Y+8+6*(i%2)) for X,Y in pts],a(DARK,.27))
  poly([(X+2,Y+3) for X,Y in pts],a(BRASS,.44))
 for i in range(8):
  l,top,bot=nodes[i];rr,right_top,right_bottom=nodes[i+1]
  pts=[(l-.2,top),(rr+.2,right_top),(rr+.2,right_bottom),(l-.2,bot)]
  with project(110,150,pts):
   with tr():
    clip(0,0,110,150)
    light=i%2
    col=grad(0,0,110,0,'#e5cfb2','#fff9e9','#fffae9') if not light else grad(0,0,110,0,'#edddc4','#dcc4a1','#c7af92')
    box(0,0,110,150,col)
    if light:stripes(0,0,110,150,4.3,-32,a(BRASS,.15),.78)
    for h in [6,10,140,144]:line(0,h,110,h,BRASS,.74)
    cx=110 if i%2==0 else 0
    ch='STAY'[i//2]
    wi=[117,150,162,139][i//2]
    # Tuck the outside serifs behind the hinge reveal.
    cx += [6,0,0,-10][i//2]
    word(ch,cx+.8,78,wi,105,'#c79a78','g')
    word(ch,cx,75.8,wi,105,BERRY if not light else '#7b322e','g')
    if i%2:
     box(0,1,18,148,grad(0,0,18,0,a(W,.33),a(W,0)))
    else:box(0,1,15,148,grad(0,0,15,0,a(IND,.14),a(IND,0)))
   line(0,0,110,0,IND,1.4);line(0,150,110,150,IND,1.5)
   line(0,1,0,149,W if light else BRASS,1.45 if light else 1.3)
   if not light and i:
    line(4,14,4,136,a(BRASS,.67),1.0)
    for h in range(20,137,10):dot(4,h,1.3,IND)
 for xx,side in [(left,1),(right,-1)]:jaw(xx,y,side,load)
 # Stitch other edges into the rail as the clear strip tightens.
 for z in (-1,1):
  with tr(left-8,y+z*29):
   line(-24,-z*20,0,0,IND,2.5);line(-24,-z*20,0,0,GILT,1.3)


# ---- Six die-cut leaves in a travelling tunnel book ----------------------
papers=[
 ('#233552','#47577a','#e9d19d','#7282a2'),
 ('#d09c53','#ffe4a3','#704031','#a26a40'),
 ('#cfcac0','#f6f2e6','#344862','#9097a7'),
 ('#b07757','#f0cc91','#603132','#a36e47'),
 ('#ab91c7','#ead6ed','#523260','#8467a1'),
 ('#2d3762','#545282','#ecce8c','#353557')]
def signet(i,x,y,r):
 # Each hand-cut keepsake is inked inside the paper's opening, never over
 # the singer's phrase. The 1/2/3/4/5/6 order unwinds the search backwards.
 c,d,g,h=papers[i]
 with tr(x,y,0,r/50):
  dot(2,3,50,a(N,.43))
  dot(0,0,50,IND,N,1)
  dot(0,0,48,copper(-35,-35,45,41),N,1)
  dot(0,0,44,'#efe3c9' if i not in [0,5] else IND,N,1.2)
  dot(0,0,40,None,a(g,.79),.92)
  for deg in range(0,360,45):
   with tr(0,0,deg):dot(46,0,1.2,IND)
  if i==0:
   word('DOPE',0,-8,69,19,W,'m')
   line(-37,2,36,-18,'#c0604e',3)
   line(-37,5,36,-15,'#c0604e',1)
   word('NULL',0,16,44,12,LIL,'m')
  if i==1:
   draw('M-33 20 C-30 15 -19 10 -10 8 C-47 -29 14 -47 22 -20 Q25 -5 9 0 C19 -11 12 -22 2 -24 C-11 -26 -17 -1 -6 8 Q8 0 23 6 L33 19 Q-7 9 -33 20 Z',PUR,IND,1.4)
   draw('M-8 8 C-33 -15 -4 -37 10 -28 M-26 16 Q-9 8 10 9',None,LIL,1)
   star(14,7,20)
  if i==2:
   with tr(0,0,28):
    draw('M-1 36 C-38 15 -31 -18 -6 -34 Q-3 -29 0 -27 Q5 -32 9 -33 C35 -9 28 22 -1 36 Z',grad(-26,0,26,0,PUR,'#bc8bd2',PUR),IND,1.7)
    for k in [-1,1]:
     with tr(0,0,0,k,1):
      for j in range(4):
       p=sk.Path().moveTo(0,35).cubicTo(j*3,17,5+j*9,-7,2+j*2,-30)
       path(p,None,a(W,.65),.8)
  if i==3:
   with tr(0,1,-26):
    draw('M-33 -7 C-30 -38 25 -43 34 -7 Z',BERRY,N,1.8)
    oval(0,-7,33,8,'#eecc9f',IND,1.8)
    for k in range(-3,4):line(k*9,-7,k*3,0,BRASS,1.2)
    draw('M-8 -5 L-12 25 Q-4 33 11 25 L8 -5 Q0 -9 -8 -5 Z',W,IND,1.8)
    line(5,-2,8,23,BRASS,1)
    for x,y in [(-18,-16),(-4,-23),(12,-18)]:
     dot(x,y,3.5,W)
  if i==4:
   with tr(-1,2,-15):
    draw('M-25 17 Q-9 -13 3 -7 Q12 -11 26 17 C31 36 10 25 2 24 C-13 24 -30 35 -25 17 Z',PUR,N,1.8)
    for j in range(4):
     k=j-1.5
     with tr(k*17,-24+abs(k)**2*6,k*19):
      oval(0,0,7.3,10.3,PUR,IND,1.1);arc(0,0,4,184,64,LIL,1.2,7)
    draw('M-21 17 L-13 6',None,LIL,1.6)
  if i==5:
   with tr(-1,0,-23):
    draw('M24 -16 C10 -8 13 3 -12 -5 C-40 -11 -42 20 -16 23 C6 30 28 14 27 -14Z','#764488',LIL,1.6)
    draw('M22 -8 L9 -13 L20 -18 L25 -29 L32 -24 L28 -15 L35 -4Z',TEA,W,1.4)
    for j in [-1,0,1]:
     with tr(j*11,4-j*2):
      draw('M-8 13 L5 -8 Q8 -11 10 -4' if j==1 else 'M-7 12 L6 -7',None,W,2)
def octa(x,y,w,h,r):
 return [(x+r,y),(x+w-r,y),(x+w,y+r),(x+w,y+h-r),(x+w-r,y+h),(x+r,y+h),(x,y+h-r),(x,y+r)]
def crease_pattern(i,w,h,lo,top,wi,he,t):
 c,d,g,hatch=papers[i]
 # The narrow strip on the side opposite the cameo carries a second
 # pressure-dependent screen. Its local pitch contracts with the paper.
 spine=w-28 if i%2==0 else 10
 box(spine,14,18,h-28,a(d,.43),g,.75)
 interference(spine+1,16,16,h-32,t,2.4*t,.95)
 if i in (0,5):
  for j in range(30,int(h)-22,17):
   box(spine+5,j,8,6,N if i==0 else c,g,.6,1)
 if i==1:
  for yy in (6,h-13):
   for xx in range(12,int(w)-12,6):
    dot(xx,yy,1.15,a(g,.6));dot(xx+3,yy+3,.85,a(g,.43))
 elif i==2:
  for yy in (2,h-17):
   for xx in range(2,int(w)-3,9):line(xx,yy,xx,yy+14,a(hatch,.49),.68)
   for k in [5,10]:line(3,yy+k,w-3,yy+k,a(hatch,.46),.6)
 elif i==3:
  for yy in (2,h-16):
   for k in range(3):
    ln([(xx,yy+7+3*cos(xx*.06+k*2.1)) for xx in range(9,int(w)-6,5)],a(g,.59),.7)
 elif i==4:
  for yy in (1,h-17):stripes(4,yy,w-8,16,5,41,a(g,.43),.96)
 else:
  for yy in (7,h-11):
   for xx in range(14,int(w)-14,16):
    box(xx,yy,8,5,a(N,.92),a(g,.78),.62,.75)
 for s in (0,1):
  yy=3 if not s else h-3
  line(5,yy,w-5,yy,g,.7)
  yy=14 if not s else h-14
  line(8,yy,w-9,yy,g,1)

def leaf(i,w,h,left,top,right,bottom,t):
 c,d,g,hh=papers[i]
 wi=w-left-right;he=h-top-bottom
 rc=octa(0,0,w,h,7)
 ip=octa(left,top,wi,he,13)
 shape=polygon(rc)
 shape.addPath(polygon(ip))
 shape.setFillType(sk.PathFillType.kEvenOdd)
 path(shape,grad(0,0,w,h,c,d,c,d,c),IND,1.45)
 with tr():
  crop(shape)
  crease_pattern(i,w,h,left,top,wi,he,t)
  sx=left*.5 if not i%2 else w-right*.5
  # Rosette print and embedded registration marks.
  cy=h*.5
  for r in [52,56,61,69,84]:
   dot(sx,cy,r,None,a(g,.54),.65)
  for s in [-1,1]:
   line(sx,cy+57*s,sx,cy+(h*.5-17)*s,g,.95)
   for k in range(9):
    hh1=68+k*6
    if hh1>h*.5-20:break
    line(sx-6,cy+s*hh1,sx+6,cy+s*hh1,g,.8)
  for ang in range(0,360,15):
   with tr(sx,cy,ang):line(49,0,56,0,a(g,.79),1.2)
  if h>190:
   for y in (31,h-31):
    poly(polyline(sx,y,18,10),c,g,.9)
    if y==31:word('%02d'%(i+1),sx,y,16,9,g,'m')
    else:star(sx,y,9)
  signet(i,sx,cy,min(46,(h-44)*.38))
  # Hard paired registration lines are above the paper grain.
  for k in (3,6):
   poly(octa(left-k,top-k,wi+2*k,he+2*k,13+k),None,g,.92)
  line(1,1,w-1,1,a(W,.81),1.5)
  line(2,h-2,w-2,h-2,a(IND,.65),1.55)
  for a1 in [9,w-9]:
   for a2 in [10,h-10]:
    if i!=5:dot(a1,a2,1.55,DARK)
 # Frame thickness, two cut-edge highlights and a hard inner shadow.
 with tr():
  crop(polygon(ip))
  for dx,dy,col in [(10,10,a(DARK,.21)),(6,6,a(DARK,.38)),(3,3,IND),(1,.8,'#fef2ce')]:
   edge=sk.Path()
   edge.addRect(sk.Rect.MakeXYWH(0,0,w,h))
   edge.addPath(polygon([(xx+dx,yy+dy) for xx,yy in ip]))
   edge.setFillType(sk.PathFillType.kEvenOdd)
   path(edge,col)
  line(left+wi-1.5,top+14,left+wi-1.5,top+he-14,a(W,.78),1.5)
  line(left+13,h-bottom-1,w-right-13,h-bottom-1,a(W,.93),1.3)
 poly(ip,None,IND,1.35)

def tunnel(f,x,r):
 # A travelling paper proscenium. Each leaf rotates on the opening
 # inside the previous one, then stops before the next leaf begins.
 L=x+48; R=r-41; top=221; bot=564
 wid=R-L; ht=bot-top
 k=(f-5058)//6; step=(f-5058)%6
 t=seq(f,5058,.9,5065,.53,5073,.92,5082,.7,5093,1,5099,0)
 paper=grad(x,137,r,578,'#eee6d9','#fbf8ee','#efe8dc','#fbf6ea','#e9e0d2')
 box(x+32,134,r-x-70,442,paper)
 # Erase any remaining edges of the old planar card fan, including
 # the rightmost backing strip.
 box(r-40,211,21,359,'#eee8dc')
 box(x+33,214,21,125,'#efe8d9')
 inset=q(f,5057,5062)
 # Title uses separate brass shoulder marks to hold space for later words.
 base_x=(x+r)*.5
 pos=[5058,5069,5076,5083,5089]
 title='Stay there where you are'
 n=sum(f>=fr for fr in pos)
 # The entire line is typeset once to preserve a constant cap height,
 # baseline and bearing. Clip by its spaces at the five vocal entries.
 for j in range(n):
  first=[0,5,11,17,21][j];last=[4,10,16,20,24][j]
  with tr():
   clip(base_x-303+25*first,142,25*(last-first)+6,63)
   word(title,base_x,176+2*(1-q(f,pos[j],pos[j]+2)),600,41,BERRY if not j else PUR,'m')
 # Let the rest of the phrase grow into the unprinted upper margin.
 for direction in (-1,1):
  with tr(base_x+direction*326,176,0,direction,1):
   width=min(wid*.5-343,175)
   if width>22:
    ends(width*.5,0,width*.5,BRASS)
 line(L,205,R,205,a(BRASS,.57),.9)
 # Clip every folding leaf at the archival insert. The paper behind
 # them is unprinted; no white card or title ever covers the cursor.
 with tr():
  clip(L-6,208,wid+20,369)
  if f<5099:
   box(L+6,top+10,wid,ht,a(IND,.28),None,1,2)
   box(L+2,top+4,wid,ht,a(IND,.46),None,1,2)
   box(L,top,wid,ht,grad(L,top,R,bot,'#e4d7bc','#fff9e9','#f1e6ce'),BRASS,1.4,3)
   # Two mesh screens at the hinge behind the newest leaf.
   pages=[];lx=L;rx=R;ty=top;by=bot
   for i in range(min(k+1,6)):
    u=q(f,5057+6*i,5062+6*i)
    # A shallow parallax shift as the mouse fights the spring.
    opacity=i/6.
    mx=sin(.45*(f-5058)-i*.6)*1.6*t
    left=112+mx if i%2==0 else 36+mx
    right=36-mx if i%2==0 else 112-mx
    dy=20.4-.3*i
    pages.append((i,lx,ty,rx,by,left,right,dy,u))
    lx+=left;rx-=right;ty+=dy;by-=dy
   if rx>lx+4:
    box(lx,ty,rx-lx,by-ty,grad(lx,ty,rx,by,'#d5c9bd','#f9f4e6','#ebe0d1'))
    for z in range(3):
     box(lx+7+z*3,ty+7+z*3,rx-lx-14-z*6,by-ty-14-z*6,None,a(AZ,.36),.71)
    interference(lx+20,ty+18,max(3,rx-lx-40),by-ty-36,t,2.8*t,.47)
   for i,l,yy,rr,bb,le,ri,dy,u in reversed(pages):
    ww=rr-l;h=bb-yy
    if u>.998:
     with tr(l,yy):leaf(i,ww,h,le,dy,ri,dy,t)
    else:
     # The leaf is nearly edge on at first. Its free edge throws a
     # descending narrow occlusion on the paper underneath.
     hinge=rr if i%2 else l
     z=sin(u*pi*.5)
     free=hinge+(-1 if i%2 else 1)*ww*z
     jump=28*sin(pi*u)
     a0=(hinge,yy);a1=(free,yy-jump);a2=(free,bb+jump*.43);a3=(hinge,bb)
     quad=[a0,a1,a2,a3] if not i%2 else [a1,a0,a3,a2]
     with tr():
      clip(l,yy,ww,h)
      with project(ww,h,quad):
       leaf(i,ww,h,le,dy,ri,dy,t)
      line(free,yy,free,bb,BRASS,2)
      s=1 if not i%2 else -1
      with tr(free,yy,0,s,1):
       box(0,0,17,h,grad(0,0,17,0,a(IND,.58),a(IND,0)))
   # Leaf 7 is the warm white reverse of the final sheet. It whips
   # across the signatures in a single 6-frame mechanical movement.
   if f>=5094:
    m=q(f,5093,5099)
    edge=R+15-(wid+31)*m
    with tr(edge,top-19):
     shape=[(18,0),(wid+50,0),(wid+50,ht+44),(0,ht+44),(-15,ht*.55)]
     poly([(xx-10,yy+7) for xx,yy in shape],a(IND,.37))
     poly(shape,grad(0,0,wid,45,'#eeebe2','#faf4e6','#efe9de'),BRASS,1)
     poly([(18,0),(0,ht+44),(-15,ht*.55)],silver(-20,100,14,100),N,.9)
     line(22,1,4,ht+38,a(BRASS,.56),1)
 if f<5098:
  for xx,si in [(L,1),(R,-1)]:
   with tr(xx,(top+bot)*.5,0,si,1):
    box(-11,-44,19,88,copper(-11,0,8,0),IND,1,2)
    for yy in (-35,0,35):roundbolt(-1,yy,4)


# ---- Matched brass pawls for O and E, index pins for the changing slots ---
def clasp(cx,cy,half,locked,reach,pulse,flip,side=1):
 if reach<.008:return
 with tr(cx,cy,0,1,side):
  y=half
  if locked:
   for s in (-1,1):
    with tr(0,0,0,s,1):
     line(0,y+3,65*reach,y+3,'#e0c184',1.2)
     line(0,y+6,65*reach,y+6,a(BRASS,.93),.75)
     x=60*reach
     box(x-4,y-4,9,14,copper(x-4,0,x+5,0),N,.75,1)
     line(x+2,y-4,x+2,y+5,W,.77)
   L=27*reach
   box(-L,y-4,2*L,17,copper(0,y-6,0,y+12),N,1,2)
   box(-L+3,y,2*L-6,9,IND,N,.6,1.2)
   if reach>.52:
    for d in (-1,1):dot(16*d,y+4,1.8,GILT)
    poly(polyline(0,y+4,5+pulse,5+pulse),W if pulse>.48 else GILT,N,.78)
    if pulse>.28:star(0,y+4,13*pulse,LIL)
  else:
   for s in [-1,1]:
    for j in range(5):
     xx=(15+j*10)*reach
     line(xx*s,y+4,(xx+5.5*reach)*s,y+4,a(W,.75*reach),1.25)
   with tr(0,y+6+flip*3,0,reach,reach):
    poly([(-9,3),(0,-3),(9,3)],None,LIL,1.7)
    if flip>.03:
     poly([(-9,13),(0,7),(9,13)],None,GILT,1.6)
def letters(f):
 late=f>=5314
 stretch=seq(f,4910,0,4925,-41,4932,65,4945,155,4956,254,4963,301,4968,-20,4971,4)
 if late:
  cy=35+376*634/720;half=94*634/720
  span=225*q(f,5313,5324)*634/720
  clip(0,cy-span,1280,span*2)
  phase=q(f,5317,5322)*(1-q(f,5359,5364))
  pulse=max(0,1-abs(f-5323)*.21,1-abs(f-5340)*.18,1-abs(f-5359)*.27)
 else:
  cy=382;half=90
  phase=q(f,4909,4915)
  pulse=max(0,1-abs(f-4926)*.24,1-abs(f-4961)*.27)
 for i in range(4):
  isfix=i%2==1
  if late:
   cx=640+(i-1.5)*160*1220/1280
   p=phase
   flip=sin(pi*q(f,5324+4*i,5332+4*i)) if not isfix else 0
  else:
   cx=640+(i-1.5)*156+(-stretch/2 if i<2 else stretch/2)
   p=phase*(1-q(f,4960+2*(3-i),4963+2*(3-i)))
   flip=0
  for s in [-1,1]:
   clasp(cx,cy,half,isfix,p,pulse,flip,s)
  # Reflect a ribbon of window light onto the leaf as the plate turns.
  if late and flip>.001:
   cur=half*max(.025,abs(cos(pi*q(f,5324+4*i,5332+4*i))))
   y=cy-cur
   box(cx-64,y+1,128,2*cur-1,grad(cx,y,cx,cy+cur,a(IND,.28*flip),a(W,.29*flip),a(GILT,.25*flip)))
   for sign in (-1,1):
    box(cx+sign*65-2,cy-8,4,16,copper(0,cy-8,0,cy+8),IND,.7)
   line(cx-62,cy+cur,cx+62,cy+cur,GILT,1.6)
  if isfix and p>.4:
   # Fine brass registration corners also read at normal speed on a phone.
   for s in [-1,1]:
    for t in [-1,1]:
     with tr(cx+64*s,cy+t*(half-2),0,-s,-t):
      poly([(0,0),(11,0),(0,11)],GILT,BRASS,.6)
      dot(3,3,1,IND)
 if not late and 4928<=f<=4963 and stretch>18:
  for s in [-1,1]:
   for j in range(14):
    x=640-stretch*.5+j*stretch/14
    v=95-9*(j%2)
    poly([(x,372+s*v),(x+stretch/14,372+s*(181-v)),(x+stretch/14,372+s*(186-v)),(x,372+s*(v+5))],copper(x,0,x+stretch/14,0),IND,.8)
 if not late and f<=4963:
  force=seq(f,4910,0,4922,1,4926,.84,4933,.94,4962,.98,4964,.1)
  for edge,s in [(640-312-stretch*.5-43,1),(640+388+stretch*.5,-1)]:
   if force>.07:
    with tr(edge-s*9*(1-force),382,0,s,force):
     for u in [-1,1]:
      with tr(0,0,0,1,u):
       box(-10,0,14,103,silver(-10,0,6,0),DARK,.85)
       for j in range(4,96,6):
        line(-10,j,-6+4*(j%24==4),j,N,.84)
       poly([(-14,101),(30,101),(42,86),(-14,86)],copper(0,86,0,101),N,1)
       roundbolt(-4,93,4)
     roundbolt(-1,0,7)

@cache(1)
def papertexture():
 rng=np.random.default_rng(442)
 base=rng.normal(0,1,(720,1280)).astype('float32')
 return np.clip(base*2.0+cv.GaussianBlur(base,(7,3),2)*2.65+cv.GaussianBlur(base,(3,17),3)*3.15,-12,12).astype(np.int16)

def hold(f,x,r):
 # Blank for all thirteen frames. Preserve the working OS chrome at the
 # beginning and end of the strip, and the rule at the foot of the page.
 box(x+11,134,r-x-19,437,grad(x,0,r,505,'#f2ede4','#f8f3e9','#f4eee3'))
 box(x+11,126,r-x-19,17,grad(0,126,0,143,a(W,0),'#f2ede4'))
 box(x+11,571,r-x-19,12,grad(0,571,0,583,'#f4efe4',a(W,0)))

def spare_cursor(z,cx,cy,angle,sx,sy):
 # Match the original hit-testing silhouette, including its cast shadow.
 theta=radians(angle); C=cos(theta); S=sin(theta)
 pts=np.float32([(0,0),(-18,36),(-6,31),(-6,54),(6,54),(6,31),(18,36)])
 mask=np.zeros(z.shape[:2],np.uint8)
 for off in ((0,0),(3,4)):
  u,v=(pts+off).T
  pp=np.int32(np.round(np.column_stack([cx+sx*(u*C-v*S),cy+sy*(u*S+v*C)])))
  cv.fillPoly(mask,[pp],255)
 mask=cv.dilate(mask,np.ones((7,7),np.uint8))
 z[mask>0]=0

def apply(f,rgb):
 global b
 if not any(a0<=f<=b0 for a0,b0 in RANGES):return rgb
 # Skia renders type, chips and stamped fillets at 2x. Composite only
 # what is drawn, retaining bit-identical pixels throughout the rest of A23.
 if 4972<=f<4977:return rgb
 if f>=5314 and f<5318:return rgb
 sf=sk.Surface(2560,1440)
 b=sf.getCanvas();b.clear(0);b.scale(2,2)
 if f<=4971 or f>=5314:
  with tr():letters(f)
 else:
  x,r=framebounds(f)
  with tr():
   clip(x+5,97,r-x-9,534)
   if 5024<=f<=5057:satin(f,x,r)
   if 5058<=f<=5099:tunnel(f,x,r)
   if f<=5098:trimmer(f,x,r)
   if 5100<=f<=5112:hold(f,x,r)
 assert b.getSaveCount()==1
 b=None
 z=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
 z=cv.resize(z,(1280,720),interpolation=cv.INTER_AREA)
 # Keep the authentic A23 grab cursor, star and hands in the top plane.
 if 4977<=f<=5098:z[321:375,:int(x+49)]=0
 if f<=4971:
  cx=seq(f,4910,364,4926,965,4952,1167,4963,984)
  cy=seq(f,4910,403,4934,421,4963,603)
  spare_cursor(z,cx,cy,-23,1.23,1.23)
 elif 5314<=f<=5363:
  if f<5343:
   cx=30+1220/1280*(seq(f,5321,309,5330,455,5343,1036) if f>=5321 else seq(f,5275,274,5292,492,5311,972,5321,309))
   cy=35+634/720*(seq(f,5321,376,5330,479,5343,397) if f>=5321 else seq(f,5275,700,5292,403,5311,587,5321,376))
   sc=1.23 if f>=5321 else 1.25
   spare_cursor(z,cx,cy,-22,sc*1220/1280,sc*634/720)
  else:
   u=q(f,5343,5358);dep=q(f,5358,5362)
   cx=30+1220/1280*(1026-221*u-28*sin(pi*u))
   cy=35+634/720*(376+212*u+17*dep-13*sin(pi*u))
   # Conservatively protect the enamel pin and arrow from overpainting.
   y0=max(0,int(cy-36));y1=min(720,int(cy+77))
   x0=max(0,int(cx-45));x1=min(1280,int(cx+55))
   part=z[y0:y1,x0:x1]
   rr,cc=np.ogrid[y0:y1,x0:x1]
   mask=((rr-cy)**2+(cc-cx)**2<36**2)|((cc>cx-4)&(cc<cx+50)&(rr>cy+8))
   part[mask]=0
 changed=z[:,:,3]>0
 if not np.any(changed):return rgb
 ys,xs,w,h=cv.boundingRect(changed.astype(np.uint8))
 a0=z[xs:xs+h,ys:ys+w,3].astype(np.float32)[:,:,None]*(1./255)
 old=rgb[xs:xs+h,ys:ys+w]
 ink=z[xs:xs+h,ys:ys+w,:3].astype(np.float32)
 tone=papertexture()[xs:xs+h,ys:ys+w,None]
 val=old*(1-a0)+ink+tone*a0
 old[:]=np.clip(val+.5,0,255).astype(np.uint8)
 return rgb

