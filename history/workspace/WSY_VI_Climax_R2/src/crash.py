"""The plate jams. The lead type remains in screen space throughout the reverse run."""
from press import *
from key import wheel,metal
from fold import plate
AX,AY=1084,510
CX,CY=640,470
def streak(f,t):
 g=random.Random(741)
 for i in range(125):
  x,y=g.choice([(0,g.uniform(0,720)),(1280,g.uniform(0,720)),(g.uniform(0,1280),0),(g.uniform(0,1280),720)])
  r=g.uniform(.036,.26)*t
  u=((f*g.uniform(.03,.079)+i)%1)*.07
  x1,y1=mix(x,640,u),mix(y,470,u)
  line(x1,y1,mix(x,640,u+r),mix(y,470,u+r),a([W,G,H,V][i%4],g.uniform(.22,.86)),g.uniform(.7,3.6))
def lead(f,click=True):
 # A single contour for face and bevel. At y=510 the last ink in R is x=1084.
 p=ink(S,CX,CY,896,106,'b')
 with tr(7,14):path(p,K,K,17)
 with tr(3,10):path(p,G,N,12);path(p,None,G,7)
 with tr(-3,5):path(p,U,N,8)
 path(p,grad(0,416,0,524,'#fffdf6',W,'#f3e4c7','#e2bf86'),N,5)
 path(p,None,'#fff3d6',1.1)
 if click:cursor(AX,AY,-47+3*sin((min(6094,f)-6009)*.19),1.36,True)
def shrap(x,y,t,n,seed,clrs=(G,V,W),force=1):
 g=random.Random(seed)
 for k in range(n):
  ang=g.uniform(0,360);r=g.uniform(85,721)*t*force
  X,Y=pol(x,y,r,ang);Y+=60*t*t
  w=g.uniform(2,16)
  with tr(X,Y,ang+120*t):
   poly([(-w,-.6*w),(1.9*w,-.16*w),(w*.4,.81*w),(-.6*w,.3*w)],clrs[k%len(clrs)],K,1)
  if k%2==0:line(X,Y,mix(X,x,.24),mix(Y,y,.24),clrs[k%len(clrs)],1.75)
def haul(f):
 j=f-5968;t=q(j,0,10);kick=q(j,11,17);snap=q(j,10,14);u=q(j,33,40);d=q(j,44,50)
 cx=seq(j,0,733,10,502,12,502,16,679,19,640)
 ay=304;ax=seq(j,0,604,10,434,12,434,18,572)
 cy=208;sz=.858
 if f>=6009:ax,ay=AX,AY
 # Everything on the press stops on 5987. Only the free cursor starts towards the R.
 with tr(640,375,0,1+.88*d):
  with tr(-640,-375):
   pic('bed')
   for k in range(2):
    y=89+k*224
    box(54,y,1172,33,metal(0,y,0,33),N,3)
    for m in range(86):line(65+m*13.5,y+5,65+m*13.5,y+17+(m%5==0)*7,N,1)
   for x in [117,1163]:
    box(x-16,59,32,305,U,N,4)
    for k in range(16):line(x-11,68+k*18,x+11,81+k*18,G,5)
    for y in [62,348]:bolt(x,y,13)
   ang=10*(1-t)-4*sin(pi*kick)
   with tr(cx,cy,ang,sz):
    with tr(-420,-220):
     delta=5+52*sin(pi*snap)
     for dx,col in [(delta,V),(-delta,G)]:
      with tr(dx,dx*.39):plate(col)
     plate()
     if 9<=j<=15:
      for k in range(14):
       y=(38*k+j*16)%420;z=1+6*sin(pi*snap)
       box(0,y,840,z,a([V,G,N][k%3],.52))
       with tr((1-2*(k%2))*delta,0):
        clip(0,y+z,840,8+4*(k%4));plate()
   for side in [-1,1]:
    s=side
    px=cx+s*(415+kick*136);py=cy+s*(63*(1-t)+70*kick)
    with tr(px,py,s*kick*37+ang, -s,1):
     pic('claw',-42,-130,155,260)
     bolt(0,0,19)
    if j<=17:
     x1=ax+sin(radians(21))*73;y1=ay+cos(radians(21))*73
     X=mix(x1,px,kick);Y=mix(y1,py,kick)-sin(pi*kick)*84*s
     pts=[(px,py),(X,Y)]
     for w,c in [(10,N),(5.3,G),(1.7,W)]:ln(pts,c,w)
     dot(X,Y,7,G,N,2)
    if 10<=j<19:shrap(140 if s==-1 else 1005,212,q(j,9,19)**.56,54,90+s)
   if 10<=j<=14:
    for k in range(10):
     box(0,67*k+18*(j%2),1280,2+(k%3)*2,a([G,H,V][k%3],.84))
    for k in range(6):arc(131,197,102+32*k,278,156,G,3.6)
 if j<=17:
  for k,c in [(12,G),(-12,V),(0,W)]:word('A-Ah',640+k,547+k*.63,738,205,c,'b',N,4)
 else:lead(f,f>=6009)
 if j<41:
  cursor(mix(ax,AX+30,u),mix(ay,AY+22,u)-119*sin(pi*u),-21-26*u,1.35+.27*u)
 else:
  word("I'M",640,636,208,74,W,'b',N,3)
  if d:streak(f,.6*d)
def machine(f,t,b,z):
 box(0,0,1280,720,N);grid()
 # 5 x 8. A single dark kerf down the middle. The press bends in depth, with no door travel.
 s=.82+.27*t+.071*b
 with tr(640,470,0,s):
  for row in range(5):
   for col in range(8):
    n=col-3.5;sign=copysign(1,n);m=row-3
    h=140;w=156;strain=b*exp(-(.38*n)**2-(.74*m)**2)
    x=n*(w+2)+sign*6;y=m*(h+3)
    if z:
     theta=degrees(atan2(y,x))+17*sin(row*2+col)
     x,y=pol(x,y,134+107*abs(sin(row*4+col)),theta)
    x-=sign*4*strain
    y+=strain*(55 if m>=0 else -89)
    with tr(x,y,n*-9.7*strain+(41*sin(col*2+row*5) if z else 0),1+.011*b,1-.24*strain):
     box(-w/2,-h/2,w,h,N,G if col in (3,4) else A,2)
     box(-76,-68,152,136,D)
     pic('m'+str((row+col)%4)+str(((f//2)+row+col)%4),-73,-65,146,119)
     for i in range(10):box(-69+14*i,55,10,7,G if i%3 else V)
     if col in (3,4):
      box(-sign*74-6,-67,12,134,G,K,2)
      for k in range(5):bolt(-sign*74,-50+25*k,4)
     if strain>.09:
      box(-75,-68,150,136,a(G,.28*strain))
      ln([(-75,-66),(-7,-66+15*strain),(75,-66)],L,3)
  for side in [-1,1]:
   for yy in [-68,67]:
    for i in range(4):
     d=side*(56+i*94);p=b*(1-.21*i)
     with tr(d,yy*(1-.46*p),side*p*16):
      box(-45,-7,90,17,metal(0,-7,0,17),N,3)
      for k in range(6):box(-43+k*15,-24 if yy>0 else 7,11,18,G,K,2)
 if z:shrap(620,474,.87,149,22)
def rim(t,b,z):
 # Ring under axial load. Most deflection occurs on the two short portions bearing on the type.
 s=.65+.35*t+.16*b
 with tr(640,435,0,s):
  dot(0,0,359,N,G,3)
  for r,c,w in [(280,V,1.5),(250,A,2),(212,G,1),(160,U,2),(80,A,2)]:dot(0,0,r,None,c,w)
  for k in range(18):
   theta=k*20-90-48*(1-t)
   with tr(0,0,theta):
    line(0,0,362,0,a(H,.35),1.1)
    box(238,-17,42,34,B,H,1.5)
    with tr(259,0,-theta):tag(['18','H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl'][k],0,0,15,W)
  tick(0,0,286,216,7,G,1.5,6,20)
  for k in range(6):
   arc(0,0,213-k*8,-160+t*167,50-k*3,V,5)
  for i in range(18):
   phase=i*20-100+(1-t)*-48
   dx,dy=pol(0,0,155+(i*59)%192 if z else 0,phase)
   with tr(dx,dy,24*sin(i*3) if z else 0):
    def pos(th,d):
     v=radians(th);return ((323+d)*cos(v)*(1-b*.394*exp(-((sin(v)-.078)/.288)**2)),(323+d)*sin(v))
    def edge(d):return [pos(phase+j,d) for j in range(21)]
    poly(edge(39)+edge(-28)[::-1],metal(-330,0,660,0) if i%2 else G,N,4)
    for d,c,w in [(-26,W,3),(-14,N,6),(20,N,7),(30,L,3)]:ln(edge(d),c,w)
    for k in (2,18):bolt(*pos(phase+k,4),9)
    x,y=pos(phase+10,4);dot(x,y,21,D,N,3);tag(f'{18 if i==0 else i:02}',x,y,13,L)
  if not z:
   box(-100,-224,200,150,B,L,3,10);box(-92,-217,184,135,N,V,2,6)
   word('18',0,-159,131,96,W,'b')
   for side in [-1,1]:
    for k in range(3):
     with tr(side*(148+k*33),-88-k*11,side*(9+12*b)):
      box(-12,-16,24,66,V,N,2)
 if z:shrap(640,470,.92,128,17)
def radar(f,t,b,z):
 box(0,0,1280,720,grad(0,0,1280,720,D,N,D))
 grid(True,50,int(50*t))
 dial(640,470,493+101*t,25*t,H)
 for k in range(2):arc(640,470,500+k*43,30+98*t,120,G,4)
 for i in range(8):
  for k in [-1,1]:
   x=640+k*(495+i%2*58);y=96+i*66
   box(x-25,y-25,50,50,B,V,2)
   tag(['Li','Be','C','F','Na','Si','P','Cl'][i],x,y,22,H)
 rim(t,b,z)
def lens(f,t,b,z):
 box(0,0,1280,720,N)
 if z:
  box(0,0,1280,720,'#ede4d7')
  g=random.Random(49)
  for i in range(49):
   r=g.uniform(174,677);ang=i*137.5
   x,y=pol(640,446,r,ang)
   with tr(x,y,ang+g.uniform(-40,40)):
    poly([(-124,0),(83,-g.uniform(31,103)),(162,20),(-29,g.uniform(10,124))],grad(-99,0,138,24,N,U,A,H),N,3)
    line(-114,-1,118,11,W,3)
  shrap(640,430,.92,100,72)
  return
 r=301+96*t+31*b
 with tr(640,415,0,1+.19*b,1-.167*b):
  dot(0,0,r+27,rad(-88,-123,r*1.55,'#8097bf','#5d548e','#313855',N),K,4)
  # Curved reticle and the two chromatic edges are refracted through the same lens.
  with tr():
   crop(sk.Path().addCircle(0,0,r-3))
   for k in range(-8,9):
    pts=[]
    for j in range(-20,21):
     x=k*53;y=j*24;d=1+.4*(1-(x*x+y*y)/(r*r))+.15*b
     pts.append((x*d,y*d))
    ln(pts,a(H,.29),1.6);ln([(y,x) for x,y in pts],a(H,.23),1.6)
   for h in [17,35,46,62]:
    arc(0,0,r-h,197+7*b,64,a(W,.38),10 if h==35 else 4)
    arc(0,0,r-h,4+5*b,47,a(C,.44),7)
   for angle in [22,59]:
    with tr(-245+225*t,0,angle):
     box(-86,-533,72,1101,a(W,.11));box(6,-550,21,1100,a(W,.14))
   tag('world. search',0,-213,28,W)
   for k,c in [(-13,C),(15,V),(0,W)]:
    word('(you)',k*(.65+b),-102+36*b,428+63*t,139+19*t-26*b,c,'b',N if not k else c,3)
   for i in [-1,1]:
    with tr(i*(242+35*t),-101+36*b,0,-i,1):
     box(-12,-97,24,201,metal(-12,0,24,0),N,2)
     box(-13,-97,66,19,L,K,2);box(-13,84,66,20,G,K,2)
  for d,c,w in [(24,H,3),(15,N,13),(7,G,5),(0,W,3),(-9,N,4),(-17,H,2)]:dot(0,0,r+d,None,c,w)
  tick(0,0,r-16,180,4,F,1.2,10,21)
  for side in [-1,1]:
   ln([(r*side,0),(side*(r-69),-46),(side*264,-42)],K,19)
   ln([(r*side,0),(side*(r-69),-46),(side*264,-42)],L,11)
   bolt(side*264,-42,15)
   box(side*r-22,-22,44,44,D,L,2);bolt(side*r,0,14)
  if f>=6081:
   g=random.Random(37)
   for k in range(24):
    ang=15*k+g.uniform(-7,7);x,y=((-1)**k*125,1)
    pts=[(x,y)]
    m=q(f,6080+k%7,6092)
    for j in range(6):
     u,v=pol(x,y,m*(46+j*81),ang+g.uniform(-8,8))
     pts.append((u,v))
     if j in (1,3):
      line(u,v,*pol(u,v,m*81,ang+g.choice([-43,43])),W,1.35)
    ln(pts,N,4);ln(pts,W,1.95)
def barb(x,y,angle):
 with tr(x,y,angle):
  box(-61,-12,123,24,metal(-61,-10,120,17),N,4)
  for j in range(7):poly([(-59+j*17,-11),(-56+j*17,-30),(-46+j*17,-27),(-46+j*17,-11)],L,N,2)
  for d in [-47,46]:bolt(d,0,8)
def remnant(x,y,angle):
 with tr(x,y,angle):
  for r,c,w in [(118,N,37),(118,G,30),(118,N,16),(118,V,7),(132,W,3)]:arc(0,-114,r,36,99,c,w)
  for k in range(7):bolt(*pol(0,-114,118,41+k*14),6)
def run(f):
 i=0 if f<6044 else 1 if f<6070 else 2
 j=f-[6018,6044,6070][i];end=[25,25,23][i]
 t=q(j,0,11);b=q(j,7,end-1);z=j==end
 (machine,radar,lens)[i](f,t,b,z)
 streak(f,.72+.33*t+(.26 if z else 0))
 if b and not z:
  for k in [-1,1]:
   x=640+k*(250-52*b if i else 108)
   shrap(x,429,.37*b,23,47+k,(L,G,W))
   shrap(x,522,.25*b,12,83+k,(V,G,W))
 lead(f)
 if i==0 and not z:
  # Loaded combs are in front of the lead. Their tips catch in the upper and lower bevels.
  for sign in [-1,1]:
   for k in range(9):
    x=640+(k-4)*55;strain=b*exp(-((k-4)/2.2)**2)
    y=470+sign*(94-22*t-29*strain)
    with tr(x,y,sign*(k-4)*strain*17,1,sign):
     box(-26,0,52,13,metal(-26,0,52,10),K,2)
     for d in [-18,0,18]:
      poly([(d-6,0),(d-4,-13),(d+4,-13),(d+6,0)],L,N,2)
     bolt(0,7,4)
 if f>=6043:
  barb(503 if f<6093 else 139,521 if f<6093 else 244,-18 if f<6093 else 108)
  if f<6093:
   for j in range(4):line(478+j*18,493,486+j*18,509,N,2)
 if f>=6069:remnant(854 if f<6093 else 1127,409 if f<6093 else 188,13 if f<6093 else 112)
def release(f):
 if f==6111:
  # Match the existing next shot's marks and optical shell exactly.
  pic('join')
  with tr():
   clip(242,425,805,183);pic('board')
  with project(764,68,[(264,463),(1016,463),(1028,531),(252,531)]):
   box(0,0,764,68,N)
   word('return world.search(old_self);',382,34,686,34,W,'m')
  cursor(932,412,-35,1.13)
  return
 pic('board');bezel(f,'TWINS')
 if f>=6095:
  with tr(0,-70*(1-q(f,6106,6111))):
   cross(640,380,23)
   for j,pts in enumerate([[(640,380),(653,405),(685,351),(753,297),(859,224),(983,179),(1023,131)],[(640,380),(595,344),(559,353),(548,382),(574,410),(609,403),(638,383)]]):
    n=q(f,6094,6104-j*2)*6;k=int(n);pp=pts[:k+1]
    if k<6:pp.append(tuple(mix(x,y,n-k) for x,y in zip(pts[k],pts[k+1])))
    col=['#b66e27','#745182'][j]
    ln(pp,col,8);dot(*pp[-1],7,col)
    for p in pp[1:-1]:dot(*p,3,W)
 lead(f)
 if f>=6098:cap('My old' if f>=6104 else 'My',640,631,25)
if __name__=='__main__':
 sample(lambda f:haul(f) if f<6018 else run(f) if f<6094 else release(f),[5968,5975,5979,5982,5987,6006,6009,6017,6018,6033,6042,6043,6044,6058,6068,6069,6070,6084,6091,6093,6094,6099,6110,6111],'end',4,420)
