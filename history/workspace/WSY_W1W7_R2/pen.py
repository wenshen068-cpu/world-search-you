from wbase import *
import importlib.util as iu
sys.path.insert(0,str(OLD/'act5'))
import skia as sk
from contextlib import contextmanager
def module(name,filename):
 d=filename.parent
 sys.path[:0]=[str(d),str(PR)]
 spec=iu.spec_from_file_location(name,str(filename));obj=iu.module_from_spec(spec);sys.modules[name]=obj
 cwd=Path.cwd()
 try:spec.loader.exec_module(obj)
 finally:os.chdir(cwd)
 return obj
def color(s):
 if isinstance(s,int):return s
 if isinstance(s,str):return 0xff000000|int(s.lstrip('#'),16)
 if isinstance(s,tuple) and len(s)==2:return (color(s[0])&0xffffff)+int(cl(s[1])*255+.5)*16777216
 return sk.Color(*s)
def grad(x,y,u,v,*cs):
 return sk.GradientShader.MakeLinear([(x,y),(u,v)],[color(c) for c in cs])
def radial(x,y,r,*cs):return sk.GradientShader.MakeRadial((x,y),r,[color(c) for c in cs])
def mat(c,t=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(c,sk.Shader):p.setShader(c)
 else:p.setColor(color(c))
 if t>0:
  p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(t);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def path(pts,close=False):
 if isinstance(pts,sk.Path):return pts
 p=sk.Path();p.moveTo(*pts[0])
 for line in pts[1:]:
  if len(line)==2:p.lineTo(*line)
  elif len(line)==4:p.quadTo(*line)
  else:p.cubicTo(*line)
 if close:p.close()
 return p
class Page:
 def __init__(self,w,h,k=3,dx=0,dy=0):
  self.surf=sk.Surface(w*k,h*k);self.w=w;self.h=h;self.k=k
  self.c=self.surf.getCanvas();self.c.clear(0);self.c.scale(k,k);self.c.translate(dx,dy)
 @contextmanager
 def tr(self,x=0,y=0,a=0,sx=1,sy=None):
  self.c.save();self.c.translate(x,y);self.c.rotate(a);self.c.scale(sx,sy if sy is not None else sx)
  try:yield
  finally:self.c.restore()
 @contextmanager
 def clip(self,pts):
  self.c.save();self.c.clipPath(path(pts,True),True)
  try:yield
  finally:self.c.restore()
 def p(self,pts,fill=None,ink=None,t=1,close=None):
  p=path(pts,fill is not None if close==None else close)
  if fill is not None:self.c.drawPath(p,mat(fill))
  if ink is not None and t>0:self.c.drawPath(p,mat(ink,t))
  return p
 def l(self,pts,c,t=1):return self.p(pts,None,c,t)
 def r(self,x,y,w,h,fill=None,ink=None,t=1,rad=0):
  p=sk.Path();p.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),rad,rad);return self.p(p,fill,ink,t)
 def e(self,x,y,r,v,fill=None,ink=None,t=1):
  p=sk.Path();p.addOval(sk.Rect.MakeXYWH(x-r,y-v,2*r,2*v));return self.p(p,fill,ink,t)
 def d(self,x,y,r,fill=None,ink=None,t=1):return self.e(x,y,r,r,fill,ink,t)
 def print(self,x,y,s,c,h,filename='NotoSansMono-Bold.ttf'):
  p=sk.Font(sk.Typeface.MakeFromFile(str(FONTS/filename)),h)
  w=p.measureText(s);self.c.drawString(s,x-w*.5,y+.345*h,p,mat(c))
 def done(self):
  a=self.surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
  z=I.fromarray(a)
  return z.resize((self.w,self.h),I.Resampling.LANCZOS) if self.k!=1 else z
def pol(x,y,r,t):return (x+r*cos(t),y+r*sin(t))
def src(f):return list(decode(f,f))[0]
def tinted(z,col,opacity,blur=0):
 mask=z.getchannel('A')
 if blur:mask=mask.filter(ImageFilter.GaussianBlur(blur))
 s=I.new('RGBA',z.size,col);s.putalpha(mask.point(lambda v:round(v*opacity)));return s
def slug(rgb,overlay,x=0,y=0,k=1):
 composite(rgb,overlay,x,y,k);return rgb
def texture(z,k=1.5,seed=900):
 a=np.array(z);noise=np.random.default_rng(seed).normal(0,k,(a.shape[0],a.shape[1],1)).astype('float32')
 a[:,:,:3]=np.clip(a[:,:,:3]+noise,0,255)
 return I.fromarray(a)
K='#1d203e';P='#654080';D='#432f52';G='#e4a349';L='#ffeabc';V='#a777de';W='#fff5dd'
def bolt(p,x,y,r):
 p.d(x,y,r+1,K)
 p.d(x,y,r,grad(x-r,y-r,x+r,y+r,'#673d34',L,'#ffe38c','#b46227',L),D,.6)
 p.l([(x+.44*r,y-.52*r),(x-.47*r,y+.45*r)],D,r*.29)

