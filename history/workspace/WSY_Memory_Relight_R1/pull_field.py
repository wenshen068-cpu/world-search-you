from engine import *
class Field:
 def __init__(self,n,z,sx,sy,bx,by,H):
  self.n=n
  a,e,b,c,d=ranges[n]
  self.b=b;self.c=c;self.first=b-early[n]
  unit={1:14,2:14,3:14,4:12,5:14,7:8,8:13,6:10}[n]
  # Independently sized cells in a quadtree with stable IDs throughout the exposure.
  self.unit=unit
  rng=np.random.default_rng(950000+n)
  alpha=z[:,:,3]
  envelope=cv.dilate(alpha,np.ones((29,29),np.uint8)) if n in (3,4,5,8) else cv.dilate(alpha,np.ones((13,13),np.uint8))
  g=[]
  def breaks(x,y,k):
   sec=alpha[y:y+k,x:x+k]
   if not sec.size or np.max(envelope[y:y+k,x:x+k])<7:return
   face=abs(x+k/2-sx+H*1.25)<H*1.82 and abs(y+k/2-sy-H*(1 if n!=7 else -1))<H*1.27
   if k>unit or (k==unit and k%2==0 and (rng.random()<(.52 if face else .28) or sec.mean()<71)):
    if k>unit and k==unit*2 and sec.mean()>185 and not face and rng.random()<.068 and x+k<=1280 and y+k<=720:
     g.append((x,y,k,k));return
    for i in [0,k//2]:
     for j in [0,k//2]:breaks(x+i,y+j,k//2)
   else:g.append((x,y,min(k,1280-x),min(k,720-y)))
  for y in range(0,720,unit*2):
   for x in range(0,1280,unit*2):breaks(x,y,unit*2)
  self.g=g=np.int32(g)
  x0,y0,w,h=g.T;x=x0+w*.5;y=y0+h*.5
  self.x=x;self.y=y
  r=self.r=rng.random((23,len(g)))
  dy=y-by;dx=x-bx;dist=np.hypot(dx,dy)
  dir=-1 if n==7 else 1
  u=(x-sx+H*1.14)/(H*2.09)
  v=(y-sy-dir*H*.94)/(H*1.79)
  protect=np.hypot(u,v)
  face=protect<1
  bun=(np.hypot(dx/(H*.51),dy/(H*.96))<1)
  self.inner=ramp((1.16-protect)*3.)
  # Broad domains peel first; the final hand silhouette and both eyes survive the first half.
  med=np.percentile(dist,93)
  launch=self.first+(.61*(c-self.first))*np.clip(1.11-dist/med,0.,1.)
  launch+=1.9*r[0]+.65*np.sin(x/27+y/34)+.48*np.cos(y/24)
  launch=np.clip(launch,self.first,c-6)
  launch=np.where(face,np.maximum(launch,b+(c-b)*.40+1.76*r[2]-.74*protect),launch)
  if n==5:launch=np.where((x<731)&(y>400),np.maximum(launch,b+.76*r[15]),launch)
  if n==3:launch=np.where((x<609)&(y<326),np.maximum(launch,b+.59*r[15]),launch)
  if n==8:
   launch=np.where((x<660)&(y>285)&(y<540),np.maximum(launch,7795+.94*r[14]),launch)
   launch=np.where(((x>635)&(x<963)&(y>115)&(y<446))|face,7803.16+1.32*r[4],launch)
  if n==6:
   # VI resolves to a 0.486x cel before the star becomes the inlay. The dark chronometer, type and brass sights have their own mattes.
   eye6=np.hypot((x-564)/75,(y-415)/49)
   self.inner=ramp((1.42-eye6)*2.)
   launch=self.first+9.5*np.clip(1.-dist/301,0,1)+1.82*r[7]+.8*np.cos(y*.047)
   launch=np.clip(launch,self.first,b+9.6)
   launch=np.where(eye6<1.07,b+8.82+1.29*r[15]-.46*eye6,launch)
   face=eye6<1.2
  launch=np.where(bun,c-3.7+1.66*r[5],launch)
  end=np.minimum(c-.24,np.maximum(launch+3.3,c-.98-r[3]*np.where(face,2.8,5.73)))
  # A few identified slivers enter behind the actual jewel, then go on to the centre line.
  pick=np.flatnonzero((sx-x>H*.52)&(abs(y-sy)<H*1.55)&~bun&(w>=unit*.94)&(alpha[y.astype(int),x.astype(int)]>197))
  self.pick=pick=pick[np.argsort(r[7,pick])[:6]]
  launch[pick]=np.minimum(launch[pick],c-5.7)
  end[pick]=c-(np.arange(len(pick))%2)*.65
  self.takeoff=launch;self.end=end
  agenda=np.full(alpha.shape,self.first+.15,'f')
  for i,(xx,yy,ww,hh) in enumerate(g):agenda[yy:yy+hh,xx:xx+ww]=launch[i]
  self.agenda=agenda
  self.occupied=np.array([alpha[y:y+h,x:x+w].mean()/255 for x,y,w,h in g])
  self.bright=r[8]>.89
  col=z[y.astype(int),x.astype(int),:3].astype('f')/255
  bronze=ramp((col[:,0]-col[:,2]+.01)*3.4)*.85
  irid=(r[6]>.85)*(1-bronze)
  tc=np.array([.622,.39,.978])+np.array([.22,.21,.07])*(r[10,:,None]-.5)
  tc=tc*(1-irid[:,None])+np.array([.40,.702,.99])*irid[:,None]
  self.tint=tc*(1-bronze[:,None])+bronze[:,None]*np.array([.99,.69,.35])
  self.tint=self.tint*(1.-self.inner[:,None]*.5)+np.array([.69,.43,.91])*(self.inner[:,None]*.5)
  self.zmax=np.where(r[11]<.48,-100-182*r[12],43+205*r[12])
  self.focus=(w>unit)&(r[13]>.68)
  self.zmax[self.focus]=480+r[10,self.focus]*195
  self.zmax[pick]=0
  self.bbox=(max(0,min(x0)-78),max(0,min(y0)-75),min(1280,max(x0+w)+73),min(720,max(y0+h)+66))
 def geometry(self,t,sx,sy,bx,by):
  d=self
  p=np.clip((t-d.takeoff)/(d.end-d.takeoff),0.,1.)
  age=t-d.takeoff
  ids=np.flatnonzero((p>0)&(p<1))
  n=d.n
  dx=d.x-bx;dy=d.y-by
  dist=np.maximum(1,np.hypot(dx,dy))
  r=d.r
  turn=(r[8]-.5)*np.minimum(128,dist*.57)*np.sin(p*np.pi)
  glide=p*(.285+.715*p)
  part=(r[15]-.5)*np.sin(p*np.pi)*np.minimum(72,dist*.42)
  x=d.x-dx*glide+turn*dy/dist+part*dx/dist
  y=d.y-dy*glide-turn*dx/dist+part*dy/dist+(r[16]-.5)*15*glide
  # Depth is strongest before the return. Project the laminated cel into the same camera as IX.
  z=d.zmax*np.sin(np.pi*p)**1.48
  k=d.focus; x[k]+=(d.x[k]-bx)*.135*np.sin(np.pi*p[k])
  y[k]+=(-28+11*r[2,k])*np.sin(np.pi*p[k])
  pick=d.pick
  a=np.clip((t-d.takeoff[pick])/np.maximum(1.,d.end[pick]-d.takeoff[pick]-3.2),0,1)**1.33
  j=np.clip((t-d.end[pick]+3.2)/3.2,0,1)
  offset=(np.arange(len(pick))-2.5)*2.6
  x[pick]=d.x[pick]*(1-a)+sx*a+(bx-sx)*j**.68
  y[pick]=d.y[pick]*(1-a)+(sy+offset)*a+(by-sy)*j
  w=d.g[:,2]
  rise=ramp(age/2.21)
  fac=(w>d.unit)
  sensitive=d.inner
  scale=(1.-(.13+r[17]*.32)*(1-.64*fac)*rise)*(1-(.36+.39*r[18])*p)
  scale*=1-.25*sensitive*rise
  scale[pick]=.41+.36*(1-p[pick])
  op=(1.-(.12+.25*r[9])*rise)*(1-ramp((p-.53-.2*r[0])/(.47-.2*r[0])))
  op[pick]=.91*(1-ramp((p[pick]-.89)/.12))
  op*=1-.14*sensitive*rise
  if n==7:op*=.77
  bleach=(.11+.13*r[5])*np.exp(-np.maximum(0,age)*.84)+.25*sensitive*rise+.52*ramp((p-.48)/.5)
  bleach[pick]*=.41
  spin=(.45+.84*r[1])*np.pi*p
  roll=(r[2]-.5)*np.pi*1.23*p
  shine=(.21+.34*r[3])*(1-ramp((age-.1)/1.8))+.37*ramp((p-.38)/.51)
  return np.column_stack(((x-865)*(1-z/860),(y-426)*(1-z/860),z,r[4]*np.pi*2,spin,roll,
      d.g,scale,op,d.tint,ramp((age+.13)/1.66),np.minimum(.97,bleach),r[7]*.57*np.minimum(1.,self.occupied*2.35),shine))[ids]


 def apply(self,f,b,z,sx,sy,bx,by):
  t=f+.5
  x0,y0,x1,y1=self.bbox
  h=y1-y0;w=x1-x0
  src=I.fromarray(z)
  target=np.array(b.crop(self.bbox))
  bg=target[:,:,:3].astype('f')/255
  tex=z.astype('f')/255
  a=tex[y0:y1,x0:x1]
  shade=a[:,:,3]
  dt=self.agenda[y0:y1,x0:x1]-t
  cover=(dt>0)*shade
  torn=((dt<=0)&(shade>.06)).astype('f')
  edge=cv.dilate(torn,dd,iterations=2)*cover
  seam=(edge*.84+cover*ramp(1.-dt/1.31)*.17)*q(t,self.first,self.first+1.53)
  if self.n==7:seam*=.70
  if self.n==6:seam*=.65
  active=self.geometry(t,sx,sy,bx,by)
  aa=2
  Z=active[:,2]
  # Keep approaching distant pieces behind the live drawing, never over a stem, eye, or finger.
  g=np.digitize(Z,[-142,0,197,316])
  luminous=np.zeros((h,w),'f')
  view=np.zeros((h*aa,w*aa,5),'f')
  for lane in range(5):
   if lane==2:
    bg=bg*(1.-cover[:,:,None])+a[:,:,:3]*cover[:,:,None]
    luminous=luminous*(1-cover)+seam
   ids=np.flatnonzero(g==lane)
   if not len(ids):continue
   ids=ids[np.argsort(Z[ids])]
   view.fill(0)
   facets.draw(view,tex,active,ids,x0,y0,aa)
   plane=cv.resize(view,(w,h),interpolation=cv.INTER_AREA)
   sigma=(.69,0.,0.,.63,1.96)[lane]
   if sigma:plane=cv.GaussianBlur(plane,(0,0),sigma)
   v1=plane[:,:,3]
   # Retain the actor's protected gaze even if a near-plane fragment crosses it.
   mute=1.-cover*.87 if lane>=2 else 1.
   alpha=v1*mute
   bg=bg*(1.-alpha[:,:,None])+plane[:,:,:3]*(mute[:,:,None] if lane>=2 else 1.)
   luminous=luminous*(1-alpha)+plane[:,:,4]*mute
  warm=blur(luminous,2.6)*.82+blur(seam,1.8)*.44
  near=blur(luminous,8.2)*.95+blur(seam,5.6)*.64
  after=blur(ramp(-dt*.52)*(1-ramp((-dt-1.)/4.0))*shade,11)
  inner=warm+near*.72
  roll=1./(1.+1.04*inner)
  far=(1.33*blur(luminous,20)+.38*after*(1.-.9*cover))*roll
  z1=write_rgb(bg*255)
  if self.n==6:inner*=.65;far*=.56
  target[:,:,:3]=radiance(z1,1.55*seam+.17*luminous,inner*roll,far,co=(.94,.54,1.32))
  b.paste(I.fromarray(target),(x0,y0))
