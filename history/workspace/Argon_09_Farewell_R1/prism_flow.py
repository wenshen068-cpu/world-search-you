from prism09 import *
import facets as glass
from prism_spark import glints,star_specks,residue
def fly(t):
 s=D
 good=(s['launch']<=t)&(s['launch']+s['span']>t)
 ids=np.flatnonzero(good)
 p=(t-s['launch'][ids])/s['span'][ids]
 r=s['r'][:,ids];g=grid[ids]
 def field(k):return s[k][ids]
 x,y=field('x'),field('y')
 a=t-field('launch')
 lens=field('lens')
 hero=field('jewel')|field('sp')
 face=1-ramp((field('eye')-.83)/.68)
 # Displacement follows an eased acceleration into a rising current, with a lateral curl.
 m=.42*p+.58*p*p
 bow=(r[23]-.5)*np.sin(np.pi*p)
 dz=field('dz')*m
 z=dz
 u=(x-865)+field('dx')*m+bow*18
 v=(y-426)+field('dy')*(.69*p+.31*p*p)+(.18*np.cos(x*.07)+bow)*np.sin(p*np.pi)*17
 # A small optical compensation keeps most of the sheet in view as it rises in z.
 u-=dz*(x-865)/860*.90
 v-=dz*(y-426)/860*.98
 # Let the last few ink fragments arrive under the brass.
 pod=field('d')<53
 u=np.where(pod,u*(1-.34*p)+.34*p*110,u)
 v=np.where(pod,v*(1-.34*p)-.34*p*84,v)
 spin=field('theta')*(.56*p+.44*p**1.34)
 roll=field('roll')*p
 # A minority of large facets peel off intact. Others become flecks of faded film.
 rise=ramp((a+.10)/2.80)
 awake=ramp((a+.09)/1.78)
 thin=1.-(.18+.30*r[13])*(1-hero*.78)*rise
 scale=thin*(1-(.35+.33*r[18])*p**1.07)*(1-ramp((p-.83)/.17)*.55)
 scale=np.where(lens,(1-.24*p)*(1-.43*ramp((p-.64)/.36)),scale)
 scale*=1-face*.21*rise
 # Bleed the identity out of the eye and muzzle regions before they can drift apart.
 dog=1-ramp((np.hypot((x-870)/62,(y-564)/53)-.72)/.4)
 sensitive=np.maximum(face,dog*.82)
 fire=(.40+.27*r[6])*(1-ramp((a-.1)/1.85))+.42*ramp((p-.43)/.44)
 op=(1.-(.09+.32*r[24])*(1-.81*hero)*rise)*(1-ramp((p-.51-.16*r[21])/(.49-.16*r[21])))
 op*=1-.26*sensitive*awake
 # Let a leaf fade as the focal cone intersects the viewport.
 sx=865+u*860/(860-z)
 sy=426+v*860/(860-z)
 op*=ramp((sx-521)/51)*ramp((1255-sx)/65)*ramp((sy-135)/40)
 op*=np.where(lens,1-.54*ramp((p-.55)/.27),1)
 op*=1.-.44*ramp((p-.53)/.44)*(1-hero*.66)
 shine=(1.-.43*hero)*(.12+.12*r[5])*np.exp(-a*.93)
 shine+=(.31*sensitive*ramp((a+.65)/1.4))
 shine+=ramp((p-.52)/.46)*(.45+.28*r[8])
 # Free-edge coloration. The sub-cel appears at the exact phase where the original disappears.
 tint=field('tint')
 tint=tint*(1-sensitive[:,None]*.53)+np.array([.65,.42,.93])[None,:]*sensitive[:,None]*.53
 bottom=field('occ')
 params=np.column_stack((u,v,z,field('axis'),spin,roll,g,scale,op,tint,
      awake,np.minimum(.99,shine),.8*ramp(bottom*2.5),fire))
 return params
def packed(src):
 buf=src.astype('f')/255
 return np.minimum(buf,1)
def plates(t,f,b,aa=2):
 # Work in a premultiplied five-channel buffer: RGB, coverage, emitted light.
 params=fly(t)
 tex=packed(cel(min(8359,f)))
 sprite=tex[T:V,L:U].copy()
 event=D['clock']-t
 on=event>0
 source=sprite[:,:,3].copy()
 sprite[:,:,3]*=on
 sprite[:,:,:3]*=sprite[:,:,3:]
 # Light follows the live boundary of the cut, never the outside of the untouched silhouette.
 torn=((~on)&(source>.04)).astype('f')
 edge0=cv.dilate(torn,dd,iterations=2)*sprite[:,:,3]
 hot=edge0*.74+sprite[:,:,3]*ramp(1-event/.98)*.16
 hot*=q(t,-.12,1.85)
 # Protect her last glance during the early releases.
 zone=b[T:,L:]
 z=np.zeros((hh,ww,5),np.float32);z[:,:,:3]=zone/255;z[:,:,3]=1
 moving=np.zeros((hh,ww),np.float32)
 direction=params[:,2]
 band=np.digitize(direction,[-106,0,126,219,314,416])
 canvas=np.zeros((hh*aa,ww*aa,5),np.float32)
 for n in range(7):
  if n==2:
   z[:,:,:3]=z[:,:,:3]*(1.-sprite[:,:,3:])+sprite[:,:,:3]
   z[:,:,4]=z[:,:,4]*(1.-sprite[:,:,3])+hot
   moving*=1.-sprite[:,:,3]
  ids=np.flatnonzero(band==n)
  if len(ids)==0:continue
  ids=ids[np.argsort(direction[ids])]
  canvas.fill(0)
  glass.draw(canvas,tex,params,ids,L,T,aa)
  img=cv.resize(canvas,(ww,hh),interpolation=cv.INTER_AREA)
  radius=(.64,0.,0.,.48,1.02,1.99,3.45)[n]
  if radius>0:
   img=cv.GaussianBlur(img,(0,0),radius)
  a=img[:,:,3]
  z[:,:,:3]*=1.-img[:,:,3:4]
  z[:,:,:3]+=img[:,:,:3]
  z[:,:,4]*=1-a
  z[:,:,4]+=img[:,:,4]
  moving=moving*(1-a)+a
 emission=z[:,:,4]
 fresh=blur(hot,2.2)
 inner=blur(emission,2.5)*.76+fresh*.4
 near=blur(emission,8.7)*1.33+blur(hot,6.5)*.48
 dust=blur(emission,22)*1.13
 # A slight persistence remains over the former pixels without painting the face a second time.
 expiring=ramp(-event*.49)*(1.-ramp((-event-1)/4.1))*source
 wake=blur(expiring,12)*.37*(1.-.87*sprite[:,:,3])
 fill=write_rgb(255*z[:,:,:3])
 # Limit the light per area so that a large cluster cannot bleach the entire film.
 depth=inner+near*.75
 guard=1/(1.+depth*1.20)
 zone[:]=radiance(fill,1.5*hot+.14*emission,depth*guard,(dust+wake)*guard,co=(.91,.47,1.25))
 high=zone.astype('f')
 clip=ramp((high[:,:,1]-223.)/32)
 high[:,:,1]-=clip*9.*ramp((depth+hot)*2.8)
 zone[:]=write_rgb(high)
 glints(zone,params,t)
 return moving,sprite[:,:,3]
def render(f,t=0,aa=2):
 if f<start09:return shot(f,False)
 b=background(f).copy()
 if f<8379:
  moved,body=plates(f-start09+.45+t,f,b,aa)
 residue(f,t,b)
 x,y=markers[f]
 s=pin(f)
 if s is not None:alpha(b,s,x-R,y-R)
 gleam(f,b,x,y)
 star_specks(f,t,b,x,y)
 lock=hair(f)
 if lock is None and f>=8368:lock=hairbase
 if lock is not None:
  if f<8379:
   cut=(1-body[294-T:390-T,985-L:1017-L])*(1-moved[294-T:390-T,985-L:1017-L])
   lock=lock.copy();lock[:,:,3]=np.uint8(lock[:,:,3]*cut+.5)
  alpha(b,lock,985,294)
 rail(b,f)
 return b
def preview():
 panel=I.new('RGB',(4*363,4*288))
 now=time.time()
 for k,ts in enumerate((1,4,6,8,10,12,14,16,17,18,19,20,22,24,26,28)):
  a=render(start09+ts)
  print(ts,round(time.time()-now,1),flush=True)
  save(P/f'view{ts}.png',a)
  panel.paste(I.fromarray(a[144:,540:1266]).resize((363,288),I.Resampling.LANCZOS),((k%4)*363,(k//4)*288))
 panel.save(P/'sheets.png')
if __name__=='__main__':preview()
