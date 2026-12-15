from press import *
from key import lever,metal,wheel
from cuts import seal,spray
def turn(f):
 j=f-5890;t=j/25;u=q(j,0,16);v=q(j,10,25)
 pic('bed');grid()
 for i in range(9):
  x=i*177-140+75*t
  line(x,0,x+340,720,a(V,.36),4)
 for i in range(4):
  x=520+i*195;line(x,754,x+636,283,G,i+1)
 # One rigid transform for the whole plate and the ink register on it.
 ox=1020-406*u-180*v;oy=268-115*u+52*v
 rot=-6-14*u-6*v
 with tr(ox,oy,rot):
  edge=125
  box(-1950,-1400,3200,edge+1400,W)
  for k in range(18):line(-1660,edge-8-k*4,1500,edge-8-k*4,a(U,.09+k*.012),1)
  for k in range(5):
   word('FOR',-326+k*2,-106-k*2,1430,503,[G,V,W,W,D][k],'b')
  for i in [-1,1]:
   box(-1170,edge-26+i*4,2100,3,R)
  dot(0,0,100,W,G,5);dial(0,0,111,0,U)
  draw('M -103 0 Q 0 -119 103 0 Q 0 119 -103 0 Z',W,N,5)
  dot(0,0,51,U,N,6);tick(0,0,50,55,8,H,2,5,11);dot(0,0,37,N,G,2);dot(-12,-14,9,W)
  # Back of the sheet rises in perspective, creases and turns over.
  tilt=sin(pi*q(j,0,20));height=70+275*tilt+28*v
  sx=-1342+498*u;ex=441+490*u
  poly([(sx,edge),(ex,edge),(ex+85,edge+height*.7),(sx+203,edge+height+39)],a(K,.8))
  with project(1600,420,[(sx,edge),(ex,edge),(ex-150*tilt,edge+height*.58),(sx+176*tilt,edge+height)]):
   box(0,0,1600,420,grad(0,0,0,420,L,'#fcf4dc','#eee1d1','#aca4be',U),N,3)
   for i in range(35):line(0,248+i*4,1600,232+i*4,a(N,.32),1.5)
   for i in range(0,1600,9):line(i,402,i,391-(29 if i%45==0 else 0),L,2)
   for i in range(5):line(0,24+i*6,1600,24+i*6,U,2)
   poly([(1600,0),(1280,420),(1600,420)],grad(1280,330,1500,390,N,U,V),N,3)
  line(-1811,edge,1693,edge,L,9);line(-1811,edge-7,1693,edge-7,N,4)
  # A broad side of type is driven into the crease.
  # Large hinged corner visible on the underside, with foreshortened reverse register.
  h=135+251*tilt
  cp=-335+115*u
  tri=[(cp-532,edge+2),(cp+636,edge+2),(cp+156+310*u,edge+h+120)]
  poly([(x+12,y+25) for x,y in tri],a(K,.62))
  poly(tri,grad(0,edge,0,edge+h,L,W,'#e6d9ca','#9784b6'),N,3)
  with tr():
   crop(polygon(tri))
   for k in range(70):line(cp-568+k*20,edge,cp+243+k*8,edge+h+136,a(D,.28),1.3)
   arc(cp+162,edge+199,119,0,360,U,4)
   tick(cp+162,edge+199,109,96,0,R,2,4,26)
  cx=(640-ox+sin(radians(rot))*(edge+81+20*tilt))/cos(radians(rot))
  with tr(cx,edge+93+26*tilt):
   w=1097-51*u;h=132+20*q(j,10,14)
   box(-w/2-21,-h/2-14,w+42,h+28,N,G,2)
   word(S,9,8,w,h,V,'i');word(S,-4,-3,w,h,W,'i')
   if j>13:box(w*.272,h/2-4,w*.22,8,G)
 cursor(925-518*u-103*v,334+61*u-148*v,-21-38*u,1.52)
def pilaster(x,y,w,tip,starred,back):
 # Trapezoidal hand-engraved timbers. Top points converge to the underside of the desk.
 top=tip
 with project(200,680,[(top-w*.27,-92),(top+w*.27,-92),(x+w*.5,y),(x-w*.5,y)]):
  wood=grad(0,0,200,0,'#412237','#8f5048','#c57c53','#ecad6f','#814240','#351f36','#663442','#261e37')
  box(0,0,200,680,wood,N,11)
  for j in range(48):
   pts=[(6+j*4+sin(j*.78+k*.31)*2+6*sin(j*.39+1.3*k/21)*sin(k*.13),k*12) for k in range(58)]
   ln(pts,a(N if j%4 else L,.6),1 if j%5 else 2.25)
  for y0 in [261,421]:
   for z in range(5):oval(71,y0,4+3*z,20+7*z,None,a(K,.59),1.4)
  for y0 in [211,247,494,611,641]:
   box(-3,y0,206,19,metal(0,0,199,0),K,4)
   line(3,y0+3,197,y0+3,W,1.4)
  for u in [28,172]:bolt(u,221,9)
  box(-5,513,210,98,grad(0,0,205,0,N,D,'#8d64b5',D,N),N,4)
  box(0,520,199,83,None,L,1.5)
  for k in [18,182]:bolt(k,560,7)
  if starred:star(101,562,42)
  if back:box(0,0,200,680,a(N,.36))
 oval(x,y,w*.54,13,N,G,3)
def legs(f):
 j=f-5916;t=j/25;u=.29*t+.71*q(j,2,19);v=q(j,12,18)
 box(0,0,1280,720,grad(0,0,0,720,N,B,D,'#693885',N))
 for i in range(-18,20):
  line(630+i*19,296,640+i*138,720,a(H,.38),1)
 for i in range(15):
  y=394+338*(i/15)**2
  line(0,y,1280,y,a(G,.4),1)
 with tr(640,0,-2):
  for k in range(18):
   y=-75+k*15
   box(-830,y,1700,14,grad(0,y,0,y+14,K,'#4a3040','#92573e',K))
  for x in range(-840,751,205):
   box(x+45+186*(1-u),-30,54,205,N,G,2);bolt(x+72+186*(1-u),141,12)
 loc=[(605,455,165),(870,482,175),(305,653,268),(1194,686,284)]
 for k,(xx,y,w) in enumerate(loc):
  x=xx-225*u
  y+=18*u-9*sin(pi*u)
  oval(x+21,y,w*.67,21,a(N,.73))
  for l in range(8):
   yc=y+9+l*2
   line(x-54,yc,xx+123+108*u,yc-24-29*u-l*1.1,G if l%2 else L,4 if l==1 else 1.3)
  pilaster(x,y,w,645+(x-640)*.64,k==3,k<2)
  rng=random.Random(k)
  for m in range(26):
   s=(j/18+rng.random())%1
   px=x+29+s*rng.randint(111,391);py=y+7-s*(1-s)*rng.randint(60,371)
   line(px,py,px+4+22*s,py+12*(s-.5),L,1.8)
  star(x+68,y-1,10+12*sin(pi*t)**2)
 with tr(631,295-68*u,-4):
  word(S,6,9,1200,161,None,'i',N,14)
  word(S,-4,1,1200,161,None,'i',G,6)
  word(S,0,0,1200,161,None,'i',W,4)
  if v:line(336,94,336+250*v,94,G,6)
 cursor(687-239*u,545+42*t,-48,1.61)
# Physical plate: coordinates 0..840 by 0..440. Fixed gaze, fixed printed key.
def plate(ghost=None):
 if ghost:
  box(0,0,840,440,ghost);return
 box(0,0,840,440,W,N,4)
 for d,c in [(6,R),(10,N),(17,R)]:box(d,d,840-2*d,440-2*d,None,c,1)
 for i in range(4):
  with tr(420,220,0,(-1)**(i%2),(-1)**(i//2)):
   cross(384,184,12)
   for j in range(32):line(191+6*j,199,191+6*j,193-5*(j%5==0),U,.9)
 for j in range(6):
  arc(424,232,222+j*6,-159,141,a(R,.31),1)
 pic('dial0',172,0,638,359)
 pic('argon',185,12,548,375)
 with tr():
  clip(0,311,840,129)
  box(12,311,816,116,grad(0,311,0,434,'#623849','#af7259','#76423e',N))
  for i in range(24):line(19,314+i*4,820,320+i*4,a(L,.36),1.3)
  for i in range(24):
   x=38+32*i
   box(x,327,28,23,D,N,2,3);line(x+4,332,x+21,332,H,2)
  for x in [33,807]:bolt(x,369,11)
 lever(420,331,0,.78)
 dot(473,337,5,N)
def drag(f):
 j=f-5942;t=j/25;u=q(j,0,16)*.7+t*.3
 box(0,0,1280,720,N);grid()
 for i in range(4):
  with tr(-111,103+i*88,21):
   for k in range(7):line(0,k*5,1600,k*5,G if k in [0,6] else U,3)
 dial(247,310,419,75*t,V)
 x=896+79*u;y=335+130*u;r=6+11*u
 sc=1.26-.11*u
 with tr(x,y,r,sc):
  with tr(-420,-250):
   for k,c in [(44,V),(26,G),(18,N)]:
    with tr(-k,-k*.43):plate(c)
   plate()
 for i in range(3):
  with tr(301+36*i-109*u,190+i*54,-9):
   word('SEARCHING',0,0,838,168,None,'i',a(V,.46),2.4)
 with tr(368+6*u,167+61*u,-9):
  for dx,dy,c in [(34,29,G),(-18,12,V),(0,0,W)]:
   word('SEARCHING',dx+20,dy,690,157,c,'i',N,3)
   word('FOR',dx,dy+199,613,201,c,'b',N,4)
  line(-301,314,289,314,G,5)
  for k in range(43):line(-274+13*k,324,-274+13*k,330+(k%6==0)*9,V,1.5)
 ax=746-116*u;ay=474+60*u
 if j>=21:
  for k in [-1,1]:
   x0=0 if k<0 else 1280
   line(x0,595 if k<0 else 422,x0-k*167*q(j,20,25),578 if k<0 else 464,G,2)
 cursor(ax,ay,-16,1.63)
if __name__=='__main__':
 sample(lambda f:turn(f) if f<5916 else legs(f) if f<5942 else drag(f),[5890,5896,5904,5915,5916,5923,5930,5941,5942,5947,5956,5967],'last3',3,480)
