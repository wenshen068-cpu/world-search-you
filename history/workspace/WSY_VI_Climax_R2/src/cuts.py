"""Six hard cuts on the master song clock. No reference-video frame numbers."""
from press import *
from key import lever,wheel,metal
def ripples(x,y,r,t,c):
 for i in range(11):
  arc(x,y,r+i*5,13*i+20*t,133 if i%3 else 205,c,1 if i%3 else 2.7,r*.49+i*2)
def spray(x,y,t,col,seed=12,n=55,w=1):
 g=random.Random(seed)
 if t<=0:return
 for j in range(n):
  ang=g.uniform(0,360);r=g.uniform(124,890)*t
  dx,dy=pol(x,y,r,ang);dy+=143*t*t
  s=g.uniform(.8,10)*w*(1.3-t*.48)
  with tr(dx,dy,ang):
   oval(0,0,s*g.uniform(1,3.9),s,col)
   if j%3==0:poly([(0,s*.8),(-60*w,0),(0,-s*.8)],col)
def stain(x,y,rx,ry,t,c):
 g=random.Random(101)
 with tr(x,y,-13,max(.003,rx),max(.003,ry)):
  p=sk.Path().moveTo(1,0)
  for i in range(34):
   ang=i*360/34;d=360/34
   u=g.uniform(1.02,1.21) if i%3 else g.uniform(1.28,1.63)
   l=1 if i==33 else g.uniform(.86,1.11)
   p.cubicTo(*pol(0,0,.96,ang+d*.41),*pol(0,0,u+.08*sin(i+t*6),ang+d*.49),*pol(0,0,l,ang+d))
  path(p,c)
def kiss(f):
 j=f-5810;t=j/25;slam=q(j,0,9);bounce=q(j,9,19);v=q(j,6,20);s=sat((j-7)/18)**.68
 box(0,0,1280,720,W);grid(False)
 dial(690,463,420,4+19*t,a(U,.36))
 for i in range(32):
  x=66*i-160+70*t;line(x,0,x-308,710,a(U,.1),i%4+1)
 kx=1050-408*slam+243*bounce;ky=265+250*slam-103*bounce
 with tr(0,0):
  stain(617,482,92+748*v,92+263*v,t,U)
  stain(617,487,88+732*v,88+245*v,t,N)
  spray(611,454,s,N,23,88)
  if j<=8:
   dot(611,433,96,N);arc(611,433,78,197,48,V,9);dot(581,383,14,W);dot(565,399,5,W)
  ripples(616,511,87+272*v,t,a(V,.87))
  for i in range(9):
   dx=531+i*10
   line(dx,531,dx+(400+i*12)*s,486-77*s+i*10,a(L,.74*s),1.5)
 for i in range(3):
  if 1<=j<=10:
   with tr(kx+114*(i+1),ky-86*(i+1),31):
    box(-277,-330,514,295,a([G,V,U][i],.48),None,1,45)
 lever(kx,ky,32-21*slam+14*bounce,4.44)
 spray(625,485,s,N,83,28,.55)
 y=139+38*slam-60*bounce+6*t
 with tr(640,y,-5+2*slam):
  for k,c in [(-9,V),(13,G),(4,N)]:
   word(S,k,8 if k!=4 else 0,1195,155,c,'i',N,4)
  word(S,0,0,1195,155,W,'i',N,2.6)
  if j>=14:box(321,96,280*q(j,13,17),8,G)
 x=380-256*q(j,0,10);y=469+106*q(j,0,11)
 cursor(x,y,-36+20*slam,2.03)
 if j>=14:
  rr=q(j,13,25);x=mix(490,268,rr);y=mix(460,550,rr)
  dot(x,y,25+46*rr,N,G,4);arc(x,y,16+33*rr,205,70,W,5)
def seal(x,y,r,t=0):
 dot(x+14,y+8,r,V);dot(x-7,y-9,r,G);dot(x,y,r,N,W,3)
 dial(x,y,r*.98,t,L);tick(x,y,r*.6,80,-t,H,1.6,4,12)
 dot(x,y,r*.425,D,G,3);dot(x,y,r*.34,N);dot(x-.12*r,y-.14*r,r*.087,W)
def roller(f):
 j=f-5836;t=j/25;roll=q(j,0,20);v=q(j,11,17)
 box(0,0,1280,720,N);grid()
 for x,y,cl in [(1020,330,U),(250,601,D)]:
  stain(x,y,727,301,t,cl)
 for i in range(33):
  x=i*58+((j*13)%58);line(x,-40,x-495,760,a(H,.26),i%5*.55+.8)
 spray(420,520,.55+.4*t,V,8,46,1.15)
 seal(272,552,149+26*t,36*t)
 with tr(641,338,-21):
  for i in range(8):
   y=110+35*i
   box(-915,y,1770,20,a(G if i%3 else V,.53))
  for i in range(2):
   word(S,-18+i*31,219+i*13,1247,132,[V,G][i],'i')
  p=106-122*roll-74*t
  with tr(0,p):
   for offs,col in [(41,N),(26,V),(11,L)]:
    box(-924,-173+offs,1850,318,col)
   box(-942,-188,1888,345,grad(0,-189,0,162,'#442135','#ac5627',G,L,'#fff5b7','#d68b32','#834120','#522339',G),K,6)
   line(-910,-172,930,-172,L,6)
   line(-941,-154,943,-154,N,2)
   for m in range(66):
    y=-164+m*4.7
    line(-910,y,910,y,a(L if m%4 else K,.29),1.1)
   for m in [-1,1]:
    for d in [0,19,29,58]:
     x=m*(644+d);box(x-6,-188,12,345,grad(0,-188,0,157,N,U,H,N,D),K,2)
    for n in range(6):bolt(m*687,n*49-146,9)
   with tr(0,-43+49*roll+34*t):
    for k,c in [(10,'#532537'),(6,L),(2,R),(0,N)]:
     word(S,k,k-12,1146,128+16*sin(pi*t),c,'b',N,2)
    box(326,73,282*max(v,.001),7,W)
   for l in range(2):
    y=-141+((t*188+150*l)%278)
    box(-777,y,1577,10,a(W,.17))
   for m in range(-38,39):line(m*19,-169,m*19,-161+8*(m%5==0),N,1.4)
  for i in range(3):line(-870,p+169+i*5,862,p+169+i*5,[L,G,V][i],3)
 # Fresh wet medallion travels down the back side of the roller.
 x=720-247*q(j,12,25);y=597-40*t
 if j>11:seal(x,y,16+117*v,j*3)
 cursor(97+270*t*t,506+118*t+62*sin(pi*t),-21,1.57)
def eye(f):
 j=f-5862;t=j/27;u=q(j,0,14);pin=q(j,12,18);whip=q(j,18,27)
 x=635+385*whip;y=407-139*whip
 box(0,0,1280,720,P);grid(False)
 with tr(x,y,-4+4*u,1+.29*whip):
  for i in range(16):
   arc(0,0,252+i*16,-90+76*t+i*4,132,a(R,.32),1.4)
  for k,c in [(23,G),(-10,V),(0,D)]:
   word('F',-419+k,0,359,523,c,'b')
   word('R',424+k,0,388,523,c,'b')
   oval(k,0,232,268,c)
  word('SEARCHING',-2,-326,1174,69,N,'b')
  oval(0,0,133,181,W,N,3)
  rr=292-167*pin
  dial(0,0,rr,j*4,G if j<16 else R)
  tick(0,0,rr*.82,144,-j*5,N,1.45,6,19)
  for k in range(12):
   ang=k*30+j*3
   arc(0,0,rr-42,ang,19,G if k%2 else V,5)
  if pin>0:
   with tr(0,0,0,1,max(.07,1-.88*sin(pi*pin))):
    draw('M -143 0 Q -6 -135 143 0 Q -13 143 -143 0 Z',W,N,6)
    dot(0,0,65,U,N,5);tick(0,0,62,55,8,H,2,5,15)
  with tr(-173*(1-u),133*(1-u)-135*sin(pi*u)):
   dot(0,0,63-18*pin,N,G,3)
   dot(-15,-17,11,W);dot(11,9,3,H)
  for i in [-1,1]:
   with tr(0,0,i*90):
    line(0,rr-13,0,rr+47,G,3)
    poly([(0,rr-23),(-10,rr-2),(10,rr-2)],G)
 cursor(370+266*u+289*whip,576-91*u-151*whip,-28,1.44)
if __name__=='__main__':
 sample(lambda f:kiss(f) if f<5836 else roller(f) if f<5862 else eye(f),[5810,5817,5824,5835,5836,5845,5850,5861,5862,5874,5880,5889],'first3',3,476)
