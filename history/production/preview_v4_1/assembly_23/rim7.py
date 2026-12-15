from core23 import *
import math
sys.path[:0]=[str(show)]
import rule
import engine as e
from math import sin,cos,pi
import skia as sk
N='#211f31';W='#fffaf2'
def rgb(c):
 if isinstance(c,str):return sk.Color(int(c[1:3],16),int(c[3:5],16),int(c[5:],16))
 return c
def pen(color,w=0):
 p=sk.Paint(AntiAlias=True)
 if isinstance(color,sk.Shader):p.setShader(color)
 else:p.setColor(rgb(color))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def grad(x1,y1,x2,y2,*cs):return sk.GradientShader.MakeLinear([(x1,y1),(x2,y2)],[rgb(k) for k in cs])
def layer(b,bounds,fn,mag=4):
 x0,y0,x1,y1=map(round,bounds)
 w=x1-x0;h=y1-y0
 surf=sk.Surface(w*mag,h*mag)
 c=surf.getCanvas();c.clear(0);c.scale(mag,mag);c.translate(.5-x0,.5-y0);fn(c)
 rgba=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
 res=I.fromarray(rgba).resize((w,h),I.Resampling.LANCZOS)
 if b is not None:b.alpha_composite(res,(x0,y0))
 return res
def ellipse(c,x,y,u,v,fill,o=None,w=1.5):
 if fill is not None:c.drawOval(sk.Rect.MakeLTRB(x-u,y-v,x+u,y+v),pen(fill))
 if o is not None:
  r=u-w/2;h=v-w/2
  c.drawOval(sk.Rect.MakeLTRB(x-r,y-h,x+r,y+h),pen(o,w))
@lru_cache(2)
def casting(right):
 def draw(c):
  steel=grad(-194,-90,194,90,'#685863','#e4cba6','#fff6d8','#bb8953','#f6e8d1','#827893','#c4ae97')
  silver=grad(-144,-200,144,200,'#46577a','#ddd9e2','#9e9fbb','#fff5df','#545879','#d1d0d5')
  inner=grad(0,-180,0,166,'#ba905e','#fce7bc','#94633a') if right else grad(0,-186,0,174,'#464865','#89b7ba','#357d82')
  for radius,fill,line,wt in [(216,'#ae9c91',None,1),(213,steel if right else silver,N,2.4),(205,'#fff4dc',N,1.9),(198,silver if right else steel,N,1.8),(189,inner,N,2.2),(171,'#ebdeca' if right else '#85acb0','#4c495e',2.3)]:
   ellipse(c,0,0,radius,radius,fill,line,wt)
  for i in range(120):
   a=i*pi/60;r=198 if i%5 else 195
   c.drawLine(r*cos(a),r*sin(a),206*cos(a),206*sin(a),pen(N,1.15 if i%5 else 1.8))
  for i in [-1,1]:
   x=211*i
   ellipse(c,x,0,14,23,grad(x-12,-17,x+12,17,'#575d78','#eee4d3','#a79c92','#5c607d'),N,2)
   ellipse(c,x,0,7,8,'#fff5db',N,1.7)
   c.drawLine(x-3,3,x+3,-3,pen('#74657a',1.25))
  for rr,a1,sw in [(182,186,84),(185,215,63),(208,175,91),(177,24,48),(210,82,46)]:
   c.drawArc(sk.Rect.MakeLTRB(-rr,-rr,rr,rr),a1,sw,False,pen(W,1.45))
  if right:
   for j in range(-10,11):
    r=math.sqrt(160**2-(15*j)**2)
    c.drawLine(-r,j*15,r,j*15,pen('#d7cab7',.88))
 return layer(None,(-230,-220,231,221),draw,4)
def tank(b,x,y,right):b.alpha_composite(casting(right),(x-230,y-220))
def oval(b,x,y,u,v,fill=None,o=N,w=2):
 def draw(c):
  tone=fill
  if fill=='#c6cbce':tone=grad(x-u,y-v,x+u,y+v,'#55567c','#f2ecde','#b8bfcb','#797f96')
  if fill=='#7c8290':tone=grad(x-16,y-29,x+11,y+31,'#3f415e','#778499','#abb7c7','#777d8e')
  ellipse(c,x,y,u,v,tone,o,w)
 layer(b,(x-u-4,y-v-4,x+u+5,y+v+5),draw,4 if u<120 else 2)
def line(b,l,color=N,w=2):
 x,y=l[0];u,v=l[1]
 if w==1:return ImageDraw.Draw(b).line(l,color,w)
 def draw(c):c.drawLine(x,y,u,v,pen(color,w))
 layer(b,(min(x,u)-w,min(y,v)-w,max(x,u)+w+1,max(y,v)+w+1),draw)
def pointer(b,x,y,ang=0,k=1):
 def draw(c):
  c.translate(x,y);c.rotate(ang);c.scale(k,k)
  path=sk.Path();path.moveTo(0,0)
  for i,j in [(34,37),(17,35),(25,57),(15,61),(7,39),(-5,50)]:path.lineTo(i,j)
  path.close();c.drawPath(path,pen(W));c.drawPath(path,pen(N,2.85))
 layer(b,(x-75,y-75,x+75,y+75),draw)
def build():
 old=e.getscene(7);new=e.getscene(7)
 for g in [old,new]:
  # Keep the R5 reflection, typography, hand, clock and every dispersion particle from the native plate.
  g.memory=lambda *args:None
  g.opening_wipe=lambda:[I.new('RGBA',(1280,720))]*23
 new.tank=tank;new.el=oval;new.ln=line;new.pointer=pointer
 for f,z in native(7,6500,6634):
  if f<6502:yield f,z;continue
  base=np.asarray(old.water(f,None))[:,:,:3];hi=np.asarray(new.water(f,None))[:,:,:3]
  patch=np.any(hi!=base,axis=2)
  # R5's first 46 frames include the outgoing miniature over the incoming wipe and a caption strip.
  if f<=6545:
   x=round(364+23*old.q(f,6500,6522))
   yy,xx=np.ogrid[:720,:1280]
   mask=np.hypot(xx-x,yy-346)
   delta=cv.absdiff(base,z).astype(np.float32).mean(axis=2)
   patch&=(yy>97)&(yy<585)&(mask>163)|(delta<12)
   if f<6523:
    rad=round(10+1580*old.q(f,6500,6523));xc=round(55+330*old.q(f,6500,6523))
    patch&=np.hypot(xx-xc,yy-350)<=rad-4
   patch&=(yy>100)
  patch[:98]=False
  z[patch]=hi[patch]
  if f==6634:
   bg=frame(7,6635)
   # Match the clean R5 plate used for the first exposure of the grid.
   bg[patch]=hi[patch];checktile(bg,'instrument')
  yield f,z
if __name__=='__main__':
 if 'bake' in sys.argv:renderpatch('VII_rims',6500,6634,build(),[6506,6513,6525,6545,6546,6588,6610,6634])
 else:
  for f,z in build():
   if f in (6506,6513,6525,6545,6546,6588,6610,6634):checktile(z,'v'+str(f))

