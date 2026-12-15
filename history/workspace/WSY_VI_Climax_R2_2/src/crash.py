"""R2.2 • press, launch and rigid impacts. The R2.1 type outline also serves the frozen release."""
from press import *
import press
from key import metal
from fold import plate
from kinetics import motion
AX,AY=1084,510
CX,CY=640,470
def lead(f,click=True):
 # A single contour for face and bevel. At y=510 the last ink in R is x=1084.
 p=ink(S,CX,CY,896,106,'b')
 with tr(7,14):path(p,K,K,17)
 with tr(3,10):path(p,G,N,12);path(p,None,G,7)
 with tr(-3,5):path(p,U,N,8)
 path(p,grad(0,416,0,524,'#fffdf6',W,'#f3e4c7','#e2bf86'),N,5)
 path(p,None,'#fff3d6',1.1)
 if click:cursor(AX,AY,-47,1.36,True)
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
 if f>=6009:return launch(motion(f))
 j=f-5968;t=q(j,0,10);kick=q(j,11,17);snap=q(j,10,14);u=q(j,33,40)
 cx=seq(j,0,733,10,502,12,502,16,679,19,640)
 ay=304;ax=seq(j,0,604,10,434,12,434,18,572)
 cy=208;sz=.858
 # Everything on the press stops on 5987. Only the free cursor starts towards the R.
 with tr(640,375,0,1):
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
     if j in (9,14,15):
      for k in range(14):
       y=(38*k+j*16)%420;z=1+6*sin(pi*snap)
       box(0,y,840,z,a([V,G,N][k%3],.52))
       with tr((1-2*(k%2))*delta,0):
        clip(0,y+z,840,8+4*(k%4));plate()
   if 5978<=f<=5981:
    # Confine flying register marks and sheared plate fragments to the outside of the portrait.
    guard=sk.Path().addOval(rect(cx-188,20,244,222))
    press.b.clipPath(guard,sk.ClipOp.kDifference,True)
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
     if 5978<=f<=5981:
      for x in (0,1110):box(x,67*k+18*(j%2),170,2+(k%3)*2,a([G,H,V][k%3],.84))
     else:box(0,67*k+18*(j%2),1280,2+(k%3)*2,a([G,H,V][k%3],.84))
    for k in range(6):arc(131,197,102+32*k,278,156,G,3.6)
 if j<=17:
  for k,c in [(12,G),(-12,V),(0,W)]:word('A-Ah',640+k,547+k*.63,738,205,c,'b',N,4)
 else:lead(f,False)
 cursor(mix(ax,AX+30,u),mix(ay,AY+22,u)-119*sin(pi*u),-21-26*u,1.35+.27*u)

def barb(x,y,angle):
 with tr(x,y,angle):
  box(-61,-12,123,24,metal(-61,-10,120,17),N,4)
  for j in range(7):poly([(-59+j*17,-11),(-56+j*17,-30),(-46+j*17,-27),(-46+j*17,-11)],L,N,2)
  for d in [-47,46]:bolt(d,0,8)
def remnant(x,y,angle):
 with tr(x,y,angle):
  for r,c,w in [(118,N,37),(118,G,30),(118,N,16),(118,V,7),(132,W,3)]:arc(0,-114,r,36,99,c,w)
  for k in range(7):bolt(*pol(0,-114,118,41+k*14),6)

# Launch is a continuous camera move centred on the dark throat below the return key.
def launch(s):
 d=s.f-6009
 box(0,0,1280,720,N)
 with tr(640,475+min(0,4-d)**3*.86,0,1 if d<6 else s.speed):
  with tr(-640,-475):
   pic('bed')
   for y in (89,313):
    box(54,y,1172,33,metal(0,y,0,33),N,3)
    for m in range(86):line(65+m*13.5,y+5,65+m*13.5,y+17+(m%5==0)*7,N,1)
   for x in (117,1163):
    box(x-16,59,32,305,U,N,4)
    for k in range(16):line(x-11,68+k*18,x+11,81+k*18,G,5)
    for y in (62,348):bolt(x,y,13)
   if d>=1:box(-30,-30,1340,790,a(N,[0,.09,.27,.46,.58,.69,.83,.85,.94][d]))
   zoom=s.speed if d<6 else 1
   with tr(640,475-267*zoom,0,.858*zoom):
    with tr(-420,-220):
     for dx,col in [(5,V),(-5,G)]:
      with tr(dx,dx*.39):plate(col)
     plate()
   for side in [-1,1]:
    with tr(640+side*551,208+side*70,side*37,-side,1):
     pic('claw',-42,-130,155,260);bolt(0,0,19)
 if d>=1:
  alpha0=[0,.027,.066,.119,.161,.225,.675,.79,.94][d]
  if 3<=d<=6:
   stop=(.87,.572,.31,-.1)[d-3]
   box(0,0,1280,720,grad(stop*1100,0,stop*1100+320,240,a(N,alpha0),a(N,.775)))
  else:box(0,0,1280,720,a(N,alpha0))
 if d>5:tunnel(s,(d-5)/3)
 streak(s)
 typebody(s)
 word("I'M",640,636,208,74,W,'b',N,3)
 if d<=1:
  for i in range(7):arc(AX+5,AY,28+d*16,70*i,20,L,3)
def tunnel(s,d=1):
 i=s.intensity
 with tr(640,357):
  if d==1:box(-920,-740,1840,1480,rad(0,0,751,'#46316a' if i else '#2b3b64',D if i else B,N,K))
  for k in range(28):
   with tr(0,0,k*360/28+(s.t*1.6 if i==1 else 0)):
    poly([(60,0),(950,-62),(950,58)],a((B,'#483778',D)[i],.235*d))
    line(110,0,977,0,a(A,.18*d),1.5)
    if k%4==0:line(125,-12,974,-113,a(V,.3*d),3)
  for k in range(5):
   w=56*17**((k*.2+.074*s.t)%1)
   c=a([A,V,'#907cfc'][i],.21*d)
   if i==0:
    box(-w,-.64*w,2*w,1.28*w,None,c,1+w*.006)
    for side in (-1,1):box(side*w-7,-.31*w,14,.62*w,c)
   else:
    dot(0,0,w,None,c,1+w*.003)
    if w>120:
     tick(0,0,w,96,13*s.t,c,1+w*.002,6,w*.076)
     for t in range(3):arc(0,0,w+10,120*t+13*s.t,54,c,4)
def streak(s):
 if s.power<=0:return
 # Continuous logarithmic travel in screen radius. Each stroke is the distance traversed during exposure.
 i=s.intensity;g=random.Random(2449)
 palette=[(F,A,H,'#c1d7ed'),(V,H,A,L),('#ab8bff',G,V,L)][i]
 ox=640;oy=356
 for k in range((192,270,360)[i]):
  deg=k*137.508+g.uniform(-4,4)
  v=g.uniform(.075,.116)
  u=.08*22**((s.t*v+g.random())%1)
  turn=(s.t*3.4+u*10 if i==1 else 0)
  theta=deg+turn
  radius=min(673/max(.01,abs(cos(radians(theta)))),392/max(.01,abs(sin(radians(theta)))))
  length=min(.76,g.uniform(.27,.58)*s.power*(.44+u*.62))
  r=u*radius
  wid=(.56+g.random()**3*4.77)*u**1.2*(.85+.18*i)
  alpha=(.27+g.random()**2*.8)*sat(u*1.7-.19)*min(1,s.power)*(.70 if i==1 and 0<=s.b<=3 else .42 if i==2 and s.b>=0 else .69 if i==2 and s.h>=0 else 1)
  if alpha<.02 or u>1.57:continue
  pts=[pol(ox,oy,r*(1-length),theta-(12*length if i==1 else 0)),pol(ox,oy,r,theta)]
  x,y=pts[-1]
  col=palette[k%4]
  if k%5==0:
   poly([pts[0],pol(x,y,4*wid,theta-90),pol(x,y,4*wid,theta+90)],a(col,alpha*.23))
  poly([pts[0],pol(x,y,wid*.66,theta-90),pol(x,y,wid*.66,theta+90)],a(col,alpha))
  if k%5==0:line(*pts[0],x,y,a(col,alpha*.5),.83)
def trophies(s):
 f=s.snap
 # Point of arrest, then three damped overswings. The final bow wave frees both parts.
 if f>=6037:
  t=f-6037
  x,y,r=[(334,383,102),(378,428,58),(436,490,13),(499,540,-30),(505,523,-5),(502,538,-17),(504,532,-9),(503,534,-12)][min(t,7)]
  size=1
  if f in (6050,6052,6053,6076,6078,6079):r+=(-16 if s.stop else (9 if s.h==2 else -5))
  if f>=6090:
   x,y,r,size=[(455,529,-45,1.08),(366,472,-95,1.22),(181,346,-168,1.62),(-183,137,-271,2.28)][f-6090]
  with tr(x,y,0,size):barb(0,0,r)
 if f>=6063:
  t=f-6063
  x,y,r=[(1008,332,-61),(939,365,-18),(888,398,26),(850,415,39),(858,403,1),(853,411,21),(854,408,10),(854,409,13)][min(t,7)]
  size=1
  if f in (6076,6078,6079):r+=(17 if s.stop else (-11 if s.h==2 else 5))
  if f>=6090:
   x,y,r,size=[(909,389,43,1.09),(991,341,90,1.34),(1171,256,149,1.64),(1526,104,255,2.16)][f-6090]
  with tr(x,y,0,size):remnant(0,0,r)
def typebody(s):
 with tr(CX+s.tx,CY+s.ty,0,s.sx,s.sy):
  press.b.skew(s.lean,0)
  with tr(-CX,-CY):
   lead(s.snap,False)
   if 0<=s.b<3:
    with tr():
     crop(ink(S,CX,CY,896,106,'b'))
     with tr(297+s.b*337,469,26):box(-70,-154,117,309,a('#fffef5',.7))
   trophies(s)
   cursor(AX,AY,s.pointer,s.pressure,True)
def sparks(s):
 if s.h<0:return
 i=s.intensity;age=s.snap-(6024,6050,6076)[i]
 if s.b>=4 or (i==2 and (s.b==0 or s.b>=2)):return
 for side in (-1,1):
  x=640+side*(142 if i==0 else 377 if i==1 else 224)
  y=(419,445,414)[i]
  if s.b>=0:
   x+=side*89*s.b;y-=34*s.b
  theta=-90+side*(43,64,28)[i]
  g=random.Random(s.snap*10+side)
  peak=s.stop or s.b in (0,1)
  force=1.18 if peak else .29+.59*s.load
  color=(L,G,W) if i!=2 else ('#95eaff',H,L)
  if s.b==1:force*=.74
  if i==2:force*=.62 if s.b<0 else .34
  for k in range(int((24+5*i)*force)):
   an=theta+g.gauss(0,28)
   if k%6==0:an+=152
   r=force*g.uniform(22,290)
   xx,yy=pol(x,y,r,an)
   thick=g.uniform(.6,3.2)
   poly([pol(x,y,r*g.uniform(.14,.83),an),pol(xx,yy,thick,an+90),pol(xx,yy,thick,an-90)],color[k%3])
  if peak and not (i==2 and s.b==0):
   star(x,y,32+9*i,L)
   for h in (0,1):
    rr=84+29*h+20*i
    arc(x,y,rr,theta-54,96,W if h else G,1.5+h*2)
    arc(x,y,rr+9,theta-76,63,L,1.5)
  for sign in [-1,1]:
   poly([(x,y),(x+sign*73*force,y+4),(x,y+8)],W)
  for k in range(7):
   age_k=(age+k%4)%6;radial=age_k**1.64*14
   an=theta+47*sin(k*37)
   xx,yy=pol(x,y,radial,an)
   with tr(xx,yy,age_k*57+k*45,1+.162*age_k):
    if i!=2 and k%2==0:bolt(0,0,4+k%3)
    else:poly([(-4,-4),(12,-7),(4,6)],color[k%3],N,1)

def release(f):
 from seam import plate_draw
 plate_draw(f)
def run(f):
 s=motion(f)
 with tr(640+s.x,360+s.y,s.angle):
  with tr(-640,-360):
   if s.intensity<2 or s.b<0:tunnel(s)
   with tr(640,360,0,s.lens):
    with tr(-640,-360):
     (machine,radar,lens)[s.intensity](s)
   streak(s)
   typebody(s)
   sparks(s)
   peel(s)

# Rigid debris. Project each corner of an unchanging local plane about its own centre of mass.
@contextmanager
def tumble(x,y,w,h,roll,yaw,pitch,scale):
 rot=cv.Rodrigues(np.radians(np.array([pitch,yaw,roll],dtype='d')))[0]
 out=[]
 for u,v in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
  X,Y,Z=rot@np.array([u,v,0]);d=scale*790/(790-Z)
  out.append((x+d*X,y+d*Y))
 with project(w,h,out):
  with tr(w/2,h/2):yield
def cabinet(s,row,col,open_seam):
 # Cast shell, dark enamel register, narrow machined highlights.
 box(-78,-70,156,140,K,'#534b83',1.8,3)
 box(-75,-68,149,135,grad(-71,-63,62,81,'#424977',N,B,K),K,3,4)
 box(-68,-58,136,110,N,'#525f84',1.25,2)
 pic('m'+str((row+col)%4)+str((row*5+col*3)%4),-63,-54,126,102,.295)
 box(-65,-54,130,16,a(B,.58))
 tag(f'{1+col+8*row:02}',-49,-46,10,A)
 for k in range(3):box(33+k*12,-49,8,5,[G,V,A][k])
 for k in range(9):box(-48+k*12,55,8,4,'#684a30' if (k+row)%3 else '#4c5084')
 for dx in [-66,66]:
  for dy in [-61,59]:dot(dx,dy,2.4,A,K,1)
 if col in (3,4):
  sign=1 if col==3 else -1
  box(sign*73-4,-67,8,134,metal(0,-67,0,134),K,1.5)
  for k in range(4):
   if not open_seam or k%3:bolt(sign*72,-48+31*k,5)
  if open_seam:
   line(sign*78,-62,sign*78,65,L,4)
   for k in range(5):line(sign*78,14-16*k,sign*(72-k*3),27-15*k,W,1)
def machine(s):
 # The VP is higher than the line of type. The third row strikes first.
 u=s.dist
 with tr(640,360,0,s.speed):
  if 0<=s.h and s.b<0:
   line(0,-360,0,370,grad(0,-319,0,280,V,G,W,G),23+46*s.load)
   for k in range(4):
    y=-219+142*k
    line(-122,y,132,y,L,11+11*s.load)
  for col in (0,7,1,6,2,5,3,4):
   for row in range(5):
    k=col+row*8;side=1 if col>3 else -1
    x=(col-3.5)*158+side*3;y=(row-2)*143
    seed=sin(321*k+7)
    torque=0
    opened=col in (3,4) and s.stage>0
    if opened:
     n=s.stage
     shift=(3,8,13)[n-1]
     y+=(-1)**(row+col)*(3+n*2)+s.load*seed*3
     x+=side*shift+(row%2*2-1)*shift*.8
     torque=side*(seed*2+(-1)**row)*n
    elif s.stage and col in (2,5):
     y+=(-1)**(row+col)*(1+s.stage*1.3)
    if s.b<0:
     with tr(x,y,torque):cabinet(s,row,col,opened)
    else:
     angle=degrees(atan2(y,x))+seed*14
     dx,dy=pol(0,0,(761+136*seed+min(218,abs(x)*.37))*(s.z**2.4 if row==2 and col in (3,4) else u),angle)
     close=row==2 and col in (3,4)
     if close:dx=side*(728+21*side)*s.z**2.27;dy=-(171+side*84)*s.dist
     x+=dx;y+=dy
     if abs(x)>940 or abs(y)>710:continue
     line(x-dx*.43,y-dy*.43,x,y,a(A,.37),7)
     with tumble(x,y,156,140,torque+s.z*side*(64+71*seed),s.z*side*((51+11*seed) if close else (113+61*seed)),s.z*seed*(33 if close else 99),s.shard):
      with tr(8,12):box(-79,-70,158,144,B,K,5)
      cabinet(s,row,col,opened)
  # Two toothed channels straddle the slug. Individual rails shear off rather than bending a wall.
  for side in [-1,1]:
   for k in range(8):
    x=(k-3.5)*137;y=104+side*74
    phase=s.stage*int(k in (2,3,4,5))
    y-=side*(phase*4+min(1,s.load*5)*7)
    angle=phase*(-1)**k*6
    if s.b>=0:
     if side<0 and k==2:continue
     a0=degrees(atan2(y-105,x))+side*16
     x,y=pol(x,y,u*(827+104*sin(k*7)),a0);angle+=s.z*139*(-1)**k
    with tr(x,y,angle,s.shard,side*s.shard):
     box(-67,-9,134,19,grad(-67,-9,67,10,'#72502d',G,'#7e4820',R,N),K,3)
     for m in range(7):
      dx=(m-3)*18
      poly([(dx-7,-7),(dx-4,-22),(dx+4,-22),(dx+7,-7)],'#9c5d28' if s.b>=0 else G,N,1.5)
     for dx in (-54,54):bolt(dx,0,5)
def sector(n,unlocked=False):
 # Own local coordinates, 20° of heavy brass, with gap and tab. Never warp a sector.
 def edge(radius):return [pol(-339,0,radius,t*.96) for t in range(-10,11)]
 body=edge(381)+edge(296)[::-1]
 with tr(8,5):poly(body,U,N,4)
 poly(body,grad(-39,-39,53,56,'#603a24','#985929','#574156','#c78b48','#764027'),K,3)
 for r,c,w in [(301,G,2.5),(309,N,7),(337,N,37),(355,'#82491e',4),(364,K,9),(376,L,2.4)]:ln(edge(r),c,w)
 for t in (1,-1):
  x,y=pol(-339,0,339,t*7.6)
  bolt(x,y,7)
  box(14,t*42-6,18,12,N,G,1.4)
  ln([(37,t*62),(-38,t*50)],L,2)
 for j in range(-5,6):
  x,y=pol(-339,0,367,j*1.28)
  line(x,y,x+6,y,L,1.4)
 dot(0,0,20,B,G,2)
 tag(f'{n or 18:02}',0,0,13,W)
 if unlocked:
  poly(body,grad(-40,0,28,0,a(N,.2),a(N,.53),a(N,.26)))
  ln(body[:21],G,1.6)
def radar(s):
 with tr(640,401,0,s.speed):
  ang=-67*(1-min(1,s.j/6))**.82
  if s.b<0:
   dot(0,0,297,rad(0,0,304,D,B,N))
   for r,c in [(280,U),(246,A),(218,R),(159,T),(128,U),(72,T)]:dot(0,0,r,None,c,1.5)
   for n in range(18):
    with tr(0,0,n*20-90+ang):
     line(26,0,289,0,a(H,.54),1.1)
     box(228,-14,44,28,N,V,1.6)
     with tr(250,0,90-n*20-ang):tag(['Ar','H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl'][n],0,0,14,H)
   tick(0,0,290,180,ang,G,1.3,5,12)
   for k in range(7):
    arc(0,0,207-8*k,165+12*s.t+k*5,61-k*5,V,4)
   with tr(0,-113,ang*.51):
    box(-104,-84,208,164,grad(-100,0,99,0,R,L,G,R),N,4,6)
    box(-99,-79,198,154,N,K,2,4);box(-86,-66,172,128,D,V,2,4)
    word('18',0,-3,132,95,W,'b',N,3)
    for x in [-93,93]:
     for y in [-73,69]:bolt(x,y,5)
  else:
   for h in [-1,1]:
    with tumble(h*(55+632*s.dist),-110-396*s.dist,106,156,h*68*s.z,131*s.z,55*s.z,s.shard):
     box(-50,-76,100,152,D,G,5)
     word('1' if h<0 else '8',0,0,66,100,H,'b')
  # All 18 sectors carry their own pivot, angular velocity and release direction.
  for n in range(18):
   theta=20*n-90+ang;seed=sin(n*31+4)
   x,y=pol(0,0,339,theta)
   sign=1 if x>=0 else -1
   shift=s.stage*(1 if n in (4,5,13,14) else .42 if n in (3,6,12,15) else .14)
   x+=shift*sign*(6 if n in (5,13) else -5)
   y+=shift*seed*5
   roll=theta+(-1)**n*shift*6.7
   if s.b<0:
    with tr(x,y,roll):sector(n)
   else:
    dist=(396*s.z**2.54 if n in (4,14) else (600+208*seed)*s.dist)
    x,y=pol(x,y,dist,theta+(sign*-19 if n in (4,14) else 33+13*seed))
    line(*pol(x,y,dist*.41,theta+213),x,y,a(G,.36),3)
    with tumble(x,y,89,122,roll+s.z*(119+59*seed),(47 if n in (4,14) else 100)*s.z*seed,s.z*sign*58,s.shard):sector(n,True)
  if s.h>=0 and s.b<3:
   for sign in (-1,1):
    for k in range(6):
     t=((s.snap-6050)-k*2)
     if t<0:continue
     x,y=pol(sign*340,7,14*t**1.71,-90+sign*(k*41-113))
     bolt(x,y,8+t*.4)

def lens(s):
 glass(s)

ICE='#76dbff'
MAGENTA='#e867bc'
def fracture(n):
 # Topology is indexed by generation. Vertices never creep between strikes.
 g=random.Random(2067)
 for i in range(19):
  angle=i*360/19+g.uniform(-5,5)
  pts=[(0,0)]
  for k in range(1,8):
   p=pol(0,0,55*k+g.uniform(-16,15),angle+g.uniform(-4,4));pts.append(p)
  if i%3<n:
   ln(pts,N,4.2)
   with tr(2*n,0):ln(pts,a(ICE,.54),1.1)
   with tr(-2*n,0):ln(pts,a(MAGENTA,.59),1.4)
   ln(pts,'#dcf9ff',2 if i%3==0 else 1.25)
   for j in range(1,2*n+1,2):
    x,y=pts[j]
    an=angle+(-1)**(i+j)*44
    bx,by=pol(x,y,42+7*(i%4),an)
    cx,cy=pol(bx,by,15+5*j,angle)
    tri=[(x,y),(bx,by),(cx,cy)]
    ln(tri,N,2.5);ln(tri,W,1.1)
    line(bx,by,*pol(bx,by,24,an+54),ICE,1.3)
 for j in range(n):
  for k in range(2+j):
   pts=[pol(0,0,51+91*j+19*sin(5*m+17*k),k*136+m*13+j*12) for m in range(6)]
   ln(pts,N,3);ln(pts,W,1.2)
def glass(s):
 if s.b>=0:return prism(s)
 n=s.stage
 r=354
 dx=0 if n==0 else (-1)**s.snap*(1.55+n*.47)
 with tr(640+dx,401-dx*.73,0,s.speed):
  dot(0,0,r+24,rad(-128,-139,511,'#474280','#363a66','#282d5b',N),K,6)
  with tr():
   crop(sk.Path().addCircle(0,0,r))
   for m in range(-8,9):
    pts=[]
    for j in range(-20,21):
     x=m*49;y=j*22;d=1+.38*(1-(x*x+y*y)/(r*r))
     pts.append((x*d,y*d))
    ln(pts,a(A,.28),1.45);ln([(y,x) for x,y in pts],a(A,.22),1.65)
   for h in [14,32,52,66]:
    arc(0,0,r-h,188,52,a(ICE,.34),8 if h==32 else 3)
    arc(0,0,r-h,12,48,a(H,.51),5)
   for angle in (26,52):
    with tr(-316+51*min(s.j,6),0,angle):
     box(-100,-543,85,1100,a(W,.057));box(-7,-543,9,1100,a(W,.15))
   for angle in [18,198]:
    with tr(0,0,angle):arc(0,0,r*.74,-13,25,a(H,.24),2)
   tag('world. search',0,-211,25,F)
   for d,c in ((-1,'#338fc2'),(1,'#b14389'),(0,W)):
    x=d*(5+n*6)
    word('(you)',x,-103-d*n*1.7,441,141,c,'b',N if not d else c,2)
   for side in (-1,1):
    with tr(side*255,-103,0,-side,1):
     box(-8,-84,16,169,metal(-8,0,16,0),K,3)
     for y in [-86,79]:box(-10,y,49,10,G,N,2)
   if n:fracture(n)
   if n==3:dot(0,0,r,a(D,.074))
  for d,c,w in [(24,'#605b93',3),(13,N,14),(6,G,3),(0,ICE,1.5),(-8,D,6),(-14,T,1.5)]:
   dot(0,0,r+d,None,c,w)
  tick(0,0,r-13,180,4,A,1.6,10,19)
  for side in [-1,1]:
   with tr(side*(r+9),-18,0,side,1):
    box(-24,-24,54,49,B,G,3)
    bolt(0,0,16)
    poly([(-24,-11),(-58,-24),(-105,-24),(-105,-12),(-52,-12),(-24,11)],G,N,3)
    bolt(-104,-19,11)
def prism(s):
 k=s.b
 box(-160,-160,1600,1040,P)
 pic('board',0,0,1280,720)
 # Jagged expanding silhouette of the break, with the lit side of each bevel facing the paper.
 with tr(640,378):
  g=random.Random(2067)
  radius=(118,384,412,453,531,647)[k]
  angles=[i*360/19+g.uniform(-4,4) for i in range(19)]
  edge=[pol(0,0,radius*(1+.08*sin(i*7)),ang) for i,ang in enumerate(angles)]
  for i,ang in enumerate(angles):
   a2=angles[(i+1)%19] if i<18 else angles[0]+360
   tip=pol(0,0,radius*(.79+.13*sin(i*5+3)),mix(ang,a2,.43))
   p1=edge[i];p2=edge[(i+1)%19]
   pts=[p1,tip,p2,pol(0,0,1250,a2+.4),pol(0,0,1250,ang-.4)]
   poly(pts,rad(0,0,1060,'#282356','#252448','#1a203d',N))
   poly([tip,p1,pts[4]],a(V,.105))
   ln([p1,tip,p2],H,1.8)
   line(*tip,*pts[4],a(A,.21),3)
   arc(0,0,414+k*98,ang,a2-ang,A,1.7)
   # One faceted piece per spoke, with a separate rigid rotation, spin and angular velocity.
   m=sin(37*i+87)
   travel=(266+54*m)+(588+103*m)*s.dist+(25,36,28,21,11,0)[k]
   th=ang+11*s.z*m
   x,y=pol(0,0,travel,th)
   if abs(x)>960 or abs(y)>738:continue
   w=172+51*m;h=81-27*m
   with tumble(x,y,w,h,th+s.z*m*102,125*m*s.z,s.z*73*(-1)**i,s.shard):
    p=[(-w*.56,-7),(-w*.08,-h*.46),(w*.53,-h*.29),(w*.37,h*.32),(-w*.13,h*.48)]
    with tr(-6,8):poly(p,grad(-129,-42,95,35,D,'#4785c0','#7766bd',D),K,2)
    poly(p,grad(-119,-45,142,41,N,'#353474','#2a3563',D,B),A,1.25)
    poly([p[0],p[1],p[2],(0,-9)],a(ICE,.092))
    poly([p[3],p[4],(0,-9),p[2]],a(V,.21))
    ln([p[0],p[1],p[2]],ICE,1.3);ln([p[0],p[4],p[3]],H,1.27)
    line(*p[0],0,-9,W,1.8);line(*p[2],0,-9,A,1.9)
    with tr():
     crop(polygon(p))
     for off in [-38,-23,14,59]:
      line(off-42,84,off+42,-82,a(H,.18),1.5 if off!=14 else 4)
     arc(-travel*.79,0,travel*.79+38,-62,119,a(ICE,.31),2)
     if i%5==0:
      word(['(','y','o','u',')'][i%4],18,5,93,136,a(F,.33),'b')
  if k==0:
   # Internal glass now reflects the sky inside the aperture.
   dot(0,0,860,rad(0,-105,480,a('#414678',.13),a('#464a84',.36),a(B,.02)))
  for m in range(23):
   ang=137.507*m+32*s.z
   rr=(55+23*(m%11))+s.dist*(695+263*sin(m*26))
   x,y=pol(0,0,rr,ang)
   with tr(x,y,ang+53*s.z,1+.99*s.z):
    poly([(-11,-2),(8,-7),(19,0),(-9,4)],(V,A,ICE,G)[m%4],N,1.2)

def peel(s):
 # Tight streaks of enamel caught in the draught behind the part nearest camera.
 if s.b<3 or s.intensity==2:return
 for side in (-1,1):
  for m in range(19):
   deg=73*sin(528*m+side)+(180 if side<0 else 0)
   r=(168+(m*53)%218)+s.dist*(396+89*sin(m*37))
   x,y=pol(640,357,r,deg)
   if abs(x-640)<436 and 372<y<563:continue
   length=13+.19*r*s.dist
   col=(L,A,V,H)[m%4]
   with tr(x,y,deg):
    poly([(-length,0),(0,-3*s.z),(11,1),(0,2)],a(col,.78))
    if m%4==1:bolt(0,0,9*s.z)

