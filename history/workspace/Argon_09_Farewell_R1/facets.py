"""Depth-sorted textured fragments • rasterizer in camera space • colour and emission buffers."""
import numpy as np, math
from numba import njit
@njit(cache=True,inline='always')
def sat(v):return min(1.,max(v,0.))
@njit(cache=True,inline='always')
def smooth(v):
 s=sat(v)
 return s*s*(3-2*s)
@njit(cache=True)
def draw(buf,atlas,params,order,ox,oy,aa):
 # Camera z points towards the viewer. Each tile is a little plane holding the original UVs.
 focus=860.;cx=865.;cy=426.
 H,W=buf.shape[0:2]
 for idx in order:
  v=params[idx]
  x,y,z=v[0],v[1],v[2]
  axis,tilt,roll=v[3],v[4],v[5]
  px,py=v[6],v[7]
  w,h=v[8],v[9]
  scale,opacity=v[10],v[11]
  if scale<.012 or opacity<.008:continue
  tintR,tintG,tintB=v[12],v[13],v[14]
  glass,bleach,floor,fire=v[15],v[16],v[17],v[18]
  # Rodrigues rotation, followed by a roll about the camera axis.
  ua=math.cos(axis);va=math.sin(axis)
  st=math.sin(tilt);ct=math.cos(tilt)
  cr=math.cos(roll);sr=math.sin(roll)
  a11=ct+(1-ct)*ua*ua;a12=(1-ct)*ua*va;a22=ct+(1-ct)*va*va
  ux=cr*a11-sr*a12;uy=sr*a11+cr*a12;uz=-va*st
  vx=cr*a12-sr*a22;vy=sr*a12+cr*a22;vz=ua*st
  nx=st*(cr*va+sr*ua);ny=st*(sr*va-cr*ua);nz=ct
  # Foreshortening, Fresnel rim and a travelling specular return in the turning facet.
  l=focus-z;vf=focus/l
  view=abs(nz*l-nx*x-ny*y)/math.sqrt(l*l+x*x+y*y)
  fx=(1-view)**2
  reflect=abs(nx*(-.357)+ny*(-.461)+nz*.812)
  spec=(max(reflect,0)**33)
  spec2=(abs(nx*.55-ny*.20+nz*.81)**46)
  hot=sat(spec*.89+spec2*.84+fx*.44+fire*.82)
  # The two faces have different density. A thin beveled edge catches light near grazing.
  surface=(.74+.17*abs(nz)+.125*(nx-ny)) if nz>0 else (.62+.13*abs(nz)+.097*(nx-ny))
  halflight=(.11+.14*hot+.06*fx)
  # Project all four corners to get a conservative bounding box.
  xa=1.e6;xb=-1.e6;ya=1.e6;yb=-1.e6
  for i in range(4):
   tx=(-1 if i%2==0 else 1)*.5*w*scale
   ty=(-1 if i<2 else 1)*.5*h*scale
   scl=focus/(l-tx*uz-ty*vz)
   sx=(cx+(x+tx*ux+ty*vx)*scl-ox)*aa
   sy=(cy+(y+tx*uy+ty*vy)*scl-oy)*aa
   xa=min(xa,sx);xb=max(xb,sx);ya=min(ya,sy);yb=max(yb,sy)
  amin=max(0,int(math.floor(xa)));amax=min(W,int(math.ceil(xb)))
  bmin=max(0,int(math.floor(ya)));bmax=min(H,int(math.ceil(yb)))
  if amax<=amin or bmax<=bmin:continue
  for iy in range(bmin,bmax):
   ry=((iy+.5)/aa+oy-cy)/focus
   ay=uy+ry*uz;by=vy+ry*vz;dy=ry*l-y
   for ix in range(amin,amax):
    rx=((ix+.5)/aa+ox-cx)/focus
    ax=ux+rx*uz;bx=vx+rx*vz;dx=rx*l-x
    det=(ax*by-ay*bx)*scale
    if abs(det)<1e-8:continue
    tu=(dx*by-dy*bx)/det+w*.5
    tv=(dy*ax-dx*ay)/det+h*.5
    if tu<0 or tu>=w or tv<0 or tv>=h:continue
    tx=tu/w;ty=tv/h
    # Exact texture footprint. Clamp taps to the current shard, never borrow the neighbour's eye.
    u=max(0.,min(w-1.,tu-.5))+px
    v1=max(0.,min(h-1.,tv-.5))+py
    x0=int(u);y0=int(v1);fx1=u-x0;fy1=v1-y0
    x1=min(x0+1,atlas.shape[1]-1);y1=min(y0+1,atlas.shape[0]-1)
    k00=(1-fy1)*(1-fx1);k10=(1-fy1)*fx1;k01=fy1*(1-fx1);k11=fy1*fx1
    a=atlas[y0,x0,3]*k00+atlas[y0,x1,3]*k10+atlas[y1,x0,3]*k01+atlas[y1,x1,3]*k11
    alpha=opacity*(a+(1-a)*floor*glass)
    if alpha<.003:continue
    # Bevels, a split along a facet, silver edge and a fine streak across the lacquer.
    lft=min(tu,tv);rgt=min(w-tu,h-tv)
    band=.92 if w>=11 else .67
    rim=1.-smooth(min(lft,rgt)*scale/band)
    hilite=(.86 if lft<rgt else .22)+.35*fx
    seam=tx-.57*ty
    pane=.088 if seam<-.09 else (-.065 if seam>.68 else (.032 if seam<.15 else -.017))
    stripe=1-smooth(abs(seam-.2-.78*nx-.58*ny)*8)
    ray=sat((hot*.36+.055)*stripe+(fx*.65+hot*.29+hilite)*rim*.84+spec*.40+spec2*.47)
    ray=ray*glass
    weight=sat(glass*(.49+.16*hot+.11*fx)+bleach*.24)
    alpha*=min(1.,1.-glass*.19+ray*.34+.19*fx)
    inv=1-alpha
    for c in range(3):
     col=atlas[y0,x0,c]*k00+atlas[y0,x1,c]*k10+atlas[y1,x0,c]*k01+atlas[y1,x1,c]*k11
     tc=tintR if c==0 else tintG if c==1 else tintB
     # Internally lit facets retain pigment and lines until the final turn.
     pigment=(col*(1-weight)+tc*weight)
     pigment= pigment*(1+glass*(surface+pane+.095*(1-ty)-1))+glass*halflight*tc
     pigment+=glass*rim*(.07 if lft<rgt else -.16)*tc
     light=sat(bleach+ray*(1-bleach))
     value=pigment*(1-light)+light*(1.03 if c!=1 else .991)
     buf[iy,ix,c]=inv*buf[iy,ix,c]+alpha*sat(value)
    buf[iy,ix,3]=inv*buf[iy,ix,3]+alpha
    buf[iy,ix,4]=inv*buf[iy,ix,4]+alpha*(ray*.94+bleach*.95+fire*.45+glass*.048)

