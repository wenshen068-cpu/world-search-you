"""The return key. Cap base at local (0,0), escapement mounted behind it."""
from press import *
RETURN_MARK=[(30,-59),(30,-42),(25,-38),(-15,-38),(-15,-30),(-32,-42),(-15,-54),(-15,-46),(20,-46),(20,-59)]
def metal(x,y,w,h):
 return grad(x,y,x+w,y+h,'#733f24','#c07d36',L,'#fff1b4',G,'#a55b25','#6e3c2e',L,'#b96d24')
def rack(w,h,x,y):
 box(x,y,w,h,metal(x,y,w,0),K,1.2)
 for t in range(3,int(h),4):
  line(x+2,y+t,x+w-2,y+t,a(N,.4),.52)
  line(x+2,y+t+1,x+w-2,y+t+1,a(W,.8),.55)
def lever(x,y,deg,s=1):
 with tr(x,y,deg,s):
  for i in [1,-1]:
   u=i*24
   box(u-4,-174,8,130,metal(u-4,0,8,0),N,1.6)
  rack(21,113,-10.5,-161)
  for j in range(8):
   t=-133+9*j
   ln([(-17,t+4),(-12,t+8),(12,t+8),(17,t+5)],N,4.5)
   for w,c in [(5,N),(3.2,'#aaa5b4'),(1.1,W)]:
    line(-16,t+4,16,t-3,c,w)
  box(-36,-158,72,19,metal(-36,0,72,0),N,2,3)
  for i in [-1,1]:bolt(24*i,-148,4.5)
  # A cast, stepped return key with bevelled corners and a bent-arrow inlay.
  box(-54,-55,108,55,grad(-54,0,54,0,N,D,'#352855',N),N,2,9)
  box(-52,-14,104,11,metal(-52,0,104,0),K,1.2,5)
  for i in range(23):line(-44+4*i,-17,-43+4*i,-12,H,.65)
  box(-54,-74,108,57,grad(-42,-84,39,-7,L,G,R,L),K,2,10)
  box(-49,-70,98,49,grad(0,-70,0,-21,'#786497',D,N),W,.75,7)
  box(-46,-67,92,43,None,'#a18bb9',.67,5)
  for u in [-41,41]:
   for v in [-60,-31]:dot(u,v,1.3,G)
  sign=RETURN_MARK
  with tr(1,1.7):poly(sign,K)
  poly(sign,W)
  line(-44,-72,38,-72,W,1.5)
  star(42,-15,5)
def wheel(x,y,r,t):
 with tr(x,y,t,r/100):
  for j in range(32):
   with tr(0,0,j*360/32):box(-6,-104,12,16,R,N,1)
  for rr,c in [(97,N),(94,G),(90,N),(85,R),(81,B),(76,N)]:dot(0,0,rr,c)
  for j in range(6):
   with tr(0,0,j*60):
    box(-6,-81,12,74,metal(-6,0,12,0),N,1);bolt(0,-87,4)
  tick(0,0,78,96,0,L,1,4,8)
  dot(0,0,31,metal(-30,0,60,0),N,2);dot(0,0,24,D,N,1.5);star(0,0,21)
def at(f):
 return seq(f,5682,276,5705,266,5718,301,5727,253,5736,257,5747,303,5753,380,5756,369,5760,380,5772,380,5778,359,5798,327,5809,253)
def instrument(f):
 y=at(f);u=(1-q(f,5681,5699))*1190;push=q(f,5776,5798);hs=q(f,5800,5809)
 rot=seq(f,5682,0,5706,0,5727,-5,5750,6,5753,0,5775,0,5799,9,5809,19)
 with tr(u):
  if f<5798:
   box(57-190*push,56-110*push,1166+380*push,531+295*push,N,N,3)
   clip(59-190*push,58-110*push,1162+380*push,527+295*push)
  box(0,0,1280,720,P)
  with tr(640,380,0,1+1.33*push):
   with tr(-640,-380):
    grid(False)
    for side in [-1,1]:
     with tr(640,0,0,side,1):
      wheel(452,282,133,(y-250)*.42)
      wheel(550,133,44,-(y-250)*1.28)
      for off in [0,23]:
       box(164,72+off,430,15,N)
       box(167,74+off,429,10,metal(0,74+off,0,10))
       for j in range(18):line(171+j*23,78+off,177+j*23,78+off,N,.9)
      for i in range(7):
       x=319+35*i
       line(x,416,x+10,400,U,1.8)
      for py in [177,347]:
       box(222,py-16,67,32,D,N,2);bolt(247,py,10);bolt(276,py,6)
      box(199,107,33,258,metal(199,0,33,0),N,2,5)
      box(209,126,12,220,N,N,1,4)
      for i in range(45):line(233,122+5*i,240+(i%5==0)*12,122+5*i,N,.85)
      dy=y-140
      ln([(15,dy),(212,dy),(354,281)],N,24)
      ln([(15,dy),(212,dy),(354,281)],metal(50,dy-19,0,44),17)
      ln([(15,dy),(212,dy),(354,281)],D,4)
      for x0,y0 in [(212,dy),(354,281)]:bolt(x0,y0,14)
      line(94,dy,94,45,K,3)
      box(80,dy-10,28,20,metal(81,0,26,0),K,2,3)
    dial(640,259,177,y*.12,a(R,.62))
    tick(640,259,147,90,-y*.25,U,1,5,13)
    for i in [-1,1]:
     arc(640,259,187,90*i+7,67,U,6)
     line(640+i*165,380,640+i*76,380,U,1.4)
    oval(640,385,40+16*q(y,274,380),3+3*q(y,274,380),a(K,.24))
    cross(640,380,19)
    for k in range(4):line(640-3+k*2,0,640-3+k*2,y-140,N,.9)
    lever(640+(1-push)*0+push*40,y+56*push,rot)
    if 5753<=f<=5762:
     t=q(f,5752,5763)
     for i in [-1,1]:line(640+i*(58+26*t),373-9*t,640+i*(70+50*t),355-8*t,a(R,1-t),2)
    if f<5753:
     dot(720,399,6+5*push+13*hs,N)
     dot(721,397-3*hs,1+hs*2,W)
  if f>=5753:
   from contact_ink import wet
   wet(f)
  if f<5793:
   with tr(0,445+355*push):
    box(0,0,1280,144,N);line(0,3,1280,3,G,3)
    for j,ch in enumerate('TRANSFORMING'):
     x=88+j*92;h=95;v=(18+5*sin(.13*f+j))*(1-2*(j%2))
     y=73+27*(1-q(f,5683+j,5700+j))
     with project(92,h,[(x,y-48+v),(x+92,y-48-v),(x+92,y+48-v),(x,y+48+v)]):
      box(0,0,92,h,grad(0,0,92,0,*([D,U] if j%2 else [B,N])))
      line(0,3,92,3,G,1.7);line(0,h-5,92,h-5,V,2)
      for i in range(1,22):line(i*4,h-11,i*4,h-(16 if i%4 else 21),H,1)
      if f>=5748:word(ch,46,40,43 if ch!='I' else 14,48,W,'b')
      else:
       for k in range(9):line(12,24+k*5,78,24+k*5,a(H,.45),1)
       if j in [1,5,10]:star(46,43,14)
 if f<=5776:bezel(f,'ALIGN')
 if f<=5776:
  text=next((t for l,t in [(5735,'But somehow you ... stop'),(5723,'But somehow you ...'),(5710,'But somehow you'),(5691,'But somehow'),(5685,'But')] if f>=l),'')
  if text:cap(text,640,629,24)
 if f>=5800:
  word("I'M",141,143,201,141,W,'b',N,4)
  line(38,230,239,230,G,7)
 cursor(572+2*(5756<=f<=5761)-91*push-25*hs,380+12*hs,-12*hs,1+.67*push)

