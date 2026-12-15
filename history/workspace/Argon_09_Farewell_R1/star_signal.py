"""IX/09 • pin loses light before its silhouette loses a single cell.
All times in original frame coordinates. Fixed camera/lock, native 5px tessellation.
"""
from phosphor import *
from prism_spark import DET, residue
import facets as glass
root=out/'Prism'
dest=root/'Star'
dest.mkdir(exist_ok=True)
X0,Y0=958,337
yy,xx=np.mgrid[-S:S,-S:S].astype('f')
rr=np.sqrt(yy*yy+xx*xx)
def whole(t):
 z=np.zeros((2*S,2*S,4),np.uint8)
 z[S-R:S+R,S-R:S+R]=smallpin(t)
 return z
base=whole(8379)
cold=whole(8396)
full=base[:,:,3].astype('f')/255.
rgb=base[:,:,:3].astype('f')
metal=ramp((rgb[:,:,0]-rgb[:,:,2]-7)/78)
# The four different directions and lengths come directly from the hand-engraved pin, in scene pixels.
glints=np.zeros_like(rr)
for i,d in enumerate(pts[::2]*(68/173)):
 n=np.linalg.norm(d);dx,dy=d/n
 a=xx*dx+yy*dy;b=xx*dy-yy*dx
 glints+=ramp(a/1.2)*(1-ramp(a/(n*.68)))*np.exp(-(b/(.67+.80*np.maximum(0,1-a/(n*.28))))**2)
def alive(f):
 # The centre is the last light to fail and first to return. Minor time-offsets between facets.
 delay=.91*ramp(rr/23)+.28*(xx*.6+yy*.8)/33
 down=ramp((f+delay-8380.85)/3.)
 up=ramp((f-delay-8384.3)/2.8)
 dip=down*(1.-up)
 return dip,up
def pulse(f):
 return q(f,8384.55,8387.4)*(1-q(f,8388.35,8391.45))
def finish_time(d):
 # Death midpoint for a 5x5 tile. Make the last third take longer than the first two.
 return np.interp(d,[0.,.112,.14,.20,.245,.315,.42,.55,.67,.82,1.],
     [8414,8409.98,8409.05,8407.40,8405.85,8403.25,8399.80,8396.62,8394.58,8392.75,8391.08])
die=np.full_like(rr,8392.)
for (ix,iy),d in cells.items():
 x=S+ix*5-2;y=S+iy*5-2
 die[y:y+5,x:x+5]=finish_time(float(d))
iscore=np.maximum(abs(xx),abs(yy))<=2
# Independently attenuate the last square without erasing its footprint early.
@lru_cache(80)
def alpha_pin(f):
 if f>=8414:return 0.*rr
 if f<=8390:return full
 width=1.08+.58*ramp((die-8397)/10)
 return full*(1-ramp((f-die+width)/(2*width)))
def surface(f):
 z=whole(8379+max(0,f-8389)*1.32)
 a=alpha_pin(f).copy()
 dip,up=alive(f)
 p=pulse(f)
 pane=z[:,:,:3].astype('f')
 # Diminishing enamel, still solid. Suppress the white nucleus last; no change in silhouette.
 asleep=cold[:,:,:3].astype('f')*np.float32([.59,.62,.69])+np.float32([7,4,14])
 asleep=(1.-np.exp(-rr[:,:,None]**2/12)*.43)*asleep
 c=pane*(1-dip[:,:,None])+asleep*dip[:,:,None]
 # A weak return along the actual facet ridges, just missing the farthest points.
 c+=up[:,:,None]*p*(.31*glints+.40*np.exp(-rr**2/29))[:,:,None]*np.float32([97,81,60])
 c-=(up*p*ramp((rr-11)/22))[:,:,None]*np.float32([32,32,27])
 # As the engraved material vanishes, the five-pixel structure becomes visible in its remnant.
 if f>=8397:
  for (ix,iy),d in cells.items():
   if d>.56 or ix==iy==0:continue
   x=S+ix*5-2;y=S+iy*5-2
   block=c[y:y+5,x:x+5]
   solid=full[y:y+5,x:x+5]>.55
   if solid.sum()<8:continue
   k=q(f,8397.,8405.)*.84
   block[:]=block*(1.-k)+np.mean(block[solid],axis=0)*k
  k=q(f,8401.5,8409)
  c[iscore]=c[iscore]*(1.-k)+np.array([145,77,216])*k
  # A violet grain holds, then tapers off at the exact clock change.
  a[iscore]=1-q(f,8409.,8414.)
 return np.dstack([write_rgb(c),write_rgb(255*a)])
def light(f,b,x,y):
 a=alpha_pin(f)
 region=b[y-S:y+S,x-S:x+S]
 # The muted flash is emitted inside the glass, with a fine falloff confined to its immediate edge.
 p=pulse(f)
 if p>0:
  core=(.70*np.exp(-rr**2/53)+glints*.78)*a
  ambient=blur(core,3.7)*.77+blur(core,9.2)*1.47
  outer=blur(core,15.8)*1.06
  region[:]=radiance(region,p*core*1.05,p*ambient*.91,p*outer*.87,(1.05,.63,.91),(1.12,.96,.91))
 if f<8390:return
 # There is no second pulse after detachment. Only surviving facets immediately adjacent to the loss emit.
 gone=alpha_pin(f-1)-a
 release=a-alpha_pin(f+1)
 cut=np.minimum(1.,.55*gone+.87*release+.26*(alpha_pin(f-2)-alpha_pin(f+2)))
 cut[iscore]=0.
 pale=q(f,8390,8393)*(1-q(f,8393,8397))
 hot=metal*a*.51*pale
 tail=blur(gone,.95)*.72+blur(alpha_pin(f-2)-alpha_pin(f-1),1.24)*.42
 sources=hot+cut+tail*.43
 factor=1.-.37*q(f,8397,8406)
 inner=(blur(sources,1.48)*1.03+blur(sources,3.6)*1.16)*factor
 outer=(blur(sources,8)*2.22+blur(sources,16)*2.21)*factor
 guard=1-.78*a*(1-np.minimum(1,cut+hot))
 guard[iscore]=.15
 k=q(f,8391,8399)
 g=1-q(f,8408,8413)
 region[:]=radiance(region,g*(1.98*cut+hot*1.49+tail*.36),inner*guard*g,outer*guard*g,
       (1.14-.17*k,.68-.275*k,.58+.83*k),(1.12-.18*k,.92-.1*k,.69+.47*k))


def chips(f,b,x,y):
 if not 8391<=f<=8410:return
 parts=[]
 for _,ix,iy,u,v,r0,r1,r2,r3,r4,r5 in DET:
  k=finish_time(cells[ix,iy])
  duration=min(8410.5-k,7+r1*3.8)
  phase=(f-k+.22)/duration
  if phase<=0 or phase>=1:continue
  a=phase**.92
  vx=ix*1.13+iy*1.24+6*(r4-.6);vy=-7-9*r1+iy*1.16-ix*.35
  z=(r3-.58)*70*phase
  dx=x+.5+ix*5+vx*a;dy=y+.5+iy*5+vy*a
  if dx>982:dx=982+(dx-982)*.29
  s=(1.-.84*phase)*(.78+r4*.21)
  opacity=(1.-ramp((phase-.12)/.82))*.79*ramp((phase+.04)/.19)
  dye=[.77,.48,1] if r3<.75 else [.97,.68,.54]
  parts.append([(dx-865)*(1-z/860),(dy-426)*(1-z/860),z,r1*6.28,phase*(1.7+2*r0),phase*(r5-.5)*4,u,v,5,5,s,opacity,*dye,1.,.18+.58*phase,.38,.60])
 if not parts:return
 p=np.array(parts);buf=np.zeros((432,432,5),np.float32)
 glass.draw(buf,smallpin(8390).astype('f')/255,p,np.argsort(p[:,2]),x-72,y-72,3)
 c=cv.resize(buf,(144,144),interpolation=cv.INTER_AREA)
 roi=b[y-72:y+72,x-72:x+72]
 hot=c[:,:,4]
 z=write_rgb(roi*(1-c[:,:,3:4])+c[:,:,:3]*255)
 roi[:]=radiance(z,hot*.35,blur(hot,1.55)*1.35,blur(hot,4)*2.2)
def render(f):
 x,y=markers[f];assert (x,y)==(958,337)
 b=read(f)
 residue(f,0,b)
 z=surface(f)
 alpha(b,z,x-S,y-S)
 light(f,b,x,y)
 chips(f,b,x,y)
 alpha(b,hair(f),985,294)
 rail(b,f)
 return b
def boards():
 a=I.new('RGB',(5*228,5*200))
 fs=(8379,8381,8382,8383,8384,8385,8386,8387,8388,8389,8390,8391,8392,8394,8396,8398,8400,8402,8404,8406,8408,8409,8410,8412,8413)
 for i,f in enumerate(fs):
  z=render(f)
  zz=z[290:390,906:1020]
  a.paste(I.fromarray(zz).resize((228,200),I.Resampling.NEAREST),(i%5*228,i//5*200))
 a.save(dest/'proof.png')
if __name__=='__main__':boards()
