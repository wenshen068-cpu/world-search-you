from prism09 import *
import facets as glass
def glints(zone,params,t):
 # Incandescent raking edge visible only on the transit through a grazing angle.
 p=params[params[:,8]>=11]
 if not len(p):return
 ux,uy=np.cos(p[:,3]+p[:,5]),np.sin(p[:,3]+p[:,5])
 sn=np.sin(p[:,4])
 nx,ny,nz=sn*uy,-sn*ux,np.cos(p[:,4])
 lenz=860-p[:,2];mag=860/lenz
 cosine=abs(nz*lenz-nx*p[:,0]-ny*p[:,1])/np.sqrt(lenz**2+p[:,0]**2+p[:,1]**2)
 inten=ramp((.37-cosine)/.36)*p[:,11]*p[:,15]*(1-ramp((np.abs(p[:,2])-125)/200))
 # Keep only those facets carrying enough surface area and within near focus.
 for k in np.flatnonzero(inten>.09):
  r=p[k]
  x=865+r[0]*mag[k]-L;y=426+r[1]*mag[k]-T
  m=min(19.,r[8]*r[10]*mag[k]*.65)
  if m<2.6:continue
  ix=int(x);iy=int(y);bb=31
  x0=max(0,ix-bb);x1=min(ww,ix+bb);y0=max(0,iy-bb);y1=min(hh,iy+bb)
  if x0>=x1 or y0>=y1:continue
  Y,X=np.ogrid[y0:y1,x0:x1]
  a=(X+.5-x)*ux[k]+(Y+.5-y)*uy[k]
  b=(Y+.5-y)*ux[k]-(X+.5-x)*uy[k]
  line=np.exp(-(b/.80)**2)*ramp((m*1.12-np.abs(a))/(m*.40))
  caustic=np.exp(-((b/3.17)**2+(a/(m*.78))**2))
  k1=(np.exp(-(b*b+a*a)/42)*.31+line*1.61+caustic*.68)*inten[k]
  z=zone[y0:y1,x0:x1].astype('f')
  hue=np.float32([.87,.68,.99]) if r[12]<.8 else np.float32([1,.74,.52])
  zone[y0:y1,x0:x1]=write_rgb(255-(255-z)*np.exp(-k1[:,:,None]*hue)+k1[:,:,None]*hue*28)
def detachment():
 # Follow the engraved, disappearing portions of the actual pin, not a radial burst.
 rng=np.random.default_rng(916)
 data=[]
 for (ix,iy),kv in cells.items():
  if abs(ix)+abs(iy)<2 or abs(ix)>6 or abs(iy)>8:continue
  k=next((f for f in range(8388,8406) if kv>erosion(f)+.001),None)
  if k is None or k>8401:continue
  u,v=R+ix*5-2,R+iy*5-2
  a=pin(k-1)[v:v+5,u:u+5,3]
  if a.mean()<65:continue
  if a.mean()>218 and rng.random()<.74:continue
  if rng.random()<.43:continue
  # Randomness is fixed per native cell.
  data.append((k,ix,iy,u,v,*rng.random(6)))
 return data
DET=detachment()
def star_specks(f,offset,b,x,y):
 if not 8388<=f<8407:return
 pieces=[]
 for k,ix,iy,u,v,r0,r1,r2,r3,r4,r5 in DET:
  dur=min(8407-k,6+r1*4)
  phase=(f-k+.47+offset)/dur
  if phase<=0 or phase>=1:continue
  # Near-tangent lift, briefly illuminated before the metal turns edge on.
  a=phase**.91
  vx=ix*1.13+iy*1.24+6*(r4-.6)
  vy=-7-9*r1+iy*1.16-ix*.35
  z=(r3-.58)*70*phase
  dx=x+.5+ix*5+vx*a;dy=y+.5+iy*5+vy*a
  if dx>982:dx=982+(dx-982)*.29
  s=(1.-.84*phase)*(.78+r4*.21)
  opacity=(1.-ramp((phase-.12)/.82))*.79
  dye=[.77,.48,1] if r3<.75 else [.97,.68,.54]
  pieces.append([(dx-865)*(1-z/860),(dy-426)*(1-z/860),z,r1*6.28,phase*(1.7+2*r0),phase*(r5-.5)*4,u,v,5,5,s,opacity,*dye,1.,.18+.58*phase,.38,.60])
 if not pieces:return
 params=np.array(pieces)
 atlas=smallpin(8390).astype('f')/255
 buf=np.zeros((432,432,5),np.float32)
 glass.draw(buf,atlas,params,np.argsort(params[:,2]),x-72,y-72,3)
 a=cv.resize(buf,(144,144),interpolation=cv.INTER_AREA)
 spot=b[y-72:y+72,x-72:x+72]
 hot=a[:,:,4]
 z=write_rgb(spot*(1-a[:,:,3:4])+a[:,:,:3]*255)
 spot[:]=radiance(z,hot*.35,blur(hot,1.55)*1.35,blur(hot,4.0)*2.2)


def residual_paths():
 # Follow a handful of the original lifted chips after the last ink has left them.
 r=D['r']
 indices=np.flatnonzero((D['occ']>.85)&(D['launch']>14)&(D['launch']<23)&(D['span']>7)&
   (D['d']>67)&(D['d']<220)&(D['eye']>1.3)&(D['y']>278)&(~D['sp'])&(D['launch']+D['span']>26))
 idx=indices[np.argsort(r[28,indices])[:17]]
 return idx
dustidx=residual_paths()
def residue(f,offset,b):
 if f<8370 or f>8386:return
 r=D['r']
 for i in dustidx:
  birth=D['launch'][i]+D['span'][i]*.68
  death=32+6*r[23,i]
  life=(f-8349+.45+offset-birth)/(death-birth)
  if life<=0 or life>=1:continue
  p=.68+life*.58
  t=.42*p+.58*p**2
  # Sub-pixel fragments retain their direction, slow, and go out.
  x=D['x'][i]+D['dx'][i]*t*(1+.9*r[29,i])
  y=D['y'][i]+D['dy'][i]*p*(.83+.39*r[30,i])
  if x<578 or x>1185 or y<180 or y>650 or (abs(x-995)<17 and abs(y-342)<60):continue
  k=ramp(life/.18)*(1-ramp((life-.28)/.72))
  k*=.30+.68*r[31,i]
  ix=int(x);iy=int(y)
  y0=iy-12;x0=ix-12
  hy,hx=np.ogrid[y0:y0+24,x0:x0+24]
  h=(hy+.5-y)**2+(hx+.5-x)**2
  hot=np.exp(-h/(1.+3.2*r[26,i]))
  haze=np.exp(-h/26.)
  z=b[y0:y0+24,x0:x0+24].astype('f')
  if r[25,i]>.56:
   c=D['tint'][i]
   z+=(c*255-z)*(k*hot)[:,:,None]*.79
   z+=haze[:,:,None]*k*np.array([14,6,22])
  else:
   z+=(.35*haze+hot)[:,:,None]*k*np.array([56,47,70])
  b[y0:y0+24,x0:x0+24]=write_rgb(z)

