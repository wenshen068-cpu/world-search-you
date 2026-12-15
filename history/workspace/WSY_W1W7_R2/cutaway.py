"""Matched section through an opaque grilled cover. Split the panels around a constant-aspect instrument."""
from pen import *
import inspect
c=module('kitchen',PRE/'76/render.py')
ink=module('thermal',OLD/'imprint.py')
RANGES=[(3200,3223),(3279,3290)]
navy='#24233b';brown='#62303b';peach='#f5b484';crust='#904044';red='#c55a56';bone='#ffdeb0'
# Extract the source brass, pipes and indicators before the original squeezed transform.
fn=inspect.getsource(c.core)
prefix=fn[:fn.index(' w=max(2,round(940*t')].replace('def core(','def inner(').replace(" if f<=3216:ln(z,[0,500*t,940,500*t],V,3)","")
exec(prefix+'\n return z,mask\n',c.__dict__)
exec('def mouse(b,f):\n end=prog(f,3278,3289);x=542-round(82*end)\n'+fn[fn.index(' if 3200<=f<3253:arrow'):],c.__dict__)
@cache(2)
def door(s):
 # Match the previous cut's upper crust exactly, then line the new inner edge with laminae.
 z=I.new('RGBA',(600,404));c.fillet(z,300,182,241,132,3)
 return z.crop((300 if s>0 else 44,0,556 if s>0 else 300,404))
@cache(2)
def sliceplate(s):
 p=Page(96,356,3,48,166)
 with p.tr(0,0,sx=s,sy=1):
  p.p([(-35,-116),(12,-122),(21,-112),(21,136),(13,160),(-35,157)],grad(-37,0,20,0,brown,red,brown),K,3)
  p.r(-31,-115,39,266,peach,K,2,6)
  p.r(-26,-106,30,251,grad(-28,0,4,0,crust,'#ffbc92','#ca6965',crust),brown,1,6)
  for j in range(51):
   y=-104+j*4.8
   d=min(7,j*.51,(50-j)*.51)
   p.l([(-24,y),(-16,y+d,-9,y+d,0,y+2)],'#ffe0b4' if j%4 else '#a24443',1)
  for j in range(9):
   y=-93+j*28
   p.l([(12,y),(17,y+8)],K,1.6)
   p.d(-11,y,2.4,brown,L,.6)
  p.l([(-34,-111),(-34,147)],bone,1.7)
 return p.done()
def hull(b,f,cx,cy,span,s):
 k=q(f,3201,3215)
 wide=round(238*(1-k*.89))
 height=round(402*(1+.25*k))
 offset=round(span)
 w=round(wide*(1-q(f,3213,3219)))
 if w<=0:return
 mask=door(s)
 # The outer lid rolls outward about a vertical hinge. The exposed side shows increasing thickness.
 z=mask.resize((w,height),I.Resampling.LANCZOS)
 x=round(cx+s*offset)-(w if s<0 else 0);y=round(cy-height*.488)
 sh=tinted(z,'#48203b',.34,4.2)
 c.put(b,sh,x+6,y+8)
 c.put(b,z,x,y)
 d=q(f,3199,3207)*(1-q(f,3213,3219))
 if d>.005:
  rim=sliceplate(s)
  rw=max(2,round(82*d));rh=round(height*.86)
  c.put(b,rim.resize((rw,rh),I.Resampling.LANCZOS),cx+s*offset-rw*.5,cy-rh*.49)
def aperture(a,f,x,y,r):
 if f<=3279 or f>=3289:return
 p=Page(500,500,3,250,250)
 k=q(f,3279,3287)
 edge=181
 # Twelve overlapping iris leaves close around the square that the cursor lifted out.
 outer=sk.Path();outer.addCircle(0,0,edge)
 with p.clip(outer):
  with p.tr(0,0,-100*k):
   for j in range(12):
    with p.tr(0,0,j*30):
     d=r*1.04
     p.p([(d,0),(d*.89,d*.42,193,141,227,159),(259,158),(272,16),(209,-149),(d,0)],grad(r,0,200,0,'#693448' if j%2 else '#8b4248','#be7666','#473043'),navy,1.1)
   for j in range(12):
    with p.tr(0,0,j*30):
     p.l([(r,0),(.98*r,-23,165,-95,193,-130)],bone,1.35)
     for i in range(1,4):p.l([(r+8,3*i),(r+12,-21+3*i,164,-91+5*i,194,-127+5*i)],brown,.85)
 if r>=2:
  # restore the unoccluded centre, leaving the needle and nav markings in place
  disk=I.new('L',(500,500));ID.Draw(disk).ellipse((250-r,250-r,250+r,250+r),255)
  z=p.done();z.paste((0,0,0,0),(0,0,500,500),disk)
 else:z=p.done()
 c.put(a,z,x-250,y-250)
def apply(f,rgb):
 b=c.desk.copy();c.instruments(b,f)
 if f<3218:
  top=c.desk.crop((1013,128,1241,596))
  graphs=b.crop((1013,128,1241,596))
  b.paste(top,(1013,128))
  dx=round(228*(1-q(f,3210,3218)))
  if dx<228:b.paste(graphs.crop((0,0,228-dx,468)),(1013+dx,128))
 z,mask=c.inner(b,f)
 if f<3253:
  center=q(f,3199,3215)
  x=round(902-360*center-15*sin(pi*center));y=round(346+16*center)
  scale=.48+.52*q(f,3199,3214)
  opening=46+419*q(f,3200,3217)
  # Keep the original axis and gauge circular as the open area grows.
  tw,th=round(940*scale),round(500*scale)
  a=z.resize((tw,th),I.Resampling.LANCZOS)
  a.putalpha(mask.resize((tw,th),I.Resampling.LANCZOS))
  left=max(0,tw//2-round(opening));a=a.crop((left,0,tw-left,th))
  if f<=3216:
   p=Page(1020,420,2,510,210)
   for s in [-1,1]:
    for d in [-1,1]:
     xx=s*(opening+4);yy=d*(81+46*center)
     p.l([(0,yy),(xx,yy)],navy,10);p.l([(0,yy),(xx,yy)],peach,5);p.l([(0,yy-1.5),(xx,yy-1.5)],W,1)
     bolt(p,xx,yy,7)
   c.put(b,p.done(),x-510,y-210)
  c.put(b,a,x-tw//2+left,y-th//2)
  if f<3219:
   for s in [-1,1]:hull(b,f,x,y,opening,s)
  if f<3208:
   s=1-q(f,3200,3208)
   c.cap(b,420-260*(1-s),228-(1-s)*58,max(s,.06)*1.18,-70*(1-s))
  c.mouse(b,f)
 else:
  end=q(f,3278,3289);x=542-round(82*end)
  # Retract the instrument behind a pair of counter-sliding rails.
  width=round(470*(1-q(f,3279,3289)))
  z.putalpha(mask);c.put(b,z.crop((470-width,0,470+width,500)),x-width,112) if width else None
  if 3279<=f<=3283:
   patch=np.roll(np.array(b),542-x,axis=1);ink.specimen(min(3278,f),patch)
   b=I.fromarray(np.roll(patch,x-542,axis=1))
  if f<3289:
   old=b.copy();radius=185*(1-q(f,3278,3287))
   aperture(b,f,x,355,radius)
   if width<187:
    b.paste(old.crop((0,120,x-width,600)),(0,120));b.paste(old.crop((x+width,120,1280,600)),(x+width,120))
   p=Page(970,475,2,485,232)
   for s in [-1,1]:
    v=width*s;hh=32+183*q(f,3279,3285)
    p.r(v-4,-hh,8,hh*2,grad(v-5,0,v+5,0,brown,peach,brown),navy,1.45)
    for h in [-hh,0,hh]:bolt(p,v,h,6.5)
   c.put(b,p.done(),x-485,127)
  c.mouse(b,f)
 c.shell(b,f,'STEAK_LAB');c.singing(b,f)
 out=np.array(c.fx.clean(b))
 if 3216<=f<=3223:ink.specimen(f,out)
 rgb[76:622,:]=out[76:622,:]
 return rgb



