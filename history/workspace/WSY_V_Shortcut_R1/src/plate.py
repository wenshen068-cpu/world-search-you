"""Read-only extraction of project drawing functions. No upstream imports.
Origins and hashes are listed in inputs.json. The R3 controls outside the drawing area
and both handles are retained from the A23 stream itself.
"""
from pathlib import Path
import sys,os,re
from functools import lru_cache as cache
from contextlib import contextmanager
from math import *
from bisect import bisect_right
AS=Path(__file__).resolve().parent
LOCAL=Path(os.environ.get("WSY_SKIA_LIB",str(AS.parents[1]/"WSY_VI_Climax_R2"/"work"/"libs")))
if LOCAL.exists():sys.path.insert(0,str(LOCAL))
import skia as sk, numpy as np, cv2 as cv
cv.setNumThreads(1)
N='#151930'; B='#242c50'; K='#141928'; W='#f8f2e5'; P='#eee9df'; V='#9c68fc'; H='#d3baff'; U='#563087'; D='#39245f'; G='#ffb542'; L='#ffdf86'; R='#b46927'; A='#8596cc'; F='#c3cadb'; T='#65597d'; C='#66bdbd'
S='SEARCHING FOR'
MAG=os.environ.get('SCALE','2')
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
def render(draw,f,scale=None):
 global b
 scale=int(scale or MAG)
 surf=sk.Surface(1280*scale,720*scale);b=surf.getCanvas();b.scale(scale,scale);b.clear(rgb(P))
 draw(f)
 assert b.getSaveCount()==1
 ar=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
 if scale!=1:ar=cv.resize(ar,(1280,720),interpolation=cv.INTER_AREA)
 z=cv.cvtColor(ar,cv.COLOR_RGBA2RGB)
 if f!=6111:
  z=cv.add(z,stock(),dtype=cv.CV_8U)
 cv.max(z,(20,25,40,0),dst=z)
 mask=cv.inRange(z,(225,68,92),(225,68,92))
 z[mask!=0,0]=224
 return z
@cache(None)
def stock():
 g=np.random.default_rng(3303)
 z=g.standard_normal((720,1280)).astype(np.float32)
 d=g.random(z.shape)
 k=2.6*z+cv.GaussianBlur(z,(13,3),2)*4+cv.GaussianBlur(z,(3,9),1)*4+20*(d<.003)-23*(d>.998)
 return np.repeat(k.astype('int16')[:,:,None],3,axis=2)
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
ink0='#1d2439';blue='#334561';chalk='#f5f1e8';sea='#92d4c5';lav='#c4ace0';rust='#9c4538';sl='#8d9fba';gray='#d8d7cf'
ivory='#f7f3e9'; sand='#e4d9c6'; milk='#faf7ef'; umber='#624744'; plum='#4a2e64'
def steelbar(x,y,w,h):
 return grad(x,y,x+w,y+h,'#465979','#92acc8','#e3ecf0','#91abc7','#748ba7','#d9e4ef','#617697')
def ly(f,ts,txt):
 return ' '.join(t for i,t in enumerate(txt.split()) if f>=ts[i])
def tx(t,x,y,h=16,c=N,w=998,align=0,font='m'):
 if not t or not t.strip():return
 b0=typepath(t,font,0)[1]
 wid=min(w,h*b0.width()/b0.height(),len(t)*h*1.12)
 word(t,x+align*wid/2,y,wid,h,c,font)
def panel(x,y,w,h,t,bg=chalk,head=ink0,edge=N,fg=W):
 box(x+6,y+7,w,h,a(N,.22));box(x+3,y+4,w,h,a(N,.28))
 box(x,y,w,h,bg,edge,2)
 box(x+3,y+3,w-6,h-6,None,a(sl,.75),1)
 box(x,y,w,33,head,edge,1)
 tx(t,x+12,y+16,15,fg,w-98,1)
 for i in range(3):
  u=x+w-75+i*24
  box(u,y+7,19,19,None,fg,.9)
  if i==0:line(u+4,y+21,u+15,y+21,fg,1)
  if i==1:box(u+4,y+11,11,11,None,fg,1)
  if i==2:
   for z in (-1,1):line(u+10+z*5,y+11,u+10-z*5,y+22,fg,1.2)
def key(t,x,y,w,h=46,pressed=False,co=chalk):
 box(x+3,y+5,w,h,N)
 y+=4*pressed
 box(x,y,w,h,grad(x,y,x,y+h,co,gray if co==chalk else co),N,2)
 line(x+3,y+3,x+w-4,y+3,a(W,.9),1.8);line(x+4,y+h-4,x+w-3,y+h-4,a(N,.41),2)
 tx(t,x+w/2,y+h/2,h*.405,N,w-16)
def meter(x,y,w,value,tint=plum,co=sl,n=32):
 box(x-4,y-4,w+6,24,None,co,1)
 step=w/n
 for i in range(n):box(x+step*i,y,step-2,16,tint if i<value*n else a(co,.34))
def trace(x,y,w,h,f,col=plum):
 for k in range(5):line(x,y+h*k*.25,x+w,y+h*k*.25,a(sl,.58),.9)
 for k in range(15):line(x+w*k/14,y,x+w*k/14,y+h,a(sl,.54),.9)
 ln([(x+i*w/130,y+h*(.5+.21*sin(.11*i+f*.054)+.076*cos(i*.37-f*.21)+.10*sin(i*.20+f*.31))) for i in range(131)],col,2)
def nightdesk(f):
 box(0,0,1280,720,rad(640,311,735,'#28344f',N,'#10162b'))
 for i in range(0,1281,30):line(i,0,i,674,a(sl,.115),1)
 for i in range(0,675,30):line(0,i,1280,i,a(sl,.115),1)
 for x in [32,1248]:
  line(x,53,x,644,a(sl,.71),1)
  for y in [53,644]:cross(x,y,10,sl)
 for y in [53,644]:
  for i in range(7):
   ln([(x,y+5*sin(i*.4+x*.031)+4*sin(i*.5+x*.092)) for x in range(52,1235,5)],a(sl,.51),.7)
def shade(x,y,w,h,r=6):
 for dx,dy,op in [(8,14,.20),(4,8,.28),(2,4,.38)]:box(x+dx,y+dy,w,h,a(K,op),None,1,r)
def paper(x,y,w,h,col=ivory):
 shade(x,y,w,h,2)
 box(x,y,w,h,grad(x,y,x+w*.88,y+h,sand,col,milk,col,sand),umber,1.2)
 for yy in (y+9,y+h-9):
  line(x+5,yy,x+w-5,yy,a(umber,.5),.8)
  for i in range(14,int(w-9),16):box(x+i,yy-2,6,4,a(umber,.36))
def darkwin(x,y,w,h,t):
 panel(x,y,w,h,t,ink0,steelbar(x,y,w,h*.42),sl,N)
 for i in [x+10,x+w-10]:
  for j in [y+46,y+h-12]:cross(i,j,3,sl)
def inputs(f, adjust=lambda f,x,y:(x,y)):
 side=seq(f,4693,958,4708,794,4722,706,4732,428,4740,841,4749,684,4756,848,4765,823,4777,847,4800,827,4815,874,4836,844)
 yy=seq(f,4693,178,4710,133,4729,154,4737,114,4751,175,4764,88,4810,96,4830,110)
 side,yy=adjust(f,side,yy)
 model=bisect_right([4780,4805,4814],f)
 darkwin(71,96,772,453,'INPUT   /   '+['PREDICT','MODEL_02','MODEL_03','NULL'][model])
 box(103,177,703,116,blue,sl,1)
 s=ly(f,[4699,4706,4712],'You must be...') if f<4766 else ('What?' if f<4804 else ly(f,[4804,4810,4816],"What's it called?"))
 if f<4770 and f>=4766:s=''
 if 4726<=f<4766:s+=(' U-' if f<4735 else ' U-Um?')
 if s:
  ww=min(590,len(s)*30)
  word(s,141+ww*.5,235,ww,46,W,'m')
  box(149+ww,204,4,61,sea)
 trace(116,334,654,113,f,sea)
 tx('FOCUS / 0%d'%(1+model),122,492,17,lav,240,1)
 meter(367,483,373,.43+.38*cos(f*.21),sea)
 if f<4729:
  with tr(346,seq(f,4693,377,4703,392,4714,506,4728,763),-3):
   key('[ REDACTED ]',-169,-34,338,68,False,lav)
 labels=['LOGIC','ASSET','OBJECT','MODEL','NULL']
 selected=bisect_right([4705,4714,4721,4732,4740,4748,4759,4780,4805,4814],f)
 orders=[0,2,1,4,3,1,0,2,3,0,4]
 hot=orders[selected]
 darkwin(side,yy,361,476,'PREDICTIVE   /  05')
 for k in sorted(range(5),key=lambda i:i==hot):
  order=(k-hot)%5
  y=yy+77+76*order
  z=max(0,1-(f-[4693,4705,4714,4721,4732,4740,4748,4759,4780,4805,4814][selected])/8)
  x=side+16-(57+47*sin(k*4)**2)*z*(order==0)
  with tr(x,y,(1 if k%2 else -1)*7*z*(order==0)):
   box(4,-24,326,65,ink0,N,2)
   box(0,-29,323,63,grad(0,0,323,0,sea,lav) if order==0 else blue,sl,2)
   tx('0%d'%(k+1),35,2,17,N if order==0 else W)
   tx(labels[k],181,2,28,N if order==0 else W)
   if order==0:tx('<',299,1,20,plum)
 meter(side+28,yy+434,301,.47+.46*sin(f*.26),lav)
 return side,yy,hot,s
def ribbon(f):
  if f>=4834:
   with tr(626,seq(f,4834,752,4848,365),-4):paper(-566,-60,1132,122);tx('RECITATION   //   RECITATION',0,0,46,rust)

