"""Bound archive. Orthographic cylinder/plane intersection for the leaf; no opacity dissolve of the drawing."""
from pen import *
RANGES=[(8712,8765)]
front=src(8711);blank=src(8780)
H=720;W=1280
paper=blank.copy()
hair=np.s_[288:396,981:1011]
# There is exactly one stationary lock in the projector, not a mark on either side of the paper.
front[hair]=front[288:396,950:980]
paper[hair]=paper[288:396,950:980]
front[:132]=paper[:132]
U='#75488d';B='#865237';cream='#fff6dd';foil='#b4874c';wine='#563564'
def ring(p,r,c,w):p.d(0,0,r,None,c,w)
@cache(1)
def reverse():
 p=Page(1280,596,2,0,-132)
 p.r(0,132,1280,600,grad(0,180,0,720,'#fff6e4','#f8ead1','#f7e8cf','#e6d4ba'))
 # Printed substrate, fine twin foil wraps. A reverse-impressed seal bears the ninth notch.
 for x in range(0,1300,7):p.l([(x,135),(x,737)],('#965f48',.13),.68)
 for y in range(143,734,8):p.l([(0,y),(1280,y)],('#fffaf1',.45),.7)
 for k,c in [(7,wine),(13,foil),(17,B),(22,cream),(32,foil),(37,B)]:
  p.r(k,132+k,1280-2*k,594-2*k,None,c,1.1 if k!=7 else 5)
 for s in [-1,1]:
  for j in range(5):
   p.l([(i,429+s*(271+4*sin(.06*i)+3*cos(.135*i+j*.87))) for i in range(18,1263,2)],(B,.72),.83)
  with p.tr(640,429,0,s,1):
   for j in range(5):
    p.l([(613+5*sin(i*.073+j*.71),i) for i in range(-275,275)],(B,.7),.82)
   for k in [-1,1]:
    with p.tr(568,223*k,0,1,k):
     for r in [11,13,20,39,42,48,52]:
      p.d(0,0,r,None,(foil,.78),1)
     for t in range(8):
      with p.tr(0,0,t*22.5):p.e(0,0,34,11,None,(B,.74),.74)
     p.d(0,0,6,foil,wine,1.4)
     p.l([(-44,42),(-44,-27),(-31,-41),(38,-41)],B,1.4)
     p.l([(-31,42),(-31,-21),(-20,-29),(39,-29)],foil,1)
 for xx,yy,r,m in [(373,422,1,1),(1021,427,.93,-1)]:
  with p.tr(xx,yy,0,r*m,r):
   for j in range(45):
    with p.tr(0,0,j*4):p.e(0,0,212,68,None,(foil,.24),.78)
   for rr in [78,84,148,174,208,213,218]:
    ring(p,rr,(B,.46),1)
   for j in range(144):
    p.l([pol(0,0,206,j*pi/72),pol(0,0,192 if j%6==0 else 201,j*pi/72)],(B,.75),.85)
   for j in range(9):
    with p.tr(0,0,j*40):
     p.d(0,-174,7,cream,foil,1);p.d(0,-174,2,wine)
     p.l([(0,-167),(0,-132)],(B,.7),.82)
   for j in range(9):
    with p.tr(0,0,j*40):p.e(0,-61,34,72,None,(B,.56),1)
   ring(p,53,B,1.5)
   ring(p,49,foil,1.3)
   p.d(0,0,45,'#ebd4ae',cream,2)
   # Blind stamp of the registration number, printed on the reverse face.
   with p.tr(0,0,0,-m,1):
    p.print(1.5,1.7,'09',cream,40);p.print(0,0,'09',B,40)
 for x in (54,1226):
  for j in range(16):p.d(x,211+j*29,2.8,cream,foil,1)
 p.r(0,133,7,594,wine);p.r(7,133,2,594,foil)
 return np.ascontiguousarray(np.asarray(texture(p.done(),2.65))[:,:,:3])
@cache(1)
def mesh():
 yy,xx=np.indices((720,1280),dtype='float32')
 return xx,yy
def remap(a,u,v):
 return cv.remap(a,u.astype('float32'),v.astype('float32'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def sheetmask(x,y):
 return np.clip(np.minimum(np.minimum(x+1,1280-x),np.minimum(y-131,726-y)),0,1)
def lift(rgb,f):
 # A shallow conical lead from the lower-left handle. Arc length, not screen x, determines material coordinates.
 x,y=mesh()
 time=cl((f-8711)/36)
 d=seq(f,8711,0,8717,85,8723,237)
 if f>=8717:
  t=cl((f-8717)/30)
  d=85+1410*(t*t*(3-2*t)*.76+t*.24)
 r=30+63*sin(pi*time)**1.25
 phi=-.40*(1-q(f,8714,8728))-.0065
 nx,ny=cos(phi),sin(phi)
 u=x*nx+(y-712)*ny
 mid=d-r
 # The leading tangent of the curl, a quarter turn from the flat paper.
 a=np.clip((u-mid)/r,-1,1)
 curled=(u<=mid)&(u>mid-r)
 s0=np.where(curled,mid+r*np.arcsin(a),u)
 x0=x+(s0-u)*nx;y0=y+(s0-u)*ny
 z0=np.where(curled,np.sqrt(np.maximum(0,1-a*a)),1.)
 valid0=sheetmask(x0,y0)*np.clip((u-mid+r+1)*1.5,0,1)*np.clip(s0+1,0,1)
 b=np.array(paper)
 if f>=8747:return b
 # Natural cast shadow on the endpaper and a dark contact core.
 under=np.clip(np.exp(-np.abs(u-(mid-r))/32),0,1)
 lift_amount=q(f,8711,8716)*(1-q(f,8740,8747))
 cast=(under*.23+np.exp(-np.abs(u-(mid-r))/5)*.19)*np.clip((y-125)/17,0,1)*lift_amount
 b[:]=b*(1-cast[:,:,None]*np.array([.71,.91,.84],np.float32))
 material=remap(front,x0,y0)
 # The face of the sheet is stationary until the physical bend reaches it.
 lumin=np.where(curled,.75+.25*z0+.11*np.sqrt(np.maximum(0,1-z0*z0)),1)
 b[:]=np.clip(b+(material*lumin[:,:,None]-b)*valid0[:,:,None],0,255)
 # Return bend and flat back. The convex side masks the paper beneath it.
 s1=np.where(u<mid,mid-r*(pi+np.arcsin(a)),2*mid-u-r*pi)
 x1=x+(s1-u)*nx;y1=y+(s1-u)*ny
 alpha=sheetmask(x1,y1)*np.clip((u-mid+r+.45),0,1)*np.clip(s1+1,0,1)
 # Soft contact shadow from the upper lip, falling to the right of the turning leaf.
 if alpha.max()>.001:
  shadow=cv.resize(cv.GaussianBlur(cv.resize(cv.warpAffine(alpha,np.float32([[1,0,14],[0,1,12]]),(1280,720)),(320,180)),(0,0),2.1),(1280,720))
  b[:]=np.clip(b*(1-.235*shadow[:,:,None]),0,255)
  z=remap(reverse(),x1,y1-132)
  phase=np.clip((u-mid+r)/r,0,1)
  shade=.70+.245*np.sqrt(phase)+.17*np.exp(-((phase-.27)/.19)**2)+.038*np.cos(.006*x+.003*y)
  shade-=.16*np.exp(-(u-mid+r)**2/5)
  edge=np.minimum(np.minimum(x1,1280-x1),np.minimum(y1-132,726-y1))
  shade-=.22*np.clip(2.3-edge,0,1)
  b[:]=np.clip(b+(z*shade[:,:,None]-b)*alpha[:,:,None],0,255)
 return b
def readout(b,f):
 # Two clamps. Left playback counter feeds into the fixed last-seen stop; the second stops late.
 left=q(f,8735,8749);right=q(f,8751,8761)
 lock=np.array(HEADER)
 # independent digits fall edge-on in sequence
 for i in range(8):
  for x0,t in [(517,8734),(906,8750)]:
   x=x0+22*i;u=x+22+(4 if i==7 else 0)
   c=q(f,t+i*.64,t+6+i*.64)
   if c==0:continue
   j=lock[77:113,x:u].copy();dst=lock[77:113,x:u];dst[:]=paper[77:113,x:u]
   rh=round(36*(1-c))
   if rh>0:dst[-rh:]=cv.resize(j,(u-x,rh),interpolation=cv.INTER_AREA)
 for x,w,t in [(514,191,8736),(730,152,8739),(939,125,8749)]:
  u=q(f,t,t+7);a=round(x+w*u)
  lock[29:76,x:a]=paper[29:76,x:a]
  if x==730:lock[76:118,x:a]=paper[76:118,x:a]
 for x,sg,k in [(472,1,left),(1132,-1,right)]:
  col=slice(x-3,x+15) if sg>0 else slice(x-16,x+3)
  span=round(84*(1-k))
  lock[34:124,col]=paper[34:124,col]
  if span>1:
   top=119-span
   lock[top:119,col]=cv.resize(HEADER[35:119,col],(18 if sg>0 else 19,span),interpolation=cv.INTER_AREA)
 lock[114:124,902:1090]=paper[114:124,902:1090]
 # Keep the type on the platen rather than on the turning stock.
 m=np.clip((paper[:132,:,0].astype('float32')-lock[:132,:,0].astype('float32')-9)/43,0,1)
 b[:132]=b[:132]*(1-m[:,:,None])+lock[:132]*m[:,:,None]
 p=Page(750,384,3,-421,0)
 if f>=8735 and f<8751:
  x=seq(f,8735,474,8748,893,8751,905)
  h=1-q(f,8744,8751)
  p.l([(x,118),(x+8+13*h,118)],(wine,h),1.6)
 # The last underline folds to a vertical nail that withdraws along the existing lock.
 t=q(f,8752,8761);k=q(f,8757,8765)
 xx=995.5;yy=118+183*k
 w=89*(1-t)
 if w>.2:p.l([(xx-w,118),(xx+w,118)],'#714084',3)
 if t>.005 and f<8765:
  end=118+189*q(f,8754,8762)
  if end>yy:p.l([(xx,yy),(xx,end)],'#8f57ba',2.35)
  radius=4.3*(1-q(f,8761,8765))*q(f,8752,8758)
  if radius>.02:p.p([(xx-radius,end),(xx,end-radius*1.34),(xx+radius,end),(xx,end+radius*1.34)],G,wine,.8)
 composite(b,p.done(),421,0)
HEADER=src(8711)
def apply(f,rgb):
 b=lift(rgb,f) if f<=8747 else paper.copy()
 readout(b,f)
 # Only the single real strand bridges back to frame zero. It is never flattened into the turning leaf.
 h=blank[hair];sl=b[hair];m=(((h[:,:,2].astype('float32')-h[:,:,0])+6)/19).clip(0,1)
 sl[:]=sl*(1-m[:,:,None])+h*m[:,:,None]
 if f>=8747:b[hair]=blank[hair]
 return b


