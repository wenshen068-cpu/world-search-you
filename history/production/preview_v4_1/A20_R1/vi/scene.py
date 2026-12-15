"""R1 VI. Source space is the A19 global frame clock throughout."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from _vi_lib import *
sys.path.pop(0)
from motif import star,relic
SIZE=(1280,720)
BRASS='#d79c49'
def stripes(b,x,y,w,col,spacing=5):
 for i in range(0,w,spacing):
  ln(b,[x+i,y,x+i+3,y-5],col)
def plus(b,x,y,c):
 ln(b,[x-8,y,x+8,y],c);ln(b,[x,y-8,x,y+8],c)
def clear_satellite(z,k):
 # R43 actor/satellite is baked into RGBA, outside the primary pin's matte.
 # Carry this pose's lower fringe back up to the ink shadow of the primary pin.
 x,y=[(571,369),(574,356),(567,343),(564,337)][k-1]
 yy,xx=np.mgrid[-36:37,-31:32].astype(np.float32)
 mask=I.new('L',(63,73))
 pts=[(-3,-31),(2,-31),(9,-13),(14,-8),(26,-3),(26,3),(13,10),(8,17),
      (4,32),(-4,32),(-11,12),(-26,4),(-26,-3),(-12,-10)]
 ID.Draw(mask).polygon([(31+i,36+j) for i,j in pts],255)
 mask=mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
 # Bend the sampled strokes toward the parting and preserve their ink texture.
 v=np.maximum(35-yy,0)
 sample_x=x+xx+v*(.056-.0035*xx)-.00145*v*v
 sample_y=y+yy+1.08*v
 band=cv.remap(np.asarray(z),sample_x,sample_y,cv.INTER_CUBIC)
 shadow=np.maximum(xx-(13+.43*yy),-24-yy+.24*xx)
 shade=np.clip(.5+shadow*.38,0,1)[:,:,None]
 band[:,:,:3]=np.rint(band[:,:,:3]*(1-shade)+shade*np.array([7,1,12])).astype(np.uint8)
 z.paste(I.fromarray(band),(x-31,y-36),mask)
@lru_cache(None)
def portrait(k):
 z=I.open(root/f'repair_R1_3_43/0006_K{k}_RGBA.png').convert('RGBA')
 clear_satellite(z,k)
 # Re-ink the multicolour enamel of the original pin, leaving the black enamel rim.
 x,y=[(522,237),(528,227),(519,215),(512,208)][k-1]
 m=I.open(P/f'art_batch01_v4_1/NAI_0006_K4_run01/v001/K{k}_star.png').convert('RGBA').getchannel('A')
 z.paste(N,(x,y,x+m.width,y+m.height),m.filter(ImageFilter.MaxFilter(5)))
 u,v=[(609,311),(614,304),(603,287),(598,279)][k-1]
 q=.488
 z=z.resize((round(z.width*q),round(z.height*q)),L)
 return z,640-round(u*q),346-round(v*q)
@lru_cache(5)
def archive(f):
 b=fx.stock(*SIZE,[27,34,57],91,1.4)
 k=pose(f)
 corner(b,31,29,1218,661,42,F)
 for j in range(5):
  r=300-j*13
  ID.Draw(b).arc((188+j*13,88+j*13,188+j*13+2*r,88+j*13+2*r),190,352,'#303751')
 for x in [65,1202]:
  for y in range(122,621,8):ln(b,[x,y,x+(14 if y%40==2 else 5),y],J)
 z,x,y=portrait(k)
 put(b,dial(max(0,6-int((f-5382)*.36))),77,43)
 # Independent contact-printed strips. The star has its own pin register.
 put(b,z,x,y)
 txt(b,69,59,'ARCHIVE_PLAYBACK   //   0006',20,F)
 for i in range(151):
  x=752+3*i;y=518-round(18+38*sin(i*.055)**8)
  ln(b,[x,518,x,y],'#36405e')
 for i in range(4):tx(b,763+i*141,540,str(700+i*50),15,F)
 if f>=5394:
  box(b,829,65,360,46,None,J)
  tx(b,1009,88,'SYS_CLK '+('12.14 23:59:59' if f<5400 else '12.15 00:00:00'),23,G)
 if 5410<=f<5455:
  txt(b,784,285,'Argon',130,W)
  ln(b,[782,382,1194,382],F,2)
  txt(b,785,413,'LAST_SEEN // 03:12:44',31,H)
 if f<5455:words(b,f,610,965,26)
 else:
  t=prog(f,5454,5462)
  txt(b,797,316,'Searching for you',33,H)
  a=fx.stamp('EVERYWHERE',158,'#fff8e8')[0]
  w=round(650+418*t)
  a=a.resize((w,119),L)
  m=a.getchannel('A').filter(ImageFilter.MaxFilter(9))
  b.paste(K,(640-w//2,532,640-w//2+w,651),m)
  put(b,a,640-w//2,532)
  ln(b,[640-w/2,662,640+w/2,662],G,4)
 return b
def brace(b,x,y,w,h):
 # Profile turned rail, with its own curved rim and a lacquered foot.
 x=int(x);y=int(y);w=int(w);h=int(h);a=x-w//2
 box(b,a,y-h,w,h,B,N,3)
 for i in range(3,w-3):
  t=i/w
  v=int(40*cos(6*t)+38*sin(37*t)**16-14+8*sin(i*1.7))
  c=(155+v,108+v,93+v)
  ln(b,[a+i,y-h+3,a+i,y-14],c)
 for j in range(8,w-5,7):
  ln(b,[(a+j+sin(i/19+j*.4)*2,y-h+i) for i in range(5,h-12,5)],'#6b4849')
 bh=round(.52*w);a-=4
 box(b,a,y-bh,w+8,bh,N,N,2)
 for i in range(3,w+5):
  t=i/(w+8)
  v=round(50*(sin(pi*t)**.5)-24+63*exp(-((t-.22)/.052)**2)+46*exp(-((t-.75)/.014)**2))
  ln(b,[a+i,y-bh+2,a+i,y-4],(68+v,48+v,105+v))
 for j in [y-bh+4,y-7]:ln(b,[a+3,j,a+w+5,j],H,1)
 for j in [-1,1]:stripes(b,round(x+j*w*.35)-6,y-bh//2+3,14,H)
@lru_cache(6)
def legstage(d):
 b=board(True).copy()
 corner(b,122,108,1036,446,36,U)
 for i in range(3):ln(b,[159,439+i*5,1103,439+i*5],B if not i else T,3-i)
 for x in (161,1121):fx.rivet(b,x,139)
 for t in range(0,110,6):ln(b,[740+t,435,774+t,387],T)
 brace(b,640,377+d,120,221)
 poly(b,[(151,118+d),(718,160+d),(718,222+d),(151,180+d)],'#9b6a5c',N,3)
 for i in range(6,57,4):
  ln(b,[(158+j,118+d+i+round(j*.074+1.6*sin(j/33+i))) for j in range(0,554,6)],'#613d38' if i%8 else '#deb793')
 for x in [179,677]:fx.rivet(b,x,145+round((x-151)*.074)+d,12)
 ruler(b,194,511,903,B)
 for x in (340,941):
  ln(b,[x,314,x,378],U,2)
  for v in range(316,379,8):ln(b,[x,v,x+12,v],U)
  for i in range(8):ln(b,[x+(1 if x<500 else -1)*(19+i*22),347,x+(1 if x<500 else -1)*(31+i*22),347],S)
 return b
def mosaic(b,w):
 return b.resize((1280//w,720//w),I.Resampling.BOX).resize(SIZE,I.Resampling.NEAREST)
@lru_cache(8)
def grid(w,warm):
 if warm:
  # No wood contour before 'you'. An oblique rack-focus print of the grain
  # suggests warmth only. The pin and its dark backing survive the dissolve.
  a=legstage(0).crop((401,138,736,400)).resize(SIZE,L).filter(ImageFilter.GaussianBlur(54))
  a=a.rotate(43,resample=I.Resampling.BICUBIC,fillcolor='#bc9183')
  dot(a,640,346,92,'#594675')
  a=a.filter(ImageFilter.GaussianBlur(42))
  return mosaic(a,w)
 return mosaic(archive(5470),w)
def match(f):
 d=round(3*prog(f,5509,5517))
 if f<5471:b=archive(f).copy()
 elif f<=5508:
  w=20 if f<5476 or f>=5496 else 40 if f<5480 or f>=5490 else 80
  b=I.blend(grid(w,False),grid(w,True),prog(f,5483,5508)*.96)
  relic(b,6,f)
  if f>=5484:words(b,f,615)
 elif f<=5534:
  b=legstage(d).copy();chrome(b,f,'REGISTER',True);words(b,f)
 else:
  b=board(True).copy();chrome(b,f,'REGISTER',True)
  corner(b,122,108,1036,446,36,U)
  if f<5559:
   oval(b,640,466,354,66,B,N,4);oval(b,640,456,352,58,W,N,3)
   for i in range(4):oval(b,640,456,337-5*i,49-3*i,None,F)
   spoon(b,881,436,1051,212,59,18)
   cap(b,640,331+round(7*prog(f,5535,5542)),102)
   for j in range(3):ln(b,[(585+j*49+sin(k*.1+j+f*.19)*4,261-k) for k in range(74)],T,2)
  else:
   rail(b,203,438,871,25)
   box(b,983,112,31,326,W,N,2);rail(b,973,232,54);fx.rivet(b,995,241)
   # Empty pane on the right of the moved pot.
   z=I.new('RGBA',SIZE);planter(z,-489)
   put(b,z,0,0)
   oval(b,633,429,87,9,None,T,3)
   stroke(b,[(537,435),(537,195),(742,195),(742,435)],F)
   for x in [532,742]:ln(b,[x,423,x,436],U,3)
   for j in range(8):ln(b,[684+j*14,145,553+j*14,296],T)
  words(b,f)
 if f<=5534:star(b,640,346+d)
 if f>=5480:arrow(b,640,380,-18,1.08)
 return b
@lru_cache(None)
def panels(j):
 b=old.crop((0,0,478,220));casing(b,0,0,478,220,['01 / BRACE','02 / CAP','03 / SILL','04 / PAW'][j],True)
 if j==0:
  brace(b,245,182,63,136);star(b,245,166,13)
  rail(b,145,44,182)
 elif j==1:
  oval(b,239,155,152,36,W,N,3);oval(b,239,155,139,30,None,F,2)
  spoon(b,239,152,385,78,63,17);cap(b,239,120,100)
 elif j==2:
  rail(b,76,189,321);z=I.new('RGBA',SIZE);planter(z,0)
  put(b,z.crop((796,208,1038,446)).resize((149,143),L),80,47)
  box(b,365,38,15,151,W,N);oval(b,284,181,51,6,None,T,2)
 else:
  put(b,pad.resize((118,148),L),205,46);cross(b,225,190)
 return b
def align(f):
 b=board(True).copy();chrome(b,f,'ALIGN',True)
 t=1-prog(f,5594,5623) if f<5682 else prog(f,5682,5699)
 if f<5700:
  for j in range(4):
   x=round(640+(1 if j%2 else -1)*(259+613*t));y=round(380+(1 if j>=2 else -1)*(127+227*t))
   box(b,x-234,y-105,478,220,S)
   put(b,panels(j),x-239,y-110)
 if f<=5681:
  cross(b,640,380)
  if f>=5623:
   pts=[(640,380),(621,417),(633,411),(633,435),(647,435),(647,411),(659,417),(640,380)]
   ln(b,pts,U,2)
  arrow(b,640-round(68*prog(f,5637,5657)),380)
  chrome(b,f,'ALIGN',True)
  words(b,f,93)
  return b
 if f<5777:
  y=seq(f,5682,307,5700,322,5721,333,5746,370,5753,380,5757,384,5761,380)
  t=prog(f,5681,5700)
  x=round((1-t)*1186)
  box(b,95+x,59,1090,511,PAPER,N,3)
  for j,l in enumerate('TRANSFORMING'):
   u=round(160+82*j+x)
   h=round(23*sin(j*1.65+(f-5741)*.16))
   poly(b,[(u,174+h),(u+82,174-h),(u+82,289-h),(u,289+h)],J if j%2 else U)
   stripes(b,u+5,262,70,H,8)
   if f>=5748:tx(b,u+41,220,l,86,W)
  a=I.new('RGBA',SIZE);k=1140/1774
  for part in ['cradle','finger','sleeper','paw','over']:printpart(a,part,640+x,y,k,14 if part=='finger' else 0)
  if 95+x<1280:put(b,a.crop((95+x,62,min(1280,1183+x),570)),95+x,62)
  rail(b,94+x,570,1092,13);dot(b,709+x,y+37,4,N);cross(b,640,380)
  chrome(b,f,'ALIGN',True)
  words(b,f,93 if f<=5683 else 626)
  arrow(b,572+(2 if 5756<=f<=5761 else 0),380)
  return b
 if f<=5798:
  b=approach(b,f);words(b,f,626);arrow(b,572,380)
  return b
 return pursuit(f)


# The third O is a fixed print on the fourth shot's moving plane.
def reversetype(b,x,y,t,n,c,edge):
 a=fx.stamp(t,n,c)[0]
 mask=a.getchannel('A').filter(ImageFilter.MaxFilter(5))
 x=round(x-a.width/2);y=round(y-a.height/2)
 b.paste(edge,(x,y,x+a.width,y+a.height),mask);put(b,a,x,y)
def verb(b,f,j):
 sec=[5824,5850,5876,5904,5930,5956][j]
 n=[110,132,84,70,65,53][j]
 x=[440,428,317,294,295,204][j];y=[115,570,117,85,626,85][j]
 reversetype(b,x,y,'SEARCHING',n,N if f>=sec else U,W)
 if f>=sec and j!=2:reversetype(b,x+round(4.2*n),y,'FOR',n,U,W)
 elif j==0:reversetype(b,95,114,"I'm",42,U,W)
def letter_o(b,x,y,n,dx=0,dy=0):
 # Make the counterform of the O a pupil. The ink has no animation in local
 # coordinates once the camera begins to pull back.
 reversetype(b,x,y,'FOR',n,U,W)
 dot(b,x+dx,y+dy,max(2,round(n*.094)),N)
 if n>111:dot(b,x+dx+n*.026,y+dy-n*.041,round(n*.019),W)
@lru_cache(1)
def pressmaster():
 return np.asarray(I.open(M97/'master4x.png').convert('RGB'))
def camera_plate(x,y,k):
 d=k/4
 m=np.array([[d,0,x-1840*d],[0,d,y-1120*d]],float)
 return I.fromarray(cv.warpAffine(pressmaster(),m,SIZE,flags=cv.INTER_CUBIC,borderValue=(239,236,230)))
def pursuit(f):
 if f>=5968:return pressdeck(f)
 b=old.copy()
 if f<5810:
  t=prog(f,5800,5809)
  a=I.new('RGBA',SIZE);imprint(a,640,380,1.48);put(b,a,0,0)
  dot(b,754,435,5,N);arrow(b,572+5*t,380,round(-10*t))
  if f>=5800:tx(b,190,113,"I'm",78,U)
  return b
 j=sum(f>=v for v in [5836,5862,5890,5916,5942])
 if j<=2:
  if j==0:
   ax=580-271*prog(f,5810,5824)
   x=696-271*prog(f,5813,5827)
   ay=y=400;k=1.77;ang=-18
  elif j==1:
   t=prog(f,5836,5850);u=prog(f,5838,5852)
   ax=350+320*t;x=499+232*u
   ay=251+173*t;y=237+128*u;k=2.6;ang=17
  else:
   t=prog(f,5862,5876);u=prog(f,5876,5889)
   ax=576+205*t+60*u;x=ax+58
   ay=409-135*t+19*u;y=ay-94
   k=3.38;ang=36
  a=I.new('RGBA',SIZE);imprint(a,round(x),round(y),k);put(b,a,0,0)
  verb(b,f,j)
  if j==2 and f>=5876:
   ox=round(965+55*u);oy=round(291-23*u)
   letter_o(b,ox,oy,204,round(29*(1-u)),round(20*(1-u)))
  else:
   p=prog(f,5862,5876)
   dx=round(x+77*k*(1-p)+155*p);dy=round(y+37*k*(1-p)+139*p)
   dot(b,dx,dy,round(5*k),N)
  arrow(b,ax,ay,ang,1.18)
  return b
 if j==3:
  t=prog(f,5890,5904);u=prog(f,5904,5915)
  z=6.6-2.8*t
  x=round(1020-1143*t-74*u-20.75*z);y=round(268+136*t-10*z)
  b=camera_plate(x,y,z)
  letter_o(b,round(x+20.75*z),round(y+10*z),round(204*z/6.6))
  ax=max(64,x-76);ay=y+51
 elif j==4:
  t=prog(f,5916,5930);u=prog(f,5930,5941)
  x=769-236*t-35*u;y=134;z=1.55
  b=camera_plate(x,y,z)
  ax=x-18;ay=y+33
  # The engraved feet slide as one exposure across the stationary ground ticks.
  ruler(b,104,539,1072,S)
  for i in range(7):
   plus(b,130+i*171,572,T)
 else:
  t=prog(f,5942,5956);u=prog(f,5956,5967)
  z=1.19
  x=795-171*t-17*u;y=380
  b=camera_plate(x,y,z)
  ax=x-13;ay=y+12
  if f>=5963:
   reach=round(prog(f,5962,5967)*165)
   for j0 in (-1,1):
    x0=0 if j0<0 else 1279
    for c,w in [(N,5),(BRASS,2)]:ln(b,[x0,354,x0-reach*j0,354+round(reach*.12)],c,w)
 verb(b,f,j);arrow(b,ax,ay,18 if j==3 else 0)
 return b

# The white tip meets the right edge of R precisely once.
AX,AY=901,496
def handle(b,f):
 # The on-screen locked line never moves; only its underside and pressure change.
 box(b,357,465,574,70,N);box(b,361,469,566,62,None,J)
 tx(b,640,495,'SEARCHING FOR',68,W)
 if 6018<=f<=6093:
  a=max(v for v in (6018,6044,6070) if v<=f)
  q=prog(f,a,a+13)
  ln(b,[380,526,380+round(367*q),526],G,4)
  if f>=a+14:ln(b,[783,526,897,526],BRASS,4)
 if f>=6009:arrow(b,AX,AY,-40+8*sin((f-6009)*.33),.81,2)
def pressdeck(f):
 t=prog(f,5968,5979);r=prog(f,5979,5986)
 x=round(618-94*t+116*r+33*sin(pi*r))
 ax=round(594-78*t+56*r)
 b=deck(min(14,f-5968)).copy()
 put(b,sheet(),x-460,100)
 for d in (-1,1):
  pivot=round(x+d*(460+30+102*r))
  px=pivot-(43 if d<0 else 108)
  for v in [231,446]:
   box(b,pivot-51,v,104,26,N,F,2);stripes(b,pivot-43,v+19,88,F)
  put(b,jaw(d>0),px,228)
  if r<1:cable(b,pivot,354,ax,434,r)
  riv(b,pivot,354,9)
 if f<=5986:tx(b,640,669,'A-Ah',44,H)
 else:
  for x in (515,765):
   box(b,x-6,43,5,15,G)
   box(b,x+4,43,5,15,G)
  tx(b,640,50,'SYS_HALT',27,H)
 if f>=5987:
  cross(b,640,380,S)
  handle(b,f)
  if f<6009:
   u=prog(f,6001,6008)
   arrow(b,572+(AX-572)*u,380+(AY-380)*u,-40*u)
  else:tx(b,640,669,"I'm",45,H)
 else:arrow(b,ax,380)
 return b


# A single eye point is shared by all three obstacles. Geometry advances,
# loads for eleven frames against the fixed body of type, then gives way.
X0,Y0=640,496
def rush(b,f,t,burst):
 if f==6094:return
 for i in range(79):
  a=(i*137.5+12)%360
  r=round(349+(i*89+15*f)%325)
  if 30<a<149 or 209<a<329:r-=174
  n=round((36+15*sin(i*.9))*(.3+t*.93+2.4*burst))
  ln(b,[polar(X0,Y0,r,a),polar(X0,Y0,r+n,a)],F if i%4 else H,2 if i%7==1 else 1)
def impact(f):
 i=0 if f<=6043 else 1 if f<=6069 else 2
 a,z=[(6018,6043),(6044,6069),(6070,6093)][i]
 rushin=prog(f,a,a+11);bind=prog(f,a+8,z-2)
 pop=prog(f,z-3,z)**2
 t=(f-a)/(z-a)
 b=board().copy()
 if i==0:
  # The narrow channel is formed by the same forty PRN/MOV/CHK/RET machines as IV-j.
  v=round(102+23*rushin+9*bind+29*pop)
  h=round(v*.78)
  gap=round(94-68*rushin+236*bind+302*pop)
  for r in range(5):
   y=round(392+(r-3)*(h+9)-46*(1-rushin)+bind*13)
   for c in range(8):
    sign=1 if c>3 else -1
    x=round(640+sign*(gap+abs(c-3.5)*(v+6)+r*3+sin(r*3.4)*24*bind)-v/2)
    if x+v<0 or x>1280:continue
    rgba=cabin((r+c)%4,(f//2+r*3+c)%4).resize((v,h),L)
    rail(b,x-9,y+h//2,v+17,14)
    box(b,x+4,y+4,v,h,K)
    put(b,rgba,x,y)
    if c in (3,4):
     xx=x+v+1 if c==3 else x-5
     box(b,xx,y-5,6,h+9,G)
  for s in [-1,1]:
   x=640+s*gap
   ln(b,[x,56,x,669],W,3)
   for j in range(4):
    y=101+j*157
    poly(b,[(x,y-22),(x-s*18,y),(x,y+22)],W,N)
  r=round(31+119*bind+111*pop)
  for dr,col in [(0,N),(6,G),(10,W)]:
   dot(b,X0,Y0,r-dr,None,col,5 if dr==0 else 2)
  if gap>110:
   tx(b,640,208,'IV  //  40',21,F)
   stripes(b,564,244,150,G)
 elif i==1:
  # Eighteen radial drawers: unfolding the vacant socket breaks the rim.
  r=round(232+92*rushin+29*bind+168*pop)
  for side in [-1,1]:
   x0=640+side*round(8+bind*14+pop*324)
   y0=Y0+side*round(pop*102)
   a0=90 if side<0 else -90
   for dr,col,width in [(67,F,1),(57,N,11),(51,W,1),(48,J,1),(10,F,3),(0,N,13),(-7,G,2),(-22,F,1),(-36,J,5),(-45,B,2),(-60,F,1),(-65,W,2),(-75,B,8)]:
    R=r+dr
    ID.Draw(b).arc((x0-R,y0-R,x0+R,y0+R),a0,a0+180,col,width)
   for j in range(90):
    a=a0+2*j
    ln(b,[polar(x0,y0,r+48,a),polar(x0,y0,r+(25 if j%10==0 else 39),a)],W if j%10==0 else F,2 if j%10==0 else 1)
   for j in range(9):
    a=a0+20*j+10
    k=(j+9*(side>0))
    p,q=polar(x0,y0,r+20,a)
    if q<-42 or q>760:continue
    dot(b,p,q,18,J,F,2);dot(b,p,q,15,N,W)
    tx(b,p,q,f'{k+1:02}',17,W)
    ln(b,[polar(x0,y0,r-69,a),polar(x0,y0,r-30,a)],F,2)
   # Each half unfolds like a fan, reaching a hard stop at the type.
   for row in range(4):
    for c in range(3):
     n=row*5+c+2*(side>0)
     if n>=18:continue
     q=round(y0-139+33*row+7*(1-bind)*sin(c*1.3))
     p=x0+side*round(94+c*(26+6*bind)+(side>0)*(-26))
     if side>0 and c==0:continue
     box(b,p-15,q-14,29,29,J if c%2 else B,F)
     tx(b,p,q,['H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','--'][n],14,W)
   v=round((r-66)*(1-.39*bind))
   for dy in [-1,1]:
    p=x0+side*v;q=y0+dy*round(19+30*bind)
    ln(b,[x0+side*(r+7),y0,p,q],W,9)
    box(b,p-12,q-9,25,19,BRASS,N,2);fx.rivet(b,p,q)
  if f<6069:
   box(b,568,276,144,146,N);tx(b,640,327,'18',65,W)
   tx(b,640,386,'[ VACANT ]',23,H)
   box(b,572,280,136,136,None,F,2)
 else:
  # Optical cell. Text visible inside the glass is a refracted copy of the title,
  # never a second copy of the locked words on the outside.
  r=round(303+61*rushin+39*bind)
  if f<6094:
   y0=426
   for sg in (-1,1):
    x0=640+sg*round(pop*653)
    lo=90 if sg<0 else -90
    ID.Draw(b).pieslice((x0-r,y0-r,x0+r,y0+r),lo,lo+180,'#2f3a56')
    for dr,col,width in [(15,F,4),(7,N,12),(1,W,5),(-5,F,4),(-11,J,1),(-21,W,1),(-44,J,2)]:
     R=r+dr
     ID.Draw(b).arc((x0-R,y0-R,x0+R,y0+R),lo,lo+180,col,width)
    for j in range(90):
     a=lo+2*j
     ln(b,[polar(x0,y0,r-11,a),polar(x0,y0,r-(41 if j%10==0 else 27),a)],F)
    # Slipping caustic on the inside of the cell.
    for j in range(24):
     R=r-53-j*2
     ID.Draw(b).arc((x0-R,y0-R,x0+R,y0+R),lo+6+round(19*bind),lo+41+round(19*bind),F if j<6 else J,2)
    p=x0+sg*round(r*.56-58*bind)
    for y,dy in [(274,-1),(419,1)]:
     for w,c in [(13,N),(9,F),(3,W)]:
      ln(b,[x0+sg*(r-7),y+dy*65,p,y],c,w)
     rail(b,p-51,y-11,102,22)
     fx.rivet(b,p,y)
   if f<6093:
    n=round(68+43*rushin+20*bind)
    tx(b,640,207,'world. search',31,H)
    tx(b,640,346,'(you)',n,W)
    for offset in [-1,1]:
     u=640+offset*round(n*.99)
     box(b,u-4,292,9,110,BRASS,N,2)
     box(b,u-(51 if offset>0 else 4),288 if offset<0 else 386,56,20,BRASS,N,2)
   if f>=6088:
    for k in range(8):
     a=k*45+11
     pts=[polar(640,423,round(j*67*prog(f,6087,6093))+32,a+8*sin(k+j*2)) for j in range(7)]
     ln(b,pts,W,2)
  else:b=board(True).copy();chrome(b,f,'TWINS',True)
 rush(b,f,t,pop)
 handle(b,f)
 return b

def memories(f):
 b=board(True).copy();chrome(b,f,'TWINS',True)
 if f<=6136:
  cross(b,640,380,U)
  # Both the old startle and the present short return start at the same ink point.
  for j,pts in enumerate([[(640,380),(653,405),(685,351),(753,297),(859,224),(983,179),(1023,131)],[(640,380),(595,344),(559,353),(548,382),(574,410),(609,403),(638,383)]]):
   n=prog(f,6094,6102+j*2)*(len(pts)-1);i=int(n)
   p=pts[:i+1]
   if i<len(pts)-1:p.append(tuple(round(a+(c-a)*(n-i)) for a,c in zip(pts[i],pts[i+1])))
   col=['#b66e27','#745182'][j]
   ln(b,p,col,8);dot(b,*p[-1],7,col)
   for xy in p[1:-1]:dot(b,*xy,3,W)
  if f<6111:
   handle(b,f)
  else:
   box(b,259,530,762,68,N);tx(b,640,564,'return world.search(old_self);',38,W)
 oldspring(b,f)
 if 6111<=f<=6136:
  v=prog(f,6110,6116)
  arrow(b,AX+70*v,AY-108*v,-40+39*v,1+.17*sin(v*pi))
 elif f>=6137:
  u=prog(f,6136,6141);v=prog(f,6156,6177)
  x=971-730*u+399*v;y=388+105*u-113*v
  arrow(b,x,y,-62*(u-v),1+.08*(u-v))
 if f<=6205:words(b,f,630,640,27)
 if f>=6214:
  box(b,591,614,105,41,J);box(b,588,610,105,41,N,G,1)
 return b

def render(f,base):
 if not 5321<=f<=6220:raise ValueError(f)
 if f<5382:b=love(f)
 elif f<=5593:b=match(f)
 elif f<5810:b=align(f)
 elif f<6018:b=pursuit(f)
 elif f<6095:b=impact(f)
 else:b=memories(f)
 return fx.clean(b)

