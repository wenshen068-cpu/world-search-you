from wbase import *
RANGES=[(1432,1528),(1560,1584),(1609,1632),(1971,1991),(2015,2033),(3631,3676),(4043,4097),(7350,7393),(7759,7829)]
K='#171932';Y='#ffc354';C='#ffecbc';B='#91612d';V='#b983ed';P='#58367e';Iv='#fff1d8';A='#71cdbb'
def table(f,rgb):
 t=1431+((f-1431)*2//5)*2.5
 a=2.25*(1+cos((t-1431)*pi*6/44)) if f<1475 else 4.5-3.95*q(t,1475,1494) if f<1495 else 0
 ca=cos(a*pi/180);sa=sin(a*pi/180)
 sub=rgb[250:390,186:1140]
 yy,xx=np.indices(sub.shape[:2],dtype=np.float32)
 x=(xx-74)*ca+(yy-68)*sa;v=-(yy-68)*ca+(xx-74)*sa
 # Two regular line screens on the plane, registered only when level.
 u=x-78*v/53+57
 m=(u>3)&(u<834)&(v>3)&(v<50)
 k=q(f,1431,1439)*(1-q(f,1514,1529))
 d=(u[m]+v[m]*.61)
 h=1-q(f,1475,1496)
 phase=a*6*(.7+u[m]/1300)+h*v[m]*.21
 c1=np.clip(.5+.7*np.cos(d*2*pi/6.5),0,1)
 c2=np.clip(.5+.7*np.cos((d+phase)*2*pi/(6.5+.36*h)),0,1)
 dot=(c1*c2).reshape(-1,1)
 sub[m]=np.minimum(255,sub[m]*(1-.29*k*np.abs(c1-c2).reshape(-1,1))+np.array([97,78,119])*k*dot)
 # The six placeholders on the caption rail double as contacts to the top plate.
 p=Pen(242,82,3,27,2)
 for j in range(6):
  x=j*23+8;y=60+(7*sin(t*.62+j*1.35) if f<1495 else 0)
  p.l([(x,1),(x,14),(x+2,18),(x+2,27)],K,3)
  p.l([(x,1),(x,14),(x+2,18),(x+2,27)],Y,1.2)
  p.dot(x,1,3,Y if f>=1495 else V,K,1)
  p.l([(x+2,27),(x+2,36)],C,1)
  if f<1508:
   p.l([(x+2,36),(x,y+2)],Y,1.3);p.r(x-7,y+1,14,3,Y)
  else:
   p.r(x-8,61,16,2,Y if j<=(f-1508)//2 else V)
 im=p.done().rotate(-a,I.Resampling.BICUBIC,center=(27,2))
 composite(rgb,im,260+517*ca-39*sa-27,318+517*sa+39*ca-2,q(f,1440,1449)*(1-q(f,1521,1527)))
def ink(rgb,l,t,r,b,u,k,kind):
 l,t,r,b=map(round,(l,t,r,b))
 roi=rgb[t:b,l:r]
 if not roi.size or k<=0:return
 y,x=np.indices(roi.shape[:2],dtype=np.float32)
 m=np.clip((np.min(roi,axis=2).astype('float32')-103)/83,0,1)*k
 x0=(r-l)*u
 band=np.clip(1-np.abs(x-x0)/75,0,1)
 if kind==1:band=np.clip(1-np.abs(x-x0)/46,0,1)
 shift=(1-u)*.085
 first=.5+.5*np.cos((x-.24*y)*2*pi/5.7)
 second=.5+.5*np.cos((x+(-.24+shift)*y)*2*pi/(5.7+.4*(1-u))+u*12.566)
 film=(first*second)**.6
 metal=np.array([255.,190.,70.]) if kind!=1 else np.array([194.,135.,245.])
 tilt=(.16+.38*film+.56*band).clip(0,1)
 if kind==2:tilt=.18+.22*film+.51*band
 a=(m*tilt)[:,:,None];roi[:]=np.clip(roi*(1-a)+metal*a,0,255)
def jaw(p,x,h,s,shade,k):
 # x is the inner edge; the rail grows out from the registration surface.
 col=Y if shade==0 else V
 p.l([(x+s*7,0),(x+s*(17+16*k),0)],K,10)
 p.l([(x+s*7,0),(x+s*(17+16*k),0)],col,6)
 for j in range(round(2+4*k)):
  u=x+s*(12+3.7*j);p.l([(u,-3),(u,2)],B,1.2)
 pts=[(x-s*11,-h),(x+4*s,-h),(x+9*s,4-h),(x+9*s,h-4),(x+4*s,h),(x-s*11,h),(x-s*11,h-5),(x,h-5),(x,5-h),(x-s*11,5-h)]
 p.poly(pts,col,K,1.1)
 p.l([(x+3*s,-h+6),(x+3*s,h-6)],C,1.3)
 p.dot(x+7*s,0,6.2,K,C,1);p.dot(x+7*s,0,3,col);p.l([(x+s*5,-2),(x+s*9,2)],K,1)
 for i in [-1,1]:p.l([(x,i*(h-1.5)),(x-s*9,i*(h-1.5))],Iv,1.4)
def heavy(f,rgb,idx):
 if idx==0:
  d=q(f,1560,1564);x=607;y=131+8*d;h=63+14*d;half=884*h/360
  k=q(f,1559,1564)*(1-q(f,1579,1585));u=q(f,1563,1578)
 else:
  x=297;y=149;h=76+6*q(f,1967,1974);half=884*h/360
  k=q(f,1970,1974)*(1-q(f,1985,1992));u=1-q(f,1973,1985)
  if f>1981:half*=1-q(f,1981,2000)
 left=x-884*h/360
 ink(rgb,left-2,y-h/2-1,left+half*2+5,y+h/2+3,u,k,idx)
 p=Pen(584,140,3,292,70)
 pull=(1-k)*22
 for s in (-1,1):
  a=left-x-6-pull if s<0 else left-x+2*half+6+pull
  jaw(p,a,h/2+5,s,idx,k)
  if idx==1 and f>1981 and s>0:continue
  p.l([(a-6*s,h/2+4),(a-26*s,h/2+4)],Y,1)
 v=left-x+2*half*u
 for s in [1,-1]:
  y1=(h*.5+3)*s
  p.poly([(v-6,y1+s*5),(v,y1-s*2),(v+6,y1+s*5)],Y,K)
 composite(rgb,p.done(),x-292,y-70,k)
def release(f,rgb,idx):
 if idx==0:
  k=q(f,1608,1614)*(1-q(f,1628,1633));u=q(f,1611,1624);x=602;y=159+7*q(f,1609,1614)
  ink(rgb,405,99,800,224,.35+.65*u,k*.86,0)
  p=Pen(554,180,3,277,90)
  for s in (-1,1):
   jaw(p,(202+27*u)*s,47,s,0,1-u)
  im=p.done().rotate(-4.5,I.Resampling.BICUBIC)
  composite(rgb,im,x-277,y-90,k)
 else:
  k=q(f,2015,2018)*(1-q(f,2028,2034));u=q(f,2018,2026)
  ink(rgb,92,100,570,193,u,k*.88,1)
  p=Pen(618,144,3,287,70)
  jaw(p,-194-19*u,49,-1,1,1-u)
  # Hook pushes the right clamp out of true.
  jaw(p,199+83*u,49,1,1,1-u)
  composite(rgb,p.done(),290-287,77,k)
def flower(p,x,y,size,k):
 for j in range(6):
  t=j*pi/3+.6*k
  def at(a,b):return x+size*(cos(t)*a+sin(t)*b),y+size*(sin(t)*a-cos(t)*b)
  p.poly([at(.16,0),at(.62,.37),at(1,.21),at(1.07,0),at(1,-.21),at(.62,-.37)],V if j%2 else '#d9b8f0',P,.82)
  p.l([at(.08,0),at(.74,0)],P,.65)
 p.dot(x,y,size*.31,Y,B,.9)
def small(f,rgb,idx):
 x,y,wd,h=[(424,653,130,42),(947,107,112,44),(0,0,0,0),(407,59,144,40)][idx]
 k=1;u=0;p=Pen(500,130,3,100,52)
 if idx==0:
  k=q(f,3630,3635)*(1-q(f,3668,3677));u=q(f,3646,3658)
  w=wd*.5+10*(1-k)
 elif idx==1:
  k=q(f,4042,4049)*(1-q(f,4092,4098));u=q(f,4063,4075)
  w=wd*.5+11*(1-k)
 elif idx==2:
  k=q(f,7349,7354)*(1-q(f,7384,7394));u=q(f,7366,7379)
  x,y=(748,89) if f<7376 else (608,89)
  wd=259+19*q(f,7350,7374);h=44
  w=wd*.5+5+9*(1-k)
  ink(rgb,x-wd/2-4,y-21,x+wd/2+4,y+21,q(f,7353,7373),k,2)
  p=Pen(630,130,3,182,52)
 else:
  k=q(f,7758,7764)*(1-q(f,7822,7830));u=q(f,7782,7796)
  w=wd*.5+9*(1-k)
 # The existing lyric tile is the bed of the press. The next word releases it.
 a=h*.5-1.5;fade=1-q(u,.05,.85)
 if fade>0:
  for s in [-1,1]:
   v=s*(w+6*u)
   for z in [-1,1]:
    pts=[(v-13*s*fade,z*a),(v,z*a),(v,z*(a-10*fade))]
    p.l(pts,K,4*fade+.6);p.l(pts,Y,2.6*fade)
   if fade>.36:
    p.dot(v,0,3.2*fade,Y,B,1)
  if idx in (0,1,3):
   p.l([(-w+6,a-1),(-w+6+(2*w-12)*q(k,0,1),a-1)],Y,1.6*fade)
 if idx==0:
  if u>0:flower(p,w+u*54,23+5*u,1+10*u,u)
 if idx==1:
  if u>0:
   # The hair gauge repeats in the bezel below the next tile.
   r=12
   X=w+u*44;Y0=31
   p.arc(X,Y0,r,187,353,K,4);p.arc(X,Y0,r,187,353,Y,2.2)
   t=pi*(1.14+.51*q(f,4075,4094));p.l([(X,Y0),(X+15*cos(t),Y0+15*sin(t))],P,2.2);p.dot(X,Y0,2,Y,K,.8)
 if idx==2 and u>.03:
  for s in [-1,1]:
   v=s*(w+8*u)
   flower(p,v,-2+27*u,1+10*u,u)
 if idx==3:
  if u>.04:
   rise=q(f,7807,7821)
   x1=wd*.5+60*u+157*rise
   for s in [-1,1]:
    xx=x1+s*(31-17*u);yy=27
    p.l([(xx-7,yy+2),(xx,yy-4*u),(xx+7,yy+2)],P,3)
   p.poly([(x1-4,26),(x1,22),(x1+4,26),(x1,30)],Y,B,.9)
 composite(rgb,p.done(),x-p.o[0],y-p.o[1],k)
def apply(f,rgb):
 if f<1530:table(f,rgb)
 elif f<=1584:heavy(f,rgb,0)
 elif f<=1632:release(f,rgb,0)
 elif f<=1991:heavy(f,rgb,1)
 elif f<=2033:release(f,rgb,1)
 elif f<=3676:small(f,rgb,0)
 elif f<=4097:small(f,rgb,1)
 elif f<=7393:small(f,rgb,2)
 else:small(f,rgb,3)
 return rgb


