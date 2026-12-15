"""Load the split-flap carriage on four separate strokes, break the two ligatures on the drums."""
from pen import *
z=module('reg',PRE/'75/render.py')
RANGES=[(2382,2482)]
night='#10172d';blue='#526987';steel='#9faec7';Iv='#fff4d6';violet='#bd94ff';iris='#724ca4';gold='#ffb542';copper='#a15b27'
HITS=z.HITS
def shock(f):
 return sum(v*{0:1,1:-.57,2:.29,3:-.09}.get(f-a,0) for a,v in zip(HITS,(4,6,9,13)))
def state(f):
 # Two clear downbeats in the actual master. Stop the flywheel, hold, sever.
 pressure=.13*q(f,2380,2386)+.17*q(f,2398,2409)+.23*q(f,2417,2431)+.24*q(f,2435,2454)+.23*q(f,2456,2469)
 stall=q(f,2454,2469)
 s=1+.20*pressure+.32*stall+.032*q(f,2469,2473)
 s+=.0021*shock(f)
 cx=640-27*stall
 cy=360+shock(f)-13*stall
 if 2385<=f<2457:cx+=sin(f*2.55)*(pressure**2)*6
 if f>=2474:
  s=seq(f,2474,1.57,2475,1.41,2479,.953,2481,1.035,2484,1)
  cx=seq(f,2474,624,2475,673,2478,629,2481,645,2484,640)
  cy=seq(f,2474,323,2475,324,2479,466,2481,438,2484,446)
 return pressure,stall,s,round(cx),round(cy)
def bg(f,load,hold):
 cold=f>=2474
 tick=2464 if cold else min(f,2457)
 b=z.radial.copy();z.instrument(b,tick);z.sectors(b,tick);z.scope(b,tick)
 b=I.blend(b,z.sky,.45)
 for j in range(18):
  a=2*pi*j/18+.012*sin(tick*.36)
  z.ln(b,[z.polar(a,241),z.polar(a,253)],z.S,2)
 # Withdraw only the light behind the assembly. Leave the final state still.
 if not cold:
  b.paste(z.K,(0,0,1280,720),z.shade.point(lambda v:round(v*(load*.53+.34*hold))))
  if hold>.03:b=I.blend(b,I.new('RGB',(1280,720),z.K),.68*hold)
 else:
  b=I.blend(b,I.new('RGB',(1280,720),z.K),.62*(1-q(f,2474,2481)))
 return b
def bracket(p,x,y,u,load,f):
 # Proof roller through two thick nickel cheeks, with a violet winding spring.
 with p.tr(x,y,0,u,1):
  p.r(-34,-22,39,44,'#2c3a5b',steel,1.5,4)
  p.r(-24,-18,25,36,night,steel,1,2)
  for j in range(5):p.l([(-22+4*j,-14),(-17+4*j,14)],iris,1.8)
  p.d(0,0,16,night,steel,1.5);p.d(0,0,13,'#7a5cc1',night,1.6)
  p.d(0,0,10,night,Iv,1.2)
  for j in range(10):
   t=j*.628+load*17
   p.l([pol(0,0,7,t),pol(0,0,11,t)],gold,1.7)
  bolt(p,0,0,6)
def side(rgb,f,h,k,s,cx,cy,w,b):
 # Each strand is a physical line, with slack remaining after the first two beats.
 if f>=2483:return
 p=Page(1280,624,2,0,-42)
 hot=gold if f>=2430 else violet
 for sign in [-1,1]:
  for j in [-1,1]:
   x1=640+sign*596;y1=358+j*219
   x2=cx+sign*(w/2-6);y2=cy+j*(b/2-29*s)
   for i in range(3):
    stretch=1-q(f,2383,2454)
    yy=stretch*(51-i*14)+sin((f-2384)*.92+i)*4*stretch
    if f>=2474:
     r=q(f,2473,2479)
     x2=x2+(x1-x2)*r;y2+=(y1-y2)*r
     yy+=80*sin((f-2474)*1.37+i)*r
    xx=x1+sign*(x2-x1)*sign*.48
    yy1=y1+8*(i-1);yy2=y2+7*(i-1)
    points=[(x1,yy1),(xx,(yy1+yy2)*.5+yy, x2,yy2)]
    p.l(points,night,5.4)
    p.l(points,[steel,hot,steel][i],2.7)
    p.l(points,Iv,1)
   bracket(p,x1,y1,-sign,h,f)
   if f<2474:
    p.r(x2-10,y2-17,21,34,night,steel,1.6,4)
    for i in range(3):p.d(x2,y2+10*(i-1),3,hot)
 composite(rgb,p.done(),0,42,q(f,2382,2390)*(1-q(f,2476,2483)))
def warpboard(z0,w,b,h,hold,f):
 # The registration holes pull the corners outward. The middle of the board bows.
 a=np.asarray(z0)
 U=np.linspace(-1,1,w,dtype='f')[None,:];V=np.linspace(-1,1,b,dtype='f')[:,None]
 r=(3*h+8*hold+1.3*sin(f)*h)*(1-U**2)
 dX=-(7*h+6*hold)*U*(1-V**2)
 if f>=2474:
  j=f-2474;r=(1-U**2)*[-10,5,10,3,-4,1,0][min(6,j)]
  dX=dX*[-1.2,-.13,.7,.3,-.4,.22,0][min(6,j)]
 v=(V*(b/2+2)/(b/2-r)+1)*159.5
 u=(U+1)*359.5+dX
 return cv.remap(a,u,v,cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT,borderValue=(0,0,0,0))
def breach(p,f,x0,y0,h,phase):
 # The first gold braid frays while the last steel strand stays taut, then both ends spring away.
 left=27;right=691;cx=169
 for n in range(3):
  t=f-phase-(0 if n==1 else (-1 if n==2 else -2))
  yy=y0+(n-1)*3
  c=gold if n==1 else (Iv if f>2454 else '#a280e2')
  if t<0:
   r=1-q(f,2382,2458)
   sag=( (9+n*1.75)*sin(.7*f+n)+5 )*r
   pts=[(left,yy),(cx-70,yy+sag,cx,yy),(446,yy+sag*.7,right,yy)]
   p.l(pts,night,3.9);p.l(pts,c,1.85 if n==1 else 1.16)
   if f>=2450:
    j=cl((f-2450)/22);u=round(cx+(1-j)*(right-cx))
    p.l([(u-22,yy),(u,yy)],'#fffce8',2.4)
  elif t<7:
   for sign,end in [(-1,left),(1,right)]:
    width=(cx-end);ps=[]
    v=q(t,-1,6)
    for i in range(54):
     a=i/53
     x=end+width*a*(1-v)
     mag=sin(a*6+n*1.7+t*1.36)*min(45,25+t*8)*a*a
     y=yy+mag*sign
     ps.append((x,y))
    p.l(ps,night,3.3);p.l(ps,c,2.24 if n==1 else 1.72)
 if f<phase:
  # Center alignment shoe spreads at the steel stop.
  y=y0
  p.r(cx-12,y-6,24,12,night,steel,1,2)
  p.r(cx-9,y-4,18,8,gold if f>=2452 else '#6d54b3',None,1,2)
  for j in [-4,0,4]:p.l([(cx+j-2,y+3),(cx+j+2,y-3)],night,.95)
 for xx in [left,right]:
  if f<phase+4:bolt(p,xx,y0,5)
def board(f,h,hold):
 t=f if f<=2463 else 2463 if f<2474 else 2464
 z0=z.register(t).convert('RGBA')
 if f>=2474:
  # The zero slams back on its detent.
  if f<2478:
   z0.paste(z.flap('0',True),(62,159))
 if 2464<=f<2474:
  tile=z0.crop((62,159,147,259));z0.paste(tile.transform(tile.size,I.Transform.AFFINE,(1,0,0,0,1,1.2*sin(f*2)*(1-q(f,2464,2469))),I.Resampling.BICUBIC,fillcolor=z.N),(62,159))
 p=Page(720,320,2);p.r(1,1,718,318,None,steel if f<2452 else Iv,2)
 if f<=2480:
  breach(p,f,0,148,h,2474);breach(p,f,0,268,h,2474)
 if 2410<=f<2474:
  for j in [-1,1]:
   with p.tr(169,209,0,1,j):
    pad=12+19*q(f,2411,2455)
    p.r(-4,47-pad,8,pad,night,steel,1,1)
    for k in range(int(pad/3)):p.l([(-3,46-k*3),(3,44-k*3)],gold if f>2445 else violet,1.2)
    p.p([(-6,47-pad),(0,40-pad),(6,47-pad)],gold,night,1)
 if f>=2452 and f<2474:
  j=q(f,2452,2468)
  # Four load pins bottom out, then there is nowhere left to go.
  for i in range(4):
   p.r(324+i*48,288,37*j,10,gold if f<2469 else Iv)
  for x in [42,677]:
   for r in range(19):
    y=29+r*14
    if r/19<=j:p.d(19 if x==42 else 701,y,2.65,gold if r%4 else Iv)
 z0.alpha_composite(p.done())
 return z0
def apply(f,rgb):
 h,k,s,cx,cy=state(f);b=bg(f,h,k)
 if f<2386:z.locks(b,744-round(62*q(f,2382,2386)),344-round(62*q(f,2382,2386)),1)
 if f>=2478:
  for xx,sign in [(500,1),(780,-1)]:z.ear(b,xx,sign,round(2+25*q(f,2477,2485)))
 w=round(720*s);bh=round(320*s)
 if f>=2483:return rgb
 a=np.array(b)
 side(a,f,h,k,s,cx,cy,w,bh)
 panel=I.fromarray(warpboard(board(f,h,k),w,bh,h,k,f))
 x=cx-w//2;y=cy-bh//2
 # Two frames of segmented type impressions along the impact direction.
 shadow=tinted(panel,'#080b1c',.98)
 composite(a,shadow,x+7,y+10)
 if 2474<=f<=2476:
  for dx,dy in [(18,14),(33,22)]:composite(a,tinted(panel,'#8b68d4',.22),x+dx,y+dy)
 composite(a,panel,x,y)
 if 2471<=f<2482:
  part=Page(1240,586,2,-20,-54);rng=np.random.default_rng(701)
  for j in range(61):
   sy=148 if j%2 else 268
   age=f-(2474 if j%5 else 2472)-rng.uniform(-1,.1)
   vx=rng.uniform(-67,48);vy=rng.uniform(-37,37)
   if age<0:continue
   a1=1-q(age,1,7);length=a1*rng.uniform(3,17)
   px=323+age*vx;py=(310 if sy<200 else 479)+age*vy+age**2*2
   if length>0:
    part.l([(px,py),pol(px,py,length,atan2(vy,vx)+.45*age)],Iv if j%2 else gold,1.6*a1)
  composite(a,part.done(),20,54)
 rgb[42:667]=a[42:667]
 if f==2482:rgb[42:667]=np.array(z.last(2482))[42:667]
 return rgb


