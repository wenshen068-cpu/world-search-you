"""09 • A transparent leaf of video lifts out of the paper. 30 fps absolute frame numbers."""
from phosphor import *
from numba import njit
import math,time
from pathlib import Path
P=out/'Prism'
P.mkdir(exist_ok=True)
start09=8349
L,T,U,V=512,128,1280,720
ww,hh=U-L,V-T
Q,_,_=load_original()
@lru_cache(14)
def cel(f):
 z,pt=Q.sitter(min(8359,f))
 return np.array(z)
@lru_cache(6)
def background(f):
 a=read(f)
 if f<8379:
  a[:,540:]=np.asarray(Q.field(f))[:,540:,:3]
 return a
def randgrid():
 # One connected mosaic, grains no larger than 24px. Each UV square owns part of the cel.
 rng=np.random.default_rng(912091)
 alpha=cel(8359)[:,:,3]
 rec=[]
 def split(x,y,n):
  sl=alpha[y:y+n,x:x+n]
  if sl.size==0 or np.max(sl)<5:return
  mask=sl.mean()/255
  cx=x+n*.5;cy=y+n*.5
  head=((cx-867)/90)**2+((cy-411)/64)**2<1
  hero=((cx-685)/44)**2+((cy-594)/60)**2<1 or ((cx-1042)/60)**2+((cy-558)/53)**2<1 or ((cx-768)/30)**2+((cy-302)/46)**2<1
  lock=(abs(cx-995)<32 and abs(cy-342)<62)
  keep=rng.random()
  if n==24 and (mask<.66 or head or lock or keep>(.40 if hero else .093)) or n==12 and (mask<.25 or lock or keep>(.5 if not head else .23)):
   k=n//2
   for a in (0,k):
    for b in (0,k):split(x+a,y+b,k)
  elif n==12 and keep<.105 and mask>.62:
   if rng.random()<.38:rec.extend([[x,y,6,12],[x+6,y,6,12]])
   else:rec.extend([[x,y,12,6],[x,y+6,12,6]])
  else:rec.append([x,y,n,n])
 for y in range(168,720,24):
  for x in range(552,1152,24):split(x,y,24)
 return np.array(rec)
grid=randgrid()
@njit(cache=True)
def stamp_time(grid,starts):
 clocks=np.full((720,1280),1000.,np.float32)
 for i in range(len(starts)):
  x,y,w,h=grid[i]
  clocks[y:y+h,x:x+w]=starts[i]
 return clocks
def source_data():
 static=cel(8359)
 rng=np.random.default_rng(2241309)
 r=rng.random((32,len(grid)))
 x,y,w,h=grid.T.copy().astype(float)
 x+=.5*w;y+=.5*h
 a=(x-993);b=(y-342)
 d=np.hypot(a,b)
 # Lower curls release first. The two eyes are released as a single exposure.
 outer=np.hypot(a*.96,b*1.17)
 launch=23.15-outer*.051
 launch-=3.85*np.exp(-((x-757)/92)**2-((y-252)/79)**2)
 launch+=.69*np.sin(x*.042+y*.026)+.56*np.sin(x*.015-y*.064)+.57*np.cos(y*.115+x*.048)
 launch+=(r[0]-.5)*3.3
 launch+=-2.*ramp((y-610.)/91)
 eye=np.minimum(np.hypot((x-832)/43,(y-410)/36),np.hypot((x-910)/42,(y-404)/41))
 face=np.hypot((x-868)/83,(y-418)/66)
 launch=np.where(face<1.02,17.8+(x-859)*.024-1.6*(face**2)+.8*r[0],launch)
 launch=np.where(eye<1.03,17.92+(x-859)*.005+.60*r[2],launch)
 # Bottom tips at the crop should retract in the picture plane, never flow over the rule.
 core=np.hypot(a/29,b/62)
  # Irregular inward overlap follows the painted lock, never the rectangle of the asset.
 launch=np.maximum(launch,21.4+2.69*(1-ramp((core-.07)/1.25))+.80*r[0]-25*ramp((core-.65)/.9))
 launch+=np.where(d<66,.38*np.sin(y*.165)+.3*np.cos(x*.164),0.)
 launch=np.minimum(25.1,np.maximum(0.,launch))
 launch=np.where(launch<.85,r[2]*.94,launch)
 launch=np.round(launch*4)*.25
 clock=stamp_time(grid,launch)
 special=(w==24)&(h==24)
 # Few long-lived leaves peel towards the lens. A wider layer migrates behind the cel.
 lens=special & (r[4]>.72)&(launch<14)&(y<677)&(x>660)&((abs(x-861)>72)|(y>571))
 jewel=(special|(r[3]>.96))&(eye>1.3)&(y<668)&(launch<18.7)
 tail=(r[7]>.92)&(launch<21)
 span=6.45+r[1]*7.8+1.4*jewel+4.1*special+1.9*lens+2.2*tail
 span=np.where(eye<1.13,5.2+r[1]*3.7,span)
 span=np.minimum(span,29.85-1.9*r[6]-launch+.1)
 span=np.maximum(2.65,span)
 dz=np.where(lens,620+100*r[4],np.where(r[3]<.43,-110-244*r[8],55+r[8]**2*283))
 # A small bias parts the flow to either side of the gaze.
 side=np.tanh((x-865)/87)
 ux=(.74*side+1.19*(r[9]-.5)+.15*np.cos(y/22))
 uy=-(.35+.92*r[10]+.18*side)
 dx=span*ux*6.4
 dy=span*uy*6.4
 # Thin chips rise in a loose stream, while pieces under the bun pass behind the setting.
 dx=np.where(d<84,dx*.48-a*.43,dx)
 dy=np.where(d<84,dy*.44-b*.43,dy)
 # Camera origin corresponds to the window's centre. Length units are pixels at z=0.
 dx=np.where(lens,dx*.27+side*18.,dx)
 dy=np.where(lens,dy*.71,dy)
 dx=np.maximum(dx,554-x)
 dx=np.minimum(dx,1180-x)
 dy=np.maximum(dy,157-y)
 # Body pigment fixes each fragment's tint. Identity is preserved by sampling UV coordinates later.
 rgb=[];occ=[]
 for i,(ix,iy,n,m) in enumerate(grid):
  c=static[iy:iy+m,ix:ix+n].astype('f')
  rgb.append(np.sum(c[:,:,:3]*c[:,:,3:],axis=(0,1))/max(1,c[:,:,3].sum()))
  occ.append(c[:,:,3].mean()/255)
 rgb=np.array(rgb)/255
 occ=np.array(occ)
 gold=ramp((rgb[:,0]-rgb[:,2]+.02)*3.9)
 gold=np.maximum(gold,(r[18]>.941)*.82)
 cool=(r[15]>.80)*(1.-gold)
 tint=np.array([.65,.413,.974])+(r[16,:,None]-.5)*np.array([.20,.20,.07])
 tint=tint*(1-cool[:,None])+np.array([.425,.718,.985])*cool[:,None]
 tint=tint*(1-gold[:,None])+np.array([.992,.710,.397])*gold[:,None]
 tint=np.clip(tint,.04,.99)
 # Most chips have one face roll. Front-plane shards turn more slowly.
 axis=np.pi*2*r[14]
 theta=(.37+.84*r[12])*np.pi
 roll=(r[11]-.5)*np.pi*1.23
 # Store motion and colour information independently from the raster pass.
 return dict(clock=clock[T:V,L:U],r=r,x=x,y=y,w=w,h=h,launch=launch,span=span,
  dz=dz,dx=dx,dy=dy,axis=axis,theta=theta,roll=roll,eye=eye,d=d,tint=tint,
  lens=lens,sp=special,jewel=jewel,tail=tail,occ=occ,gold=gold,rgb=rgb)
D=source_data()
def summary():
 print('total,special,lens,jewel',len(grid),*(D[k].sum() for k in ('sp','lens','jewel')))
 print('largest',np.column_stack([D[k][D['sp']] for k in ('x','y','launch','span','lens')]).round(2))
 preview=I.new('RGB',(4*348,3*270))
 for j,t in enumerate((1,4,6,8,11,13,15,17,18,19,21,24)):
  a=cel(8359)[T:,L:].copy()
  a[D['clock']<=t]=0
  b=np.full((hh,ww,3),225,np.uint8);alpha(b,a,0,0)
  preview.paste(I.fromarray(b[52:,32:728]).resize((348,270),I.Resampling.LANCZOS),((j%4)*348,(j//4)*270))
 preview.save(P/'timing.jpg',quality=96)
if __name__=='__main__':summary()
