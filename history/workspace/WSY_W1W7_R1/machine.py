from wbase import *
import ast
RANGES=[(2055,2107)]
U='#fff4da';K='#181833';Y='#ffbc3d';V='#ae8cf3';L='#fce7ab';S='#6542a2'
# Reuse the exact path definition of the A23 metal type. Avoid its import-time I/O.
src=ast.parse((PRE/'75/render.py').read_text(encoding='utf-8-sig'))
paths=ast.literal_eval(next(t.value for t in src.body if isinstance(t,ast.Assign) and getattr(t.targets[0],'id','')=='paths'))
@cache(1)
def cast():
 m=I.new('L',(2356,416));d=ID.Draw(m);x=3
 for ch in 'SEARCHING':
  prev=None
  for p in paths[ch]:
   if p!=None and prev!=None:
    a,h=prev;u,v=p
    if a==u or h==v:
     dx=16 if a==u or h==v and abs(u-a)==78 else 0;dy=16 if h==v else 0
     d.rectangle(((x+min(a,u)-dx)*2.2,26+(min(h,v)-dy)*2,(x+max(a,u)+dx)*2.2,26+(max(h,v)+dy)*2),255)
    else:d.line(((x+a)*2.2,26+h*2,(x+u)*2.2,26+v*2),255,64)
   prev=p
  x+=125 if ch!='I' else 81
 mm=np.asarray(m.resize((1178,208),I.Resampling.LANCZOS))
 return cv.erode(mm,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))
def at(x,y,r,a):return (x+r*cos(a),y+r*sin(a))
def gear(p,x,y,r,n,a,C):
 pts=[at(x,y,r*v,a+(i+k)*2*pi/n) for i in range(n) for k,v in ((0,.795),(.1,1),(.52,1),(.6,.795))]
 p.poly(pts,K);p.dot(x,y,r*.65,C);p.dot(x,y,r*.49,K)
 for i in range(3):
  j=a+i*pi/3
  p.l([at(x,y,r*.57,j),at(x,y,-r*.57,j)],C,r*.13)
 p.dot(x,y,r*.24,Y,K,.75)
def rivet(p,x,y,c,t):
 p.dot(x,y,4,K,c,.95);p.l([at(x,y,2.2,t),at(x,y,-2.2,t)],c,1.2)
def casing(p,x,y,w,h,col):
 p.r(x,y,w,h,col,K,1,2);p.l([(x+1,y+h-2),(x+1,y+1),(x+w-1,y+1)],U,.9)
def route(p,pts,t,c,loop=0):
 ln=[hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:])]
 def pos(s):
  for a,b,d in zip(pts,pts[1:],ln):
   if s<=d:return tuple(x+(y-x)*s/d for x,y in zip(a,b))
   s-=d
  return pts[-1]
 p.l(pts,K,12);p.l(pts,c,9);p.l(pts,K,6)
 for d in np.arange(t%26,sum(ln),26):p.l([pos(d),pos(min(d+10,sum(ln)))],Y if loop else c,3.2)
def build(f):
 p=Pen(1178,208,3)
 t=f-2055;z=t*.24
 for i,ch in enumerate('SEARCHING'):
  p.o=(1.1*(3+125*i-44*(i>6)),13)
  C=U if i in [0,1,6,7,8] else V
  a=q(t,2.8*i-2,2.8*i+2)-q(t,2.8*i+4,2.8*i+9)
  c=Y if a>.38 else C
  if ch=='S':
   pts=[(103,24),(103,16),(17,16),(17,90),(103,90),(103,164),(17,164),(17,153)]
   route(p,pts,-t*6,c,1)
   for x,y in pts[1:-1]:rivet(p,x,y,U,z)
   for x,y in ((17,54),(103,127)):
    casing(p,x-10,y-14,20,28,K)
    for k in range(4):p.r(x-6,y-10+k*6,12,2,Y if (k-t//2)%4<2 else V)
  elif ch=='E':
   for k,y in enumerate([16,90,164]):
    w=[87,72,87][k];casing(p,16,y-10,w,20,K)
    for j in range(14):
     h=4+8*(j%5==0)
     p.r(20+j*(w-10)/14,y-h/2,1,h,C)
    x=26+(w-23)*(.5+.48*cos(z*.96+k*2))
    p.r(x-6,y-8,12,16,c,K,1);p.l([(x,y-6),(x,y+6)],K,2)
   for y in (53,127):gear(p,17,y,11,10,z,V)
  elif ch=='A':
   for d,x in enumerate([17,103]):
    casing(p,x-10,15,20,156,K)
    for j in range(24):
     y=20+j*6
     p.l([(x-7,y),(x+(0 if j%3 else 7),y)],C,.9)
    h=28+119*(.5+.48*sin(z+d*pi))
    p.r(x-8,h-5,16,10,Y)
    p.r(x-3,h-4,6,8,K)
   for y in [16,97]:
    route(p,[(17,y),(103,y)],t*4,c,1)
    for x in [17,103]:gear(p,x,y,12,10,z,C)
   p.poly([(47,97),(61,86),(75,97),(61,108)],K)
   p.poly([(53,97),(61,90),(69,97),(61,104)],Y)
  elif ch=='R':
   route(p,[(17,172),(17,16),(103,16),(103,89),(17,89)],t*5,C,1)
   route(p,[(60,89),(105,173)],t*4,c)
   for x,y in [(17,16),(103,16),(103,89),(17,89),(60,89),(101,165)]:
    gear(p,x,y,12.2,10,z*(1 if x<80 else -1),c)
   for j in range(5):p.r(7,126+j*5,20,2,K)
  elif ch=='C':
   pts=[(103,42),(103,16),(17,16),(17,164),(103,164),(103,139)]
   p.l(pts,K,3)
   for j in range(30):
    y=20+j*4.8
    p.l([(9,y),(27 if j%5==0 else 14,y)],K,1.25)
   h=28+123*(.5+.5*cos(z))
   p.poly([(28,h-7),(11,h),(28,h+7)],Y,K)
   for y in [16,164]:
    for j in range(9):p.dot(32+6.5*j,y,2.4,Y if j<t%11 else S,K)
   for x,y in pts[1:-1]:gear(p,x,y,11,9,z,V)
  elif ch=='H':
   for j,x in enumerate([17,103]):
    p.r(x-4,7,8,166,K);p.r(x-1,9,2,162,V)
    for s in [-1,1]:
     y=90+s*(45+20*cos(z+j*pi))
     casing(p,x-10,y-13,20,26,K)
     for n in range(4):p.r(x-7,y-8+n*5,14,2,c)
   route(p,[(17,90),(103,90)],t*5,V,1)
   for x in [17,103]:gear(p,x,90,12,10,z,c)
  elif ch=='I':
   for x in [30,42]:p.l([(x,16),(x,164)],K,2)
   for y in (16,164):
    p.r(5,y-6,62,12,K)
    for x in (13,58):rivet(p,x,y,U,z)
    gear(p,36,y,11,10,z,c)
   y=90+53*sin(z)
   casing(p,25,y-13,22,26,Y);p.r(28,y-8,16,16,K)
   p.poly([(30,y+4),(36,y-4),(42,y+4)],U)
  elif ch=='N':
   route(p,[(17,170),(17,16),(103,164),(103,10)],t*7,C,1)
   for x,y in [(17,16),(103,164)]:gear(p,x,y,12.6,11,-z,c)
   for x,y in [(17,124),(103,55)]:
    for j in range(7):p.l([(x-10,y+j*4),(x+10,y+j*4-5)],K,1)
  elif ch=='G':
   pts=[(103,40),(103,16),(17,16),(17,164),(103,164),(103,96),(66,96)]
   route(p,pts,t*7,C,1)
   for x,y in pts[1:-1]:gear(p,x,y,11,10,-z,c)
   for y in range(5):p.r(9,67+y*10,16,6,Y if (y-t//2)%6<3 else V,K)
   p.dot(71,96,9,K,U,1);p.dot(71,96,5,Y if t>=23 else C)
 return p.done()
def apply(f,rgb):
 if f<2055 or f>2107:return rgb
 gap=round(665*q(f,2084,2110))
 y=239 if f==2055 else 259 if f==2056 else 256
 a=np.array(build(f));m=cast()
 # A sequential bank of shutters exposes each machine, then the rack splits.
 xx=np.arange(1178)
 opening=cl((f-2055)/4)*.46+.54*np.clip(((f-2055)*56-xx+130)/175,0,1)
 close=1-q(f,2098,2107)
 a[:,:,3]=np.minimum(a[:,:,3],m)*opening*close*.91
 for l,r,sign in [(0,545,-1),(545,1178,1)]:
  x=51+l+gap*sign
  composite(rgb,I.fromarray(a[:,l:r]),x,y)
 if 2057<=f<=2089:
  # The flying index stops under AR before the word releases the central scanner.
  x=seq(f,2057,108,2064,453,2069,453,2083,1160,2089,1160)+gap*(1 if f>2075 else -1)
  d=seq(f,2057,0,2064,1,2069,1,2074,0)
  p=Pen(296,54,3,148,0)
  w=34+96*d
  p.l([(-w,2),(-w,12),(w,12),(w,2)],K,5)
  p.l([(-w,2),(-w,12),(w,12),(w,2)],Y,2.6)
  p.poly([(-9,13),(0,3),(9,13),(0,24)],Y,K,1.3);p.dot(0,13,3,K)
  composite(rgb,p.done(),x-148,y+198,q(f,2057,2060)*(1-q(f,2084,2089)))
 return rgb

