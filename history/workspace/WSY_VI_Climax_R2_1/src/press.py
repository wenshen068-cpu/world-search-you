"""Ink, optical type and camera. All dimensions are 1280x720 screen units."""
import sys,os,re,random
from pathlib import Path
from math import *
from functools import lru_cache as cache
from contextlib import contextmanager
ROOT=Path(__file__).resolve().parents[1]
AS=ROOT/'assets'
sys.path.insert(0,str(ROOT/'work/libs'))
import skia as sk,numpy as np,cv2 as cv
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
 if f>=6094:b.clear(0)
 draw(f)
 assert b.getSaveCount()==1
 ar=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
 if scale!=1:ar=cv.resize(ar,(1280,720),interpolation=cv.INTER_AREA)
 z=cv.cvtColor(ar,cv.COLOR_RGBA2RGB)
 if f>=6094:
  from seam import native
  z=native(f,ar)
 else:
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
@cache(None)
def img(name):
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy((AS/(name+'.png')).read_bytes()))
samp=sk.SamplingOptions(sk.FilterMode.kLinear)
def pic(name,x=0,y=0,w=None,h=None,alpha=1,tint=None):
 im=img(name) if isinstance(name,str) else name
 w=im.width() if w is None else w;h=im.height()*w/im.width() if h==None else h
 pt=sk.Paint(AntiAlias=True,Alphaf=sat(alpha))
 if tint!=None:pt.setColorFilter(sk.ColorFilters.Blend(rgb(tint),sk.BlendMode.kSrcIn))
 b.drawImageRect(im,rect(x,y,w,h),samp,pt)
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
def cap(text,x,y,h=24,col=W,w=None):
 if not text:return
 _,bb=typepath(text,'m',0);w=w or h*bb.width()/bb.height()
 box(x-w/2-18,y-h/2-11,w+40,h+26,B)
 box(x-w/2-21,y-h/2-14,w+42,h+26,N,C,.9)
 word(text,x,y,w,h,col,'m')
def bezel(f,name):
 pic('bar',0,674);box(145,681,232,28,W);tag('[ '+name+' ]',261,695,19)
 box(1039,682,207,28,N);tag(f'12.15 00:00:{f//30-180:02}',1143,696,18,W)
 box(0,0,1280,39,'#efece6');line(0,38,1280,38,A,1.5)
 tag('06 / '+name,105,19,18);tag(f'00:03:{f//30-180:02}.{f%30:02}   //   F{f}',1100,19,15,B)
 for i in range(51):box(395+i*9,14,5,10,'#366c68' if i<=(f-5321)/18 else '#8993ae')
def sample(draw,frames,name,cols=3,w=448):
 from PIL import Image,ImageDraw
 h=round(w*.5625);grid=Image.new('RGB',(cols*w,ceil(len(frames)/cols)*h))
 for i,f in enumerate(frames):
  im=Image.fromarray(render(draw,f)).resize((w,h),Image.Resampling.LANCZOS)
  d=ImageDraw.Draw(im);d.rectangle([0,0,34,15],N);d.text((3,1),str(f),W)
  grid.paste(im,(w*(i%cols),h*(i//cols)))
 grid.save(ROOT/'work'/(name+'.png'))
