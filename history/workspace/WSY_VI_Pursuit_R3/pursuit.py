"""Isolated WSY VI, F5382..5809, 30 fps. Source paintings remain untouched."""
import os,sys,json,io,subprocess as sp
from pathlib import Path
HERE=Path(__file__).resolve().parent
PRJ=Path(os.environ.get('WSY_ROOT',r'./inputs/MV\world. search (you);'))/'production'
VI=PRJ/'preview_v4_1'/'A21_memory'
sys.path[:0]=[str(HERE.parent/'WSY_VI_Climax_R2'/'src'),str(VI)]
sys.dont_write_bytecode=True
from press import *
import press as ps
from key import wheel,lever,metal,rack
from pin import tile
from PIL import Image,ImageDraw,ImageFont
mocha='#784033';oak='#b26135';sun='#ffe3a4';sky='#e1e9de';jade='#317c80';ol='#112743';sea='#203d51';teal='#83ddcf';pink='#ffb3bd';lilac='#b899ff';paper='#ffefcb'
@cache(None)
def art(i):
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy((VI/'vi'/('K%d_clean.png'%i)).read_bytes()))
@cache(None)
def jewel(h):
 t,r=tile(h,0,False);return np.array(t),r
def addpin(z,x=640,y=346,h=82):
 t,r=jewel(round(h));x=round(x);y=round(y);sub=z[y-r:y+r,x-r:x+r]
 al=t[:,:,3:4].astype(np.float32)/255
 sub[:]=np.rint(sub*(1-al)+t[:,:,:3]*al).astype(np.uint8)
 return z
def stroke_text(s,x,y,w,h,c=W,col=N,deg=0,font='i',edge=2):
 with tr(x,y,deg):
  word(s,5,6,w,h,col,font,col,edge*2.6)
  word(s,0,0,w,h,c,font,col,edge)
def caption(s,f,at=0,x=640,y=644,sz=24):
 if not s:return
 _,bb=typepath(s,'m',0);w=sz*bb.width()/bb.height()
 with tr(x,y+5*(1-q(f,at,at+3))):
  box(-w/2-24,-sz/2-15,w+48,sz+30,N,None,1,1)
  line(-w/2-16,sz/2+10,-w/2-16+(w+32)*q(f,at-1,at+4),sz/2+10,G,2)
  for j in [1,-1]:box(j*(w/2+27)-1,-sz/2-14,3,sz+28,lilac)
  word(s,0,0,w,sz,W,'m')
def speech(f,l,t=0):
 for at,txt in reversed(l):
  if f>=at:return txt,at
 return '',0
def streak(x,y,x2,y2,col=N,n=7):
 dx=x2-x;dy=y2-y;l=hypot(dx,dy)
 if l<35:return
 with tr(x2,y2,degrees(atan2(dy,dx))):
  for i in range(n):
   off=(i-n/2)*7
   poly([(-l*(1-.4*sin(i*7)**2),off*1.2),(-19-i*5%16,off-1.9),(-18-i*5%16,off+1)],a(col,.65 if i%2 else .32))
def flecks(seed,x,y,r,k,n=55,col=G,phase=0):
 rng=random.Random(seed)
 for i in range(n):
  ang=phase+rng.uniform(-155,155)
  u,v=pol(x,y,r*(.18+.95*k)*rng.uniform(.3,1.6),ang)
  if i%9==0:star(u,v,rng.uniform(3,9),col)
  else:dot(u,v,rng.uniform(.5,2.3),a(col,.75))
def rayfan(x,y,r0,r1,ang,fan,n,c):
 for i in range(n):
  t=ang+fan*i/n
  rr=r0*(.98+.15*cos(i*77))
  poly([pol(x,y,rr,t),pol(x,y,r1,t),pol(x,y,r1,t+.05+(.3 if i%3 else .86))],c)
def band(x,y,r,rot,col=G,fg=False):
 with tr(x,y,rot):
  if fg:
   for rr,c,w in [(r,N,46),(r,G,41),(r,B,35),(r+13,W,1),(r-13,G,2)]:
    dot(0,0,rr,None,c,w)
   tick(0,0,r+10,288,0,sun,1.1,6,20)
  else:
   tick(0,0,r,216,0,col,1,6,24)
   for rr in [r+4,r-27,r-31]:dot(0,0,rr,None,col,1)
  for i in range(12):
   with tr(*pol(0,0,r-10 if not fg else r,30*i),90+30*i):
    if fg:
     box(-29,-14,58,28,N,G,1);tag('%03d'%(i*30),0,0,14,sun)
    else:
     star(0,18,9);dot(0,18,14,None,col)
def skybox(f,x,y,r):
 bkg=rad(542,400,861,'#895899','#3d285f','#1e1c3f',N)
 box(0,0,1280,720,bkg)
 g=random.Random(601)
 for i in range(390):
  xx=(g.uniform(0,1280)-.33*(f-5382))%1280; yy=g.uniform(0,720)
  if i%26==0:star(xx,yy,3*g.random()+3)
  else:dot(xx,yy,g.uniform(.35,1.46),a(sun,g.uniform(.2,.74)))
 for i in range(16):
  ang=10+22.5*i+.12*(f-5400)
  poly([(x,y),pol(x,y,1600,ang),pol(x,y,1600,ang+11.25)],a(H,.04))
 with tr(x,y,-14):
  for j in range(7):
   oval(0,0,890-j*30,170+j*32,None,a(sun,.25),.8)
 t=(f-5382)
 for m in range(18):
  arc(x,y,r*.75,m*20-3-t*.32,16,G if m%3==0 else V,3)
  arc(x,y,r*.75-6,m*20-3-t*.32,16,sun,.7)
 band(x,y,r,-28+t*.39,sun)
 dial(x,y,r*.67,32-t*.24,a(H,.54))
 for u,d in [(r+54,.5),(r+83,-.18),(r*.56,-.35)]:
  dot(x,y,u,None,a(H,.44),1)
  ang=197+t*d
  xx,yy=pol(x,y,u,ang);dot(xx,yy,7,G,N,1.3);dot(xx,yy,12,None,G)
 for j in range(4):
  with tr(x,y,14-35*j+t*.08):
   for k in [0,6]:oval(0,0,945,249+k,None,a(sun,.38),1)
def chrono(f):
 if f>=5394:
  row='12.14 23:59:59' if f<5400 else '12.15 00:00:00'
  box(966,22,290,37,N,G,.8)
  tag('SYS_CLK   '+row,1110,40,15,sun)
 box(27,25,207,32,N,G,.9)
 dot(44,41,5,G);tag('PLAYBACK   /   0006',142,41,13,W)
def cam(f):
 # Four distinct drawings, a moving camera and the fixed point it eventually finds.
 x=seq(f,5382,838,5397,754,5409,679,5427,652,5432,630,5454,630,5463,640,5469,640)
 y=seq(f,5382,464,5396,363,5410,340,5432,349,5454,349,5467,346)
 s=seq(f,5382,1.89,5397,1.23,5410,.83,5426,.88,5432,1.21,5454,1.21,5464,1.24,5470,1.12)
 ang=seq(f,5382,-13,5400,-5,5410,1,5432,5,5454,5,5469,-4)
 return x,y,s,ang
def portrait(f):
 x,y,s,ang=cam(f);dt=f-5382
 z=q(f,5429,5446)
 skybox(f,x-156*s-91*z,y+13*s+40*z,391*s+55+156*z)
 # Milky flare from the opening shutter crosses the glass, behind the portrait.
 with tr(0,0,-14):
  dx=1510-51*dt
  box(dx-155,-90,320,1400,grad(dx-155,0,dx+165,0,a(W,0),a(sun,.28),a(W,0)))
 if 5410<=f<5452:
  u=0;xx=971;yy=438;ww=489
  with tr(xx,yy,-11+5*u):
   for i in [1,2]:
    word('Argon',-37*i,-55*i,ww,167,None,'g',a(sun,.22/i),1.5)
   line(-272,113,269,113,G,1);line(-242,124,299,124,sun,2)
 i=1+(f>=5390)+(f>=5393)+(f>=5396)
 px,py=[(630,517),(635,510),(624,493),(619,485)][i-1]
 with tr(x,y,ang,s):
  pic(art(i),-px+9,-py+12,alpha=.47,tint=N)
  pic(art(i),-px+2,-py+1,alpha=.95,tint=sun)
  pic(art(i),-px,-py)
 # Rotating brass sight. Its two edges mask the bottom crop and travel on different axes.
 with tr(440,385,-22+dt*.18):
  for offset in [0,5]:
   arc(0,0,1004,3+offset,165,a(sun,.74),1.5,333+offset)
  arc(0,0,1004,19+dt*.33,93,sun,2.4,336)
 for side in (0,1):
  r=1150-86*z if side==0 else 996+147*z
  cx=1043+160*q(f,5382,5411) if side==0 else 155
  cy=43 if side==0 else 832
  band(cx,cy,r,dt*(-.52 if side else .7)+27*z,G,True)
 if 5410<=f<5452:
  with tr(xx,yy,-11+5*u):
   word('Argon',5,9,ww,167,D,'g',N,10)
   word('Argon',0,0,ww,167,grad(0,-93,0,85,W,paper,sun),'g',N,1.8)
   box(-222,132,482,47,G,N,2)
   word('LAST_SEEN   //   03:12:44',19,155,438,23,N,'m')
   star(260,-112,21)
 if 5452<=f<5458:
  k=q(f,5454,5457);stroke_text('YOU',971+53*k,438-202*k,480-153*k,177-45*k,sun,N,-11,'i',4)
 if f<5455:
  tx,at=speech(f,[(5395,"I'M"),(5405,"I'M SEARCHING"),(5420,"I'M SEARCHING FOR"),(5432,'SEARCHING'),(5446,'SEARCHING FOR')])
  if tx:
   wi=min(504,34*len(tx)+45)
   with tr(1217-wi/2,179-6*q(f,at,at+4),-9):
    box(-wi/2-11,-48,wi+21,96,D,G,2)
    word(tx,0,0,wi-18,62,W,'i',N,1)
    for j in range(3):line(wi/2-17-j*13,56,wi/2+14-j*13,56,G,4)
 else:
  k=q(f,5454,5462)
  with tr(640+160*(1-k),558,-12+8*k):
   box(-995,-81,1990,182,N)
   for j in [-1,1]:line(-900,j*89,900,j*89,G,3)
   for j,ch in enumerate('EVERYWHERE'):
    u=q(f,5454+j*.51,5458+j*.51)
    xx=-552+j*122
    if u>.001:
     with tr(xx,135*(1-u)*(-1 if j%2 else 1),0,1,1.26-.26*u):
      wd=145 if ch=='W' else 98 if ch=='Y' else 100
      stroke_text(ch,0,0,wd,141,W if j<5 else sun,D,0,'i',2)
 chrono(f)
 # The lid sweeps open from the screen that just covered LOVE.
 t=q(f,5381,5392)
 if t<1:
  with tr(640,366,-9):
   w=29+t*520
   for side in (-1,1):
    with tr(0,0,0,1,side):
     box(-890,w,1780,580,N);box(-890,w,1780,5,metal(0,w,0,5))
     for j in range(63):
      xx=-810+j*26
      line(xx,w+7,xx+15,w+23,a(L,.72),1.3)


def timber(points,base,inkcol,seed,along=False,shine=0):
 rng=random.Random(seed)
 if along:points=[points[i] for i in [1,2,3,0]]
 with project(320,800,points):
  box(0,0,320,800,grad(0,0,320,0,inkcol,base,base,inkcol),N,5)
  clip(1,1,318,798)
  for j in range(115):
   x=rng.uniform(2,318);y=rng.uniform(-510,740);l=rng.uniform(53,1109);dx=rng.uniform(-15,20)
   cc=sun if j%3==0 else N
   p=sk.Path().moveTo(x,y).cubicTo(x+dx*1.7,y+.2*l,x-dx,y+.66*l,x+dx,y+l)
   path(p,None,a(cc,rng.uniform(.14,.42)),rng.uniform(.35,2.5))
  for i in range(3):
   xx=44+i*103;yy=rng.uniform(30,750)
   for j in [4,9,13,23]:oval(xx,yy,j,j*3.7,None,a(inkcol,.63),1.7)
  line(6,0,6,799,a(sun,.8),3)
def floor(f):
 box(-300,-340,2600,1470,grad(790,130,895,720,'#864452','#e68b44',sun,'#f6c46e'))
 for j in range(9):
  dx=(j*215-396)
  line(120,139,dx*3,900,a(mocha,.76),3)
 for i in range(6):
  y=166+19*i**1.88
  line(-20,y+73,2100,y-216,a(N,.48),3.7);line(-20,y+78,2100,y-211,a(sun,.7),2)
 poly([(0,0),(2200,-430),(2200,-16),(0,530)],a(U,.46))
 for j in range(24):
  x=940+j*52;poly([(x,140),(x+23,140),(x-661,720),(x-764,720)],a(W,.32))
 for j in range(102):
  x=j*67%1350;y=265+j*523%475;line(x,y,x+37,y-6,a(mocha,.21),.9)
def timberleg(f,d):
 # View from under an enormous trestle. The foreground face and socket share one transform.
 with tr(640,346+d,-13):
  timber([(-53,-719),(274,-771),(156,75),(-149,75)],'#d58240','#663249',41)
  timber([(274,-771),(402,-705),(257,19),(156,75)],'#7f4140','#351f35',28)
  timber([(164,-302),(201,-377),(1012,-563),(977,-400)],'#b15c2d','#63283b',72,True)
  poly([(151,75),(258,19),(275,-165),(172,-109)],grad(145,-133,237,106,N,U,N),N,4)
  for i in range(4):
   y=-106+i*51
   line(159,y,270,y-58,L if i!=1 else V,2 if i else 9)
  for y in [-86,-18,8]:bolt(219,y-7,8)
  box(-158,-116,317,192,grad(-160,0,161,0,N,D,'#79529c',D,N,U),N,5,5)
  for j in range(77):
   x=-155+4*j;line(x,-105,x,68,a(sun,.24) if j%4==0 else a(N,.21),.9)
  for y in [-115,-91,56,66]:box(-159,y,321,9 if y!=-91 else 4,metal(0,y,0,13),N,1.3)
  for j in range(57):
   xx=-146+j*5.3;line(xx,-84,xx,-77+7*(j%4==0),sun,1)
  for x in [-127,131]:
   for y in [-52,33]:bolt(x,y,13)
   for j in [-1,1]:line(x+j*20,-69,x+j*20,52,G,1)
  for r,c in [(71,N),(67,metal(-68,0,136,0)),(61,D),(50,G),(48,N)]:dot(0,0,r,c)
  tick(0,0,60,72,f*.13,G,1.25,6,8)
  for j in [0,90,180,270]:star(*pol(0,0,55,j),5)
def fall(f):
 return seq(f,5509,0,5510,0,5515,19,5518,11,5521,15,5534,15)
def track(f):
 # Horizontal rush: pin exits left and the white cursor escapes right.
 t=q(f,5519,5536);u=q(f,5527,5535)
 return -848*t,70*t,1+.27*t+u*.28,-7*t
def leg(f):
 d=fall(f);dx,dy,mag,ang=track(f)
 with tr(640+dx,346+dy,ang,mag):
  with tr(-640,-346):
   floor(f)
   for i in range(3):
    xx=86+i*187
    with tr(xx,290-i*24,-10,.4-i*.075):
     timber([(-70,-690),(134,-680),(59,30),(-93,30)],'#703332','#321e3a',54)
     box(-97,-63,162,95,D,N,4);box(-96,-56,162,9,metal(0,-65,0,17));box(-96,18,162,8,G)
   timber([(-194,-100),(1060,-65),(1321,-13),(-206,175)],'#8d4243','#2d2135',31,True)
   poly([(632,438),(891,374),(-85,769),(-199,590)],a(N,.36))
   oval(643,443,211-d*2,14,a(N,.39))
   oval(640,439,125+d*2,5,a(N,.76))
   timberleg(f,d)
   # A diagonal brace passes in front. Parallax is faster than the back legs.
   with tr(-144*q(f,5521,5535),17):
    timber([(-200,-120),(-9,-112),(349,812),(54,804)],'#a75a32','#492036',9)
    bolt(135,488,28);bolt(163,554,18)
 if f>=5513:
  t=q(f,5512,5525)
  if t<1:
   for i in range(6):
    xx=640+dx+(i-3.1)*123*t
    yy=435-45*4*t*(1-t)*(.4+abs(cos(i)))
    dot(xx,yy,4*(1-t),sun,N,.7)
def legcursor(f):
 t=q(f,5519,5534)
 return 640+267*t,436+max(0,fall(f)-12)-125*t-75*sin(t*pi),-14+24*t,1.39+.25*t
def here(x,y,ang,mag):
 v=radians(ang)
 return 640+x,346+y
def stagepin(f):
 if f<5471:
  x,y,s,ang=cam(f);return x,y,max(82,round(s*75))
 if f<5509:return 640,346,84
 x,y,s,ang=track(f)
 return 640+x-s*fall(f)*sin(radians(ang)),346+y+s*fall(f)*cos(radians(ang)),84*s
def jewel_stage(z,f):
 x,y,h=stagepin(f)
 if x<-h:return z
 if h*.78<x<1279-h*.78:return addpin(z,x,y,h)
 t,r=jewel(round(h))
 x1,y1=round(x)-r,round(y)-r
 x0=max(0,x1);y0=max(0,y1);xe=min(1280,x1+2*r);ye=min(720,y1+2*r)
 if x0<xe and y0<ye:
  cut=t[y0-y1:ye-y1,x0-x1:xe-x1];alpha=cut[:,:,3:4]/255.
  z[y0:ye,x0:xe]=np.rint(z[y0:ye,x0:xe]*(1-alpha)+cut[:,:,:3]*alpha)
 return z
def clean_rgb(z):
 z[(z[:,:,0]==225)&(z[:,:,1]==68)&(z[:,:,2]==92),0]=224
 return z
def mcursor(f):
 return 640,436,-14,1.39
def m_overlay(f):
 if f>=5480:
  cursor(*mcursor(f))
 if f>=5484:
  s,t=speech(f,[(5484,'I'),(5490,'I can'),(5496,'I can see'),(5509,'I can see you'),(5522,'I can see you in')])
  caption(s,f,t)
@cache(1)
def plates():
 r=render(portrait,5470)
 b=render(leg,5509)
 return r,b
@cache(8)
def mats(n):
 r,b=plates()
 size=1280//n,720//n
 p=cv.resize(r,size,interpolation=cv.INTER_AREA).astype('f')
 v=cv.resize(cv.GaussianBlur(b,(0,0),14),size,interpolation=cv.INTER_AREA).astype('f')
 return p,v
def gridcut(f):
 # Discrete blocks are woven into the vanishing point. Never blur the star.
 n=16 if f<5475 else 32 if f<5478 else 64 if f<5484 else 48 if f<5490 else 32 if f<5496 else 16
 p,v=mats(n)
 h,w=p.shape[:2]
 y,x=np.mgrid[0:h,0:w];x=x.astype('f');y=y.astype('f')
 X=(x+.5)*1280/w-640;Y=(y+.5)*720/h-346
 r=np.hypot(X,Y*1.25);ang=np.arctan2(Y,X);dist=r+65*np.sin(4*ang+.003*r)
 def lookup(a,t,scale=1):
  ca=np.cos(t);sa=np.sin(t)
  return cv.remap(a,((X*ca+Y*sa)*scale+640)*w/1280-.5,((Y*ca-X*sa)*scale+346)*h/720-.5,cv.INTER_NEAREST,borderMode=cv.BORDER_REFLECT_101)
 if f<5484:
  k=[.14,.41,.74,1][(f>=5474)+(f>=5477)+(f>=5480)]
  p=lookup(p,k**2*(.00062*r),1+.48*k*k)
  dark=np.array([34,26,62],np.float32);c=p.copy()
  lane=((X-Y*.75+640)//(n*2))%5
  erase=dist+lane*23>930-780*k
  c[erase]=dark
  gold=erase&(dist+lane*23<990-780*k)
  c[gold]=[146,96,157]
  for j in range(2):
   mask=erase&(lane==j)&(np.cos(.05*Y+.009*X)>-.3);c[mask]=[69,49,109] if j==0 else [114,67,169]
 else:
  k=.16 if f<5490 else .34 if f<5496 else .54 if f<5504 else .72
  # Wood diagonals converge in three exposures. The last recognisable eye survives in the opening.
  q1=lookup(v,(1-k)*(.3+1.06*np.exp(-r/320)),1.86-k*.84)
  c=q1.copy()
  c[abs(Y-133)<13]=q1[abs(Y-133)<13]
  mask=(dist<560*(1-k)+40)&(Y<128-np.mod(np.floor(X/n)*31,22)-abs(X)*.19+32*np.sin(X*.031))
  c[mask]=p[mask]
  cover=(np.abs(dist-(560*(1-k)+40))<n*.89)&(Y<132)
  c[cover]=[149,88,109]
  for i in range(3):
   stripe=(X*.24-Y+180*(i-1)-150*(1-k))
   c[(stripe>0)&(stripe<n*.62)&(r>320)]*=.79
 c[r<55]=[44,26,66]
 c=np.uint8(np.clip(np.round(c/12)*12,14,255))
 z=cv.resize(c,(1280,720),interpolation=cv.INTER_NEAREST)
 if 5476<=f<=5479:
  z[307:386,694:698]=[166,106,247]
 return z
def composite(f):
 if f<5471:
  z=render(portrait,f)
  if f<5392:
   old=z.copy();jewel_stage(z,f)
   yy,xx=np.indices((720,1280))
   hidden=np.abs((xx-640)*sin(radians(9))+(yy-366)*cos(radians(9)))>=26+q(f,5381,5392)*520
   z[hidden]=old[hidden]
  else:jewel_stage(z,f)
  return clean_rgb(z)
 if f<5509:
  z=jewel_stage(gridcut(f),f)
  if f>=5480:
   sf=sk.Surface(2560,1440);ps.b=sf.getCanvas();ps.b.clear(0);ps.b.scale(2,2);m_overlay(f)
   ar=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
   ar=cv.resize(ar,(1280,720),interpolation=cv.INTER_AREA);a1=ar[:,:,3:4].astype('f')/255
   z=np.rint(z*(1-a1)+ar[:,:,:3]*a1).astype('uint8')
  return clean_rgb(z)
 if f<5535:
  def show(f):
   leg(f)
   if f>=5522:streak(563,435,*legcursor(f)[:2],N)
   cursor(*legcursor(f))
   ss,t=speech(f,[(5509,'I can see you'),(5522,'I can see you in')]);caption(ss,f,t)
  return clean_rgb(jewel_stage(render(show,f),f))
 return render(action,f)


def mushroom(x,y,deg,s):
 with tr(x,y,deg,s):
  draw('M -134 3 C -147 -81 -87 -146 1 -144 C 85 -143 151 -65 134 4 Q 104 81 -1 73 Q -117 79 -134 3 Z',grad(0,-150,-36,61,W,sun,'#ed9a55',mocha),N,5)
  for j in range(16):
   x=-112+j*14
   y=-sqrt(1-(x/133)**2)*130
   ln([(x,y+7),(x+1,y+10),(x+3,y+11+(j%4)*4)],a(mocha,.63),1.6)
  arc(0,-12,119,208,69,W,5,118)
  for i in range(5):
   arc(1,-9,109-i*4,316,28+i*4,a(mocha,.59),1.8,109)
  oval(0,7,136,62,grad(0,-51,0,65,mocha,'#422338',mocha),N,4)
  for i in range(43):
   v=i*360/43
   line(*pol(0,8,37,v)[0:1],7+21*sin(radians(v)),124*cos(radians(v)),7+52*sin(radians(v)),a(sun,.68),1.6)
  oval(0,7,133,59,None,paper,6)
  oval(0,7,137,63,None,N,3)
  draw('M -41 4 Q -46 -16 -3 -18 Q 36 -19 42 -3 L 54 107 Q 7 152 -51 109 Z',grad(-47,0,49,10,oak,sun,W,sun,'#bd7145'),N,4)
  for i in range(6):
   line(-36+4*i,17, -38+4*i,65+i*7,a(mocha,.46),1.3)
  oval(1,106,52,24,sun,N,4);oval(1,104,43,17,None,oak,1.2)
def spoon(x,y,ang,s):
 with tr(x,y,ang,s):
  box(-13,-1000,47,998,grad(-13,0,36,0,N,U,H,sun,N),N,4,8)
  box(4,-936,8,848,L)
  for i in [0,1,2]:box(-22,-179+i*17,63,13,metal(-22,0,63,0),N,2,5)
  draw('M -9 -117 C -85 -79 -165 80 -39 124 C 78 152 144 2 31 -114 Z',grad(-79,0,105,70,N,T,H,W,A,U,N),N,6)
  draw('M 4 -100 C -63 -57 -123 72 -29 106 C 42 121 115 6 21 -96 Z',grad(10,85,-24,-97,B,T,N,ol,W),W,2)
  draw('M -50 -3 Q -69 62 -21 90 Q -80 86 -50 -3 Z',sky)
  arc(1,3,66,11,53,H,3,84)
def crockery(f):
 t=q(f,5535,5559)
 box(-10,-10,1300,740,grad(360,0,540,950,'#372344',U,'#6e3857'))
 for i in range(-3,20):
  line(i*96,0,i*96-449,721,a(pink,.32),18)
  line(i*96+34,0,i*96-415,721,a(L,.42),1)
 with tr(607-237*t,615-37*t,10-22*t,1+t*.43):
  oval(0,28,858,314,N)
  oval(0,11,853,311,grad(0,0,0,265,B,H,V,B),N,6)
  oval(0,0,856,302,rad(0,0,768,W,'#ffefc8','#8d92ad',W),N,6)
  for r,c,w in [(848,G,6),(836,N,4),(824,G,2),(794,ol,12),(781,sun,3),(745,ol,2),(671,A,2),(628,A,2)]:
   oval(0,0,r,r*.35,None,c,w)
  for i in range(56):
   with tr(764*cos(radians(i*360/56)),267*sin(radians(i*360/56)),i*360/56-90):
    poly([(-29,0),(0,-7),(29,0),(0,7)],jade,N,1)
  for i in range(4):arc(0,0,576-i*12,205,129,a(jade,.2),3,178-i*10)
  oval(80,-47,194,26,a(D,.32))
  for j in range(38):
   xx=5+(j*656%900)-460
   oval(xx,65*sin(j*53)+13,3+j%8,3,mocha,N,1)
def dish(f):
 t=q(f,5535,5558)
 crockery(f)
 # Cap turns on its stem and the chasing cursor nearly touches it.
 x=seq(f,5535,782,5542,652,5550,528,5558,286)
 y=seq(f,5535,221,5543,267,5550,241,5558,166)
 for j in range(3):
  xx=x-22+j*43;yy=y-153
  curve=sk.Path().moveTo(xx,yy).cubicTo(xx-35,yy-63,xx+49,yy-116,xx-5,yy-194)
  path(curve,None,a(W,.55),2.7)
 mushroom(x,y,-33+91*t,1.13+.43*t)
 k=q(f,5542,5559);xx=seq(f,5535,907,5543,790,5551,591,5558,476);yy=seq(f,5535,311,5544,433,5551,362,5558,321)
 streak(xx+262*t,yy+91*t,xx,yy,W)
 cursor(xx,yy,10-45*q(f,5535,5541)+6*t,1.65)
 spoon(1337-886*k,640-224*k,42-63*k,2.04+1.41*k)
 if f>=5555:
  with tr(1553-438*q(f,5554,5559),0,-12):
   box(0,-440,400,1540,N)
   for i in [12,22,68,87]:box(i,-480,6,1740,L if i!=68 else V)
def leaf(x,y,r,sz,c):
 with tr(x,y,r,sz):
  draw('M 0 0 C -59 -29 -60 -111 0 -140 C 31 -118 69 -38 0 0 Z',grad(-37,-40,35,-45,c,c,sea),N,2.3)
  draw('M 0 -137 Q -8 -72 0 0 C -59 -29 -60 -110 0 -137 Z',a(teal,.27))
  line(0,-132,0,5,sun,1.4)
  for i in range(7):
   for j in (-1,1):line(0,-13-i*14,j*(13+16*sin(i*.5)),-37-i*14,a(sun,.55),1)
def pot(x,y,s,ang,wind):
 with tr(x,y,ang,s):
  for j in range(9):
   rot=(j-4)*20+sin(j*9+wind)*4;u,v=pol(0,-144,128+58*cos(j*2),rot-90)
   line(0,-124,u,v,N,6);line(0,-124,u,v,jade,2)
   leaf(u,v,rot,.7+.22*cos(j),[jade,'#569888','#92b883'][j%3])
  poly([(-93,-131),(93,-131),(69,0),(-69,0)],grad(-86,0,96,0,mocha,'#bd6544',sun,'#ec9455',oak),N,4)
  for i in range(7):line(-77,-33+i*4,77,-33+i*4,mocha,1.4)
  for j in range(7):
   xx=-60+j*20
   poly([(xx-10,-72),(xx,-99),(xx+10,-72),(xx,-45)],U,N,1)
   dot(xx,-72,4,sun)
  box(-103,-151,206,32,grad(-100,0,112,0,N,sea,jade,N),N,4,7)
  line(-98,-142,98,-142,sun,3);box(-84,-7,168,9,B,N,2)
def sill(f,hero=True):
 t=q(f,5559,5593);g=1-(1-t)**2
 box(0,0,1280,720,grad(0,0,360,660,'#315d78',teal,'#ffdf9c','#f28361'))
 with tr(0,0,-7+7*t):
  dot(880-221*t,284,182,rad(850-221*t,243,197,W,sun,'#f7ae6b'))
  for i in range(5):dot(880-221*t,284,197+i*13,None,a(W,.54),1)
  for i in range(33):
   x=-56+i*62-234*t;h=32+(i*137%116)
   box(x,559-h,59,h+53,a(jade,.53))
   for j in range(4):box(x+6+j*13,565-h,6,19,a(W,.55))
  for i in range(13):
   xx=179*i-861*g
   line(xx,-70,xx,750,a(W,.42),2)
   if i%2==0:
    box(xx-26,-100,52,941,grad(xx-25,0,xx+25,0,N,sea,jade,ol),N,3)
    box(xx+15,-100,3,950,sun)
  for i in range(5):
   x=i*380-727*g
   poly([(x,-40),(x+173,-40),(x-172,666),(x-427,666)],a(W,.21))
 # Foreground mullions rush past the empty place on the shelf.
 with tr(660,468,8-15*t,1.04+.18*t):
  with tr(-764+764*g,0):
   box(-1874,0,3640,170,grad(0,0,0,113,G,mocha,N),N,5)
   box(-1800,18,3550,11,metal(0,18,0,11),N,2)
   for i in range(-100,99):
    x=19*i;line(x,36,x,43+10*(i%6==0),sun,1)
   for xx in [-376,460]:
    oval(xx,5,125,15,a(N,.52))
    pot(xx,0,1.34 if xx<0 else .95,0,f*.18)
   oval(0,0,143,13,None,sun,3)
   for j in [-1,1]:
    for i in range(13):
     y=-225+17*i;x=(140-i*2.7)*j
     line(x,y,x-1.3*j,y+7,sun,3)
    for i in range(8):line(18*i*j,-225,18*i*j+7*j,-225,sun,3)
   for j in [-1,1]:line(j*39,-96,j*156,-96,a(W,.78),2)
   cross(0,-96,22,N)
 c=seq(f,5559,476,5565,321,5573,941,5583,698,5593,646)
 yy=seq(f,5559,321,5565,412,5573,283,5581,385,5593,368)
 if hero and f<=5581:streak(c-193*cos(.2*(f-5572)),yy+67,c,yy,N)
 if hero:cursor(c,yy,-28+46*sin((f-5559)*.18)*(1-t)+12*t,1.65-.17*t)
 for i in range(3):
  x=1113+i*795-3164*g
  with tr(x,14,-12+5*t):
   box(-48,-172,177,1200,N)
   for k in [0,19,59,93,115]:box(k,-143,4,1120,metal(k,0,6,0))
 with tr(-85-144*t,873,-23):
  for j in range(5):leaf(j*86,j*22,24-j*9,2.25-(j%2)*.34,sea)
 if f>=5580 and hero:
  p=q(f,5579,5596)
  for j in [-1,1]:
   with tr(641,361,4-6*p,j,j):
    box(-1075,-741+240*p,2220,351,N)
    line(-1004,-391+240*p,991,-391+240*p,G,4)
    for k in range(57):line(-851+k*30,-410+240*p,-842+k*30,-397+240*p,L,2)
def action(f):
 if f<5594:
  if f<5559:dish(f)
  else:sill(f)
  if f<=5583:
   txt,at=speech(f,[(5535,'I can see you in most'),(5548,'I can see you in most everything')])
   caption(txt,f,at)
 elif f<5682: windows(f)
 else:device(f)


@cache(None)
def window_pic(i):
 old=ps.b
 try:
  if i==0:
   z=render(leg,5515,1);z=jewel_stage(z,5515)
  elif i==1:
   def tableware(f):
    crockery(f);mushroom(533,337,27,1.46);spoon(959,524,41,1.97)
   z=render(tableware,5545,1)
  else:z=render(lambda f:sill(f,False),5593,1)
  return sk.Image.fromarray(cv.cvtColor(z,cv.COLOR_RGB2RGBA),colorType=sk.ColorType.kRGBA_8888_ColorType)
 finally:ps.b=old
def windowface(j,f):
 with tr():
  clip(0,0,640,320)
  if j!=3:
   d=sin((f-5593)*.084+j)
   pic(window_pic(j),-22+d*12,-33+11*d,686,386)
  else:
   box(0,0,640,320,rad(365,152,395,D,N))
   dial(335,205,198,3*f*.7,G);tick(335,205,163,144,9-f,L,1.1)
   wheel(70,81,117,f*1.62);wheel(598,285,102,-f*1.9)
   if f<5667:lever(339,287-q(f,5659,5681)*32,14+4*sin(f*.21),2.34)
 for rr,col,k in [(11,N,21),(4,metal(0,0,640,0),6),(1,W,1.2)]:
  box(-rr,-rr,640+rr*2,320+rr*2,None,col,k)
 box(-17,-48,675,39,[D,sea,U,N][j],N,3)
 for i in range(17):line(283+i*15,-41,288+i*15,-28+11*(i%4==0),sun,.9)
 for i in range(3):dot(579+23*i,-29,6,[G,W,teal][i],N,.9)
 tag(['01 / BRACE','02 / CAP','03 / SILL','04 / RETURN'][j],103,-29,18,W)
 for x in (-8,648):
  for y in (0,324):bolt(x,y,7)
def panecorner(j,f,amt):
 # Four window corners crowd the point at different rates.
 sx=1 if j%2 else -1;sy=1 if j>=2 else -1
 pressure=seq(f,5594,132,5622,102,5634,81,5648,52,5656,46,5664,18,5680,0)
 gap=pressure+(1-amt)*551
 xx=640+sx*(gap+10);yy=353+sy*(gap*.61+25)
 if j==3:yy+=16
 if j==2:yy+=10
 if j==0:yy+=6
 w=635+97*(1-amt);h=311+81*(1-amt)
 skew=[-71,106,-101,51][j]*(1-.32*amt)
 def pos(x,y):
  return xx+sx*x+sy*y*.08,yy+sy*y+skew*x/w
 pts=[pos(0,0),pos(w,-34),pos(w,h+29),pos(-31,h)]
 if sx<0:pts=[pts[1],pts[0],pts[3],pts[2]]
 if sy<0:pts=[pts[3],pts[2],pts[1],pts[0]]
 if j==2 and f<5618:
  # Start with the sunset full width and compress the window into its own print.
  points=[(42,61),(1239,61),(1239,657),(42,657)]
  k=q(f,5593,5617)
  pts=[(mix(u,x,k),mix(v,y,k)) for (u,v),(x,y) in zip(points,pts)]
 return pts
def windows(f):
 t=q(f,5593,5629);z=q(f,5664,5681)
 box(0,0,1280,720,rad(639,359,810,D,N,K))
 rayfan(640,365,87,980,0,360,105,a(H,.2))
 dial(640,368,287-113*t,19+66*t,L)
 for r in range(4):dot(640,368,55+22*r,None,a(H,.36),1)
 # Different vanishing planes meet at a single off-centre lead screw.
 with tr(640,361,seq(f,5593,0,5612,-12,5636,7,5656,-4,5681,-16),1+.14*z):
  with tr(-640,-361):
   for j in [2,0,1,3]:
    launch=[5594,5602,5593,5612][j]
    if f<launch:continue
    take=q(f,launch,launch+[22,21,24,23][j])
    pts=panecorner(j,f,take)
    with project(640,320,pts):windowface(j,f)
 if f<5606:
  u=1-q(f,5593,5606)
  for j in [-1,1]:
   with tr(641,361,-2,j,j):
    box(-1088,-753+221*u,2250,351,N);line(-1104,-402+221*u,1100,-402+221*u,G,4)
 # The pointer tries three exits before losing the remaining space.
 xx=seq(f,5594,646,5605,459,5610,509,5623,734,5631,700,5644,564,5656,633,5661,605,5671,520,5681,410)
 yy=seq(f,5594,368,5605,296,5610,342,5623,307,5631,366,5644,423,5656,347,5661,364,5671,435,5681,462)
 rot=seq(f,5594,-16,5605,-38,5623,32,5638,-7,5644,-29,5656,17,5667,-14,5681,-25)
 if f>=5655:
  streak(645,350,xx,yy,sun,8)
 cursor(xx,yy,rot,1.46+.38*z)
 if f<5661:
  v,t0=speech(f,[(5597,"I'M"),(5607,"I'M SEARCHING"),(5622,"I'M SEARCHING FOR"),(5635,"SEARCHING"),(5648,'SEARCHING FOR'),(5655,'SEARCHING FOR YOU')])
  if v:
   w=min(942,57*len(v)+66)
   cx=640+(1-q(f,t0,t0+4))*48
   with tr(cx,110 if f<5635 else 594,-4 if f<5635 else 4):
    box(-w/2-13,-53,w+26,108,N,G,2)
    word(v,0,0,w-21,75,sun if f>=5655 else W,'i')
    for j in [-1,1]:
     for k in range(3):
      line(j*(w/2+21+k*12),-46,j*(w/2+29+k*12),47,G,4)
 else:
  k=q(f,5660,5666)
  with tr(640-253*q(f,5666,5679),206-56*k-17*q(f,5672,5681),-9+4*k,.99-.395*q(f,5666,5679)):
   for off,c in [(-11,D),(11,G),(0,N)]:word('EVERYWHERE',off,0,1084*k+100,141,N,'i',c,10)
   word('EVERYWHERE',0,0,1084*k+100,141,paper,'i',N,2)
  if f<5678:caption('Searching for you',f,5661,640,644,22)
 if f>=5667:
  # A press descends through the fourth panel and fills the field.
  u=q(f,5667,5681)
  corners=panecorner(3,f,1)
  mat=cv.getPerspectiveTransform(np.float32([(0,0),(640,0),(640,320),(0,320)]),np.float32(corners))
  px,py,pw=mat@np.array([339,287-q(f,5659,5681)*32,1])
  theta=seq(f,5593,0,5612,-12,5636,7,5656,-4,5681,-16)
  rx,ry=px/pw-640,py/pw-361
  x0=640+(rx*cos(radians(theta))-ry*sin(radians(theta)))*(1+.14*z)
  y0=361+(rx*sin(radians(theta))+ry*cos(radians(theta)))*(1+.14*z)
  with tr(mix(x0,989,u),mix(y0,375,u),mix(theta+14+4*sin(f*.21),16,u),mix(2.34,3.42,u)):
   lever(0,0,0,1)


def rail(x,y,ang,s,offset=0):
 with tr(x,y,ang,s):
  box(-920,-32,1840,64,metal(0,-32,0,64),N,4,6)
  box(-920,-19,1840,38,grad(0,-15,0,30,N,D,N),N,2)
  for j in range(-22,23):
   xx=41*j+offset%41;line(xx,-13,xx-19,12,a(L,.84),5)
  line(-918,-28,919,-28,W,2)
def crank(x,y,u,v,wd=22):
 l=hypot(u-x,v-y)
 with tr(x,y,degrees(atan2(v-y,u-x))):
  box(-wd,-wd,l+2*wd,wd*2,metal(0,-wd,0,wd*2),N,3,wd)
  box(28,-.38*wd,max(2,l-56),.76*wd,D,N,1,.38*wd)
  for p in [0,l]:bolt(p,0,wd*.73)
def rubber(f):
 # Horizontal feed taken from the wheel at the left. The type is mounted on folding brass cheeks.
 u=q(f,5744,5750);v=q(f,5749,5753)-.25*q(f,5753,5756)+.25*q(f,5756,5759)
 release=q(f,5776,5795)
 with tr(600-1010*release,523+55*v+345*release,-8-16*release):
  box(-1220,-103,2440,206,N,G,5)
  for j in [1,-1]:line(-1000,96*j,1210,96*j,H,2)
  step=seq(f,5682,784,5709,620,5736,262,5747,0)
  dx=92
  for i in range(-14,21):
   xx=(i-6)*dx+step
   if xx>888 or xx<-829:continue
   h=19*(1-v*.77)*(1-2*(i%2))
   cl=grad(0,0,dx,0,*( [D,U,'#a664cf'] if i%2 else ['#322b5d',B,N]))
   with project(dx,152,[(xx,-76+h),(xx+dx,-76-h),(xx+dx,76-h),(xx,76+h)]):
    box(0,0,dx,152,cl,N,2)
    for y in (3,143):
     line(0,y,dx,y,G,1.7)
     for j in range(9):line(5+j*10,y,5+j*10,y+(-1 if y>70 else 1)*(5+5*(j%4==0)),L,1)
    for x0 in (7,85):
     for y0 in (22,128):dot(x0,y0,2,G)
    if f>=5748 and 0<=i<12:
     c='TRANSFORMING'[i];w=72 if c not in 'IM' else 25 if c=='I' else 80
     word(c,46,77,w,91+10*(1-u),paper,'i',N,2)
    else:
     for j in range(12):line(13,32+j*8,77,32+j*8,a(H,.21),1)
     if i%3==1:star(46,77,23,L)
     else:
      for k in range(3):ln([(23+k*13,58),(37+k*13,77),(23+k*13,96)],a(sun,.7),3)
def keycoords(f):
 # A series of catches on the same carriage, then a full stroke.
 x=seq(f,5682,989,5701,843,5710,767,5724,705,5736,748,5748,684,5753,668,5776,667,5794,848,5809,1050)
 y=seq(f,5682,375,5693,409,5708,276,5718,374,5728,252,5735,337,5746,224,5753,489,5756,464,5760,488,5775,488,5789,395,5809,265)
 ang=seq(f,5682,16,5707,9,5724,-7,5737,-8,5747,1,5753,-8,5775,-8,5796,14,5809,32)
 sc=seq(f,5682,3.42,5705,3.85,5724,4.18,5753,3.29,5776,3.29,5794,4.24,5809,4.44)
 return x,y,ang,sc
def printshop(f):
 fz=f-5682
 t=q(f,5682,5753);st=q(f,5776,5809)
 x,y,ang,scale=keycoords(f)
 box(0,0,1280,720,grad(0,0,1280,720,ol,N,D,sea,N))
 rayfan(715,381,331,1034,-36,360,151,a(V,.23))
 for p in range(4):
  arc(764,358,301+p*28,fz*-3+47*p,280,a(sun,.49),1.6)
 dial(814,352,367+52*t,7*fz*.19,a(sun,.65))
 # Interlocked gears on a tilted bed. The drive pin, connecting rod and carriage share endpoints.
 with tr(0,-144*st):
  rail(554,209,-18,1.2,-f*5)
  ax=142+111*t;ay=468-96*t
  th=117+fz*3.77+.32*(y-337)
  wheel(ax,ay,343,th)
  wheel(ax+325,ay-332,118,-th*343/118)
  wheel(ax+170,ay-448,78,th*343/78)
  gear=pol(ax,ay,210,th-118)
  crank(*gear,515,ay-34,24)
  crank(515,ay-34,x-48,y-267+144*st,22)
  bolt(*gear,26)
  wheel(1288-180*t,428,214,-th*1.5)
  wheel(1240-161*t,119,96,th*3.2)
  rail(1173,252,76,.89,-f*5)
  for j in [0,1]:
   with tr(992+j*85,-39,21):
    box(-7,-60,14,590,metal(-7,-60,14,0),N,2)
  # The narrow coupling plate is forced against its stop.
  if 5723<=f<=5778:
   with tr(x,y-48,ang):
    ll=212+209*(1-q(f,5723,5738))
    for side in [1,-1]:
     with tr(0,0,0,side,1):
      box(ll,-91,311,108,grad(0,-91,0,111,N,B,N),L,2)
      for k in range(11):line(ll+24*k,-31,ll+24*k+18,-79,G,7)
      box(ll-7,-102,24,133,metal(ll-7,0,24,0),N,2,5)
      bolt(ll+4,-81,8);bolt(ll+4,11,8)
def inkseed(f):
 t=q(f,5751,5754)
 if t==0:return
 x,y,ang,mag=keycoords(f)
 zz=q(f,5776,5809)
 d=q(f,5783,5809)
 u=mix(688,611,zz);v=mix(482,433,zz)
 rad1=t*(16+20*zz+60*d*d)
 if f<5804:
  # Cohesion breaks after the upper platen has lifted.
  head_x=x-93*sin(radians(ang))
  head_y=y-37
  if f>=5776:
   wid=9+12*(1-zz)
   ribbon=sk.Path().moveTo(u-wid,v).cubicTo(u-36,v-90,head_x+15,head_y+55,head_x-26,head_y)
   ribbon.lineTo(head_x+25,head_y).cubicTo(head_x+24,head_y+79,u-21+wid,v-81,u+wid,v).close()
   path(ribbon,N,V,2)
 for i in range(4):
  rr=rad1+8+i*9
  arc(u,v,rr,55*i+f,137,a(lilac,.61),2,rr*.57)
 dot(u,v,rad1,N,V,2.4)
 arc(u,v,.81*rad1,197,48,V,2+7*d)
 dot(u-.34*rad1,v-.52*rad1,.14*rad1,W)
 if f>=5804:
  for i in range(3):
   ti=q(f,5803,5809)
   dot(u+76+86*i+68*ti,v-51-52*i+132*ti,10*(1-ti)+.5,N)
def device(f):
 t=q(f,5776,5809);open_=q(f,5779,5808)
 x,y,ang,sc=keycoords(f)
 # Split along the paper's diagonal. The arch on the next shot emerges through the opening.
 box(0,0,1280,720,W);grid(False);dial(690,463,420,4,a(U,.36))
 for i in range(32):
  xx=66*i-160;line(xx,0,xx-308,710,a(U,.1),i%4+1)
 with tr():
  if f>=5779:
   s=open_*1150
   # Clipping to the rising edge of the paper keeps the underlying registration marks fixed.
   p=polygon([(-410,-1490),(1780,-1490),(1710,1290-s*1.34),(-410,786-s*1.34)])
   crop(p)
  printshop(f)
 if 5779<=f<=5808:
  p=1290-open_*1541
  for off,col,w in [(7,G,9),(-2,N,8),(-12,H,3)]:
   line(-410,p-504+off,1710,p+off,col,w)
 if f<5796:rubber(f)
 if 5753<=f<5763:
  z=q(f,5752,5764)
  rayfan(668,464,165+84*z,664,-169,163,58,a(sun,.86*(1-z)))
 # Thrust and release of the same key, with the cursor sliding under it.
 for k in range(2):
  if f>=5748 and f<=5754:
   with tr(x,y-46*(k+1),ang,sc):box(-51,-71,102,69,a([L,V][k],.41),None,1,6)
 inkseed(f)
 lever(x,y,ang,sc)
 if f<5780:
  # The axle is in front of the feed belt.
  with tr(-209-360*q(f,5776,5784),-163,0,1):wheel(0,0,367,-f*2.8)
  with tr(1443+210*q(f,5764,5788),722,0,1):
   wheel(0,0,312,88-f*2.7)
 xx=seq(f,5682,410,5697,546,5709,452,5725,585,5736,439,5748,576,5753,422,5761,424,5776,423,5794,384,5809,380)
 yy=seq(f,5682,462,5697,387,5709,331,5725,388,5736,430,5748,342,5753,367,5775,367,5794,454,5809,469)
 if 5748<=f<5759:streak(610,398,xx,yy,W)
 cursor(xx,yy,seq(f,5682,-25,5702,19,5715,42,5730,17,5749,3,5753,-5,5776,-5,5809,-36),1.8+.23*t)
 if f<5798:
  s,at=speech(f,[(5685,'But'),(5691,'But somehow'),(5710,'But somehow you'),(5723,'But somehow you ...'),(5735,'But somehow you ... stop')])
  if s:
   # Full phrase follows the rim, leaving the platen and the printed ribbon clear.
   with tr(306-59*q(f,5706,5722),130-38*q(f,5708,5716),-10+7*q(f,5723,5743)):
    dw=min(536-119*q(f,5705,5722),36*len(s)+51)
    box(-dw*.5-11,-45,dw+22,92,N,G,2)
    word(s,0,0,dw-22,48 if len(s)<=15 else 33,W,'i')
    line(-dw*.5,55,dw*.5,55,G,3)
 if f>=5800:
  stroke_text("I'M",180,137,254,157,W,N,-5,'i',4)
  line(54,242,311,221,G,7)


if __name__=='__main__':
 if sys.argv[1]=='see':
  w=int(sys.argv[2]);n=int(sys.argv[3]);fs=list(map(int,sys.argv[5:]));h=round(w*9/16)
  thumb=Image.new('RGB',(w*n,h*ceil(len(fs)/n)))
  for i,f in enumerate(fs):
   b=Image.fromarray(composite(f)).resize((w,h),Image.Resampling.LANCZOS)
   pen=ImageDraw.Draw(b);pen.rectangle([0,0,36,16],N);pen.text((3,0),str(f),W)
   thumb.paste(b,(i%n*w,i//n*h))
  thumb.save(HERE/sys.argv[4],quality=94)
 elif sys.argv[1]=='raw':
  l,h=map(int,sys.argv[2:])
  p=sp.Popen(['ffmpeg','-v','error','-nostdin','-y','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','pipe:0','-c:v','libx264rgb','-crf','0','-threads','2','-preset','ultrafast','-g','30',str(HERE/f'r3_{l}_{h}.mkv')],stdin=sp.PIPE)
  for f in range(l,h+1):
   z=composite(f)
   if f in (5396,5418,5448,5464,5478,5501,5515,5545,5577,5621,5669,5715,5753,5789,5809):Image.fromarray(z).save(HERE/f'F{f}.png')
   p.stdin.write(z.tobytes())
  p.stdin.close();assert p.wait()==0
