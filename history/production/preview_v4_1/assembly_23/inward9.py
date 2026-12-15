"""Re-aim physical R5 cel fragments, then carry individual enamel islands into the final lock."""
from core23 import *
from math import pi,cos,sin
sys.path.insert(0,str(show/'Revision_R4'))
import etch
os.environ['NUMBA_CACHE_DIR']=str(d/'cache')
pf=etch.ix_install()
import star_signal as sig
oldfly=pf.fly
s=pf.D
def clip(a):return np.clip(a,0.,1.)
def ease(a):
 a=clip(a);return a*a*(3.-2.*a)
def toward(t):
 p=oldfly(t)
 if not len(p):return p
 ids=np.flatnonzero((s['launch']<=t)&(s['launch']+s['span']>t))
 u=(t-s['launch'][ids])/s['span'][ids]
 r=s['r'][:,ids];x=s['x'][ids];y=s['y'][ids]
 assert np.all(p[:,6]==pf.grid[ids,0])
 # Keep some of the initial peel, but bend even the short-lived particles inward.
 # Stagger the two streams around her face and keep them behind her until it clears.
 k=ease((t-7.)/9.)*ease((u-.09)/.75)
 dest=342+np.tanh((y-365)/85)*32+4.1*(r[4]-.5)
 side=np.where(y<353,-1.,1.)
 px=995.4+1.6*r[1];py=dest
 a=ease((u-.07)/.93)
 select=(r[19]<.30)&(s['eye'][ids]>1.20)&(s['launch'][ids]>7.)&(s['span'][ids]>5.1)
 opt=np.where(select,.94,.34)
 z=p[:,2]*(1-k*opt)
 back=1.-z/860
 xx=865+p[:,0]/(1-p[:,2]/860);yy=426+p[:,1]/(1-p[:,2]/860)
 # The remaining front moves on a shallow spiral in screen space, then returns to the focal plane.
 kk=k*opt
 arc=4*a*(1-a)
 tx=(1-a)*x+a*px+arc*((y-342)*.16+(r[1]-.5)*38)
 ty=(1-a)*y+a*py+arc*(side*(18+31*r[0])+np.clip((x-995)*.26,-39,39))
 tx=np.where(select,tx,xx+(px-xx)*a);ty=np.where(select,ty,yy+(py-yy)*a)
 xx+=kk*(tx-xx);yy+=kk*(ty-yy)
 p[:,0]=(xx-865)*back;p[:,1]=(yy-426)*back;p[:,2]=z
 active=select*ease((t-12)/5.)*ease((u-.25)/.5)
 # Suppress recognisable face fragments, keep just a few saturated edges to trace the paths.
 p[:,10]+=active*(np.minimum(.74,(3.6+3.6*r[1])/p[:,8])*(1-.58*a)-p[:,10])*.83
 p[:,11]=np.maximum(p[:,11],active*(.4+.37*r[21])*(1.-ease((u-.86)/.14))*(1.-ease((t-27.2)/2.6)))
 p[:,12:15]=(p[:,12:15]*(1-active[:,None])+active[:,None]*np.array([.56,.25,.82]))
 p[:,15]=np.maximum(p[:,15],active)
 p[:,16]*=1.-.55*active
 return p
pf.fly=toward
origHair=pf.hair
def coat(f):
 z=origHair(f)
 if z is None and 8368<=f<8379:z=pf.hairbase
 if z is None:return None
 if f<=8378:
  # Grow from the middle of the lock as the two currents reach it.
  z=z.copy();k=ease((f-8367.5)/8.6)
  h=np.abs(np.arange(z.shape[0])-47)/48
  z[:,:,3]=np.rint(z[:,:,3]*ease((k+.10-h[:,None])/.25))
 return z
pf.hair=coat
def lift(z):
 return np.uint8(np.clip(z+.5,0,255))
# Shards are sampled from the keyed star plate, with launch times taken from its original 5px loss map.
def islands():
 r=np.random.default_rng(223041)
 for (ix,iy),val in sig.cells.items():
  if not(ix or iy):continue
  sl=np.s_[94+iy*5:99+iy*5,94+ix*5:99+ix*5]
  alpha=sig.full[sl];area=alpha.sum()
  if area<6:continue
  metal=sig.metal[sl].mean()
  birth=float(sig.finish_time(val))-.65
  dur=min(8412.04-birth,8.1+r.uniform(0,4))
  if dur<2.:continue
  sign=1. if iy>0 else -1. if iy<0 else (1 if ix<0 else -1)
  yield ix,iy,sign,birth,dur,r.random(),r.random(),metal,area
chips=list(islands())
X=996.05
def base_x(f):return 958.+7.*ease((f-8394)/10.)+30.4*ease((f-8404.5)/7.6)
def pin(f):
 # The original pulse and intact enamel stay registered. Only the surviving little core travels.
 b=sig.read(f);sig.residue(f,0,b)
 x0,y0=958,337
 old=b.copy()
 sig.alpha(b,sig.surface(f),x0-96,y0-96)
 sig.light(f,b,x0,y0)
 if f>8394:
  sl=np.s_[254:420,870:1050];diff=b[sl].astype('f')-old[sl]
  dx=base_x(f)-958;dy=4.*ease((f-8405)/7.)-2.8*sin(pi*ease((f-8405)/7.))
  b[sl]=lift(old[sl].astype('f')+cv.warpAffine(diff,np.float32([[1,0,dx],[0,1,dy]]),(180,166),flags=cv.INTER_CUBIC))
 sig.alpha(b,origHair(f),985,294)
 return b
def bez(a,b,c,d,t):return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def convergence(f,b):
 # Small, short prismatic curls, never a second scene light. Converge on different parts of the same lock.
 ix0,iy0=613,175;w,h=562,431;mag=3
 plate=np.zeros((h*mag,w*mag,4),np.uint8)
 gl=np.zeros((h,w),np.float32)
 def xy(x,y):return (round((x-ix0)*mag),round((y-iy0)*mag))
 def nib(x,y,width,length,angle,color,opacity):
  if width<.08 or opacity<.015:return
  pts=cv.boxPoints(((float((x-ix0)*mag),float((y-iy0)*mag)),(float(length*mag),float(width*mag)),float(angle)))
  cv.fillConvexPoly(plate,np.rint(pts).astype('i'),tuple([int(i*opacity) for i in color]+[int(255*opacity)]),cv.LINE_AA)
 def tiny(path,t,dt,width,opacity,tint,k):
  x,y=path(t);ox,oy=path(max(0,t-dt))
  angle=np.degrees(np.arctan2(y-oy,x-ox))
  size=width*(1-.44*t)
  if t>.14:
   for j in range(4,0,-1):
    a=t-dt*.29*j
    if a<=0:continue
    u,v=path(a)
    nib(u,v,.54*size,1.37*size,angle,tint,opacity*(.29-.05*j))
  nib(x,y,size,1.27*size,angle,tint,opacity)
  nib(x+.42*size*cos(angle*pi/180),y+.42*size*sin(angle*pi/180),size*.81,size*.31,angle,(252,223,255),opacity*.88)
  cv.circle(gl,(round(x-ix0),round(y-iy0)),max(1,round(size*.55)),float(k*opacity),-1)
 if f<8386:
  # Choose a handful of physical cells from the two sides of the silhouette. The later ones
  # live long enough to bridge the interval between the face disappearing and the star's dip.
  r=s['r']
  ids=np.flatnonzero((s['launch']>6)&(s['launch']<18.4)&(s['eye']>1.4)&(s['y']<590)&(s['x']>652)&(r[20]<.046))
  for i in ids:
   t0=8349+s['launch'][i]+2.8
   stop=8372+10*r[4,i]
   if not t0<f<stop:continue
   x,y=s['x'][i],s['y'][i]
   a=(f-t0)/(stop-t0)
   sign=-1 if y<360 else 1
   end=341+sign*(7+28*r[9,i])
   arm=44+59*r[6,i]
   def trace(u):
    t=ease(u)*.72+.28*u
    return (bez(x,x+(.7-r[3,i])*82,X-29 if x<X else X+31,X,t),bez(y,y+sign*25,end+sign*arm,end,t))
   x1,y1=trace(a)
   if f<8369 and np.hypot((x1-871)/133,(y1-366)/100)<1:continue
   opacity=(.53+.41*r[13,i])*ease((a-.12)/.25)*(1-ease((a-.86)/.14))*ease((f-8363)/6)
   tiny(trace,a,1/(stop-t0),2.2+4.8*r[15,i],opacity,(117,52,172) if r[18,i]<.87 else (187,108,56),.52)
 if f>=8391:
  for ix,iy,sign,birth,dur,r0,r1,metal,area in chips:
   t=(f-birth)/dur
   if not 0<t<1:continue
   x=base_x(birth)+ix*5;y=337+iy*5
   dest=341+sign*(4+min(34,abs(iy)*4+13*r1))
   def trace(u):
    a=.31*u+.69*ease(u)
    return (bez(x,x+ix*1.68+4,X-6-6*r1,X,a),bez(y,y+sign*(7+17*r0),dest+sign*(4+7*r1),dest,a))
   col=(181,104,58) if metal>.17 and r0>.55 else (round(100+69*r0),round(46+53*r1),round(158+83*r1))
   opacity=.95*ease((t+.03)/.21)*(1.-ease((t-.83)/.17))
   tiny(trace,t,1/dur,(2.8+2.6*r0)*min(1,area/18),opacity,col,.72)
  t=ease((f-8404.9)/7.2)
  if 0<t<1:
   for j in range(6,0,-1):
    a=ease((f-8404.9-j*.29)/7.2)
    nib(965+30.4*a,337+4*a-2.8*sin(pi*a),3,5,0,(134,70,215),(.34-.041*j)*sin(t*pi))
   x=base_x(f);y=337+4*t-2.8*sin(pi*t)
   nib(x,y,4.6,5.5+3*sin(pi*t),0,(134,62,210),.82*ease(t*4))
   nib(x+1,y,2.4,3,0,(254,224,255),.96*ease(t*4))
   cv.circle(gl,(round(x-ix0),round(y-iy0)),4,.98,-1)
 z=cv.resize(plate,(w,h),interpolation=cv.INTER_AREA).astype('f')
 area=b[iy0:iy0+h,ix0:ix0+w]
 g=cv.GaussianBlur(gl,(0,0),2.8)*.71+cv.GaussianBlur(gl,(0,0),7.3)*1.12
 out=area+(255.-area)*clip(g[:,:,None]*np.float32([.84,.41,1.16]))
 area[:]=lift(out*(1-z[:,:,3:]/255)+z[:,:,:3])
 # Colour only the fibres of the strand at the point of contact. No free-standing line or lens flare.
 Y,U=np.mgrid[294:390,985:1017];Y=Y-341
 p=0.
 for start,span,amp in [(8370,11,.49),(8397,12,.56),(8408,6,.95)]:
  t=(f-start)/span
  if 0<t<1:p=p+amp*sin(pi*t)*np.exp(-((np.abs(Y)-41*t)/13.)**2)
 if np.max(p)>0:
  a=b[294:390,985:1017];m=pf.hairbase[:,:,3].astype('f')/255.
  hit=(p*m)[:,:,None]
  a[:]=lift(a*(1-hit)+np.float32([253,209,255])*hit)
 return b
def shots():
 for f,z in native(9,8349,8413):
  if f<=8378:
   b=pf.render(f);lo=pf.render(f,-.148);hi=pf.render(f,.148)
   sl=np.s_[146:685,540:1240]
   b[sl]=cv.addWeighted(b[sl],.5,cv.addWeighted(lo[sl],.5,hi[sl],.5,0),.5,0)
   b=convergence(f,b)
   z[sl]=b[sl]
  elif f<=8383:convergence(f,z)
  elif f>=8391:
   b=convergence(f,pin(f))
   z[228:458,814:1100]=b[228:458,814:1100]
  yield f,z
if __name__=='__main__':
 if 'bake' in sys.argv:renderpatch('IX_converge',8349,8413,shots(),[8357,8365,8368,8370,8372,8375,8378,8380,8388,8394,8397,8400,8403,8406,8408,8410,8412,8413])
 else:
  for f in [8365,8369,8371,8373,8376,8378,8395,8399,8402,8406,8408,8410,8412]:
   checktile(convergence(f,pf.render(f) if f<8379 else pin(f)),'q'+str(f))

