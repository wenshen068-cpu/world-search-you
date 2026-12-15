"""IX 09. Light released from an eroding cell. Time is in original film frames."""
from shot import *
from extract_09 import X,Y,W,H,dst
def blur(m,s):
 h,w=m.shape
 k=1 if s<3.5 else (2 if s<7 else 4 if s<16 else 8)
 a=m if k==1 else cv.resize(m,(w//k,h//k),interpolation=cv.INTER_AREA)
 b=cv.GaussianBlur(a,(0,0),s/k,borderType=cv.BORDER_CONSTANT)
 return b if k==1 else cv.resize(b,(w,h),interpolation=cv.INTER_LINEAR)
def write_rgb(z):return np.uint8(np.clip(z+.5,0,255))
def radiance(z,white,near,haze,co=(1,.49,1.28),core=(1,.895,1.1)):
 # Three scales sourced entirely from the matter being lost. Exponential shoulder
 # preserves texture in the unexposed paper while keeping the breaking seam hot.
 src=z.astype('f')/255
 tone=np.float32(co)
 pulse=white[:,:,None]*np.float32(core)
 light=near[:,:,None]*tone + haze[:,:,None]*np.float32([.95,.59,1.19])
 lift=1.-(1.-src)*np.exp(-pulse-light)
 lift+=np.minimum(.06, (light+.8*pulse)*.077)
 return write_rgb(lift*255)
dd=cv.getStructuringElement(cv.MORPH_CROSS,(3,3))
def edge(ms,r=1):
 return ms-cv.erode(ms,dd,iterations=r)
@lru_cache(9)
def fire(f):
 zero=np.zeros((H,W),np.float32)
 if not 8360<=f<=8378:return zero,zero,zero,zero,zero
 with np.load(dst/f'pass_{f}.npz') as d:
  a=d['mask'];lit=(a>0).astype('f');rest=d['static'].astype('f')
  idd=a.astype('i')-1
  xx,yy=d['xx'],d['yy']
  p=d['p'];u=d['u'];v0=d['v']
  # Only moving matter adjacent to the still illustration can light that drawing.
  jointA=edge(rest,2)*cv.dilate(lit,dd,iterations=3)
  jointB=edge(lit,1)*cv.dilate(rest,dd,iterations=3)
  touch=blur(rest,5)
  knear=ramp((touch-.015)/.25)
  # Broader lobes are coherent sections of the shear, keyed to native cell coordinates.
  weight=(.80+.15*np.sin(xx*.064+yy*.038)+.12*np.sin(yy*.092-xx*.033)+.07*(v0-.5))
  gain=q(f,8359,8362)
  seam=(jointA*.94+jointB*.50)*weight[idd]*gain
  seam+=lit*knear*.25*gain
  seam=.75*seam+.25*blur(seam,1.2)
  # Continue the emission down the contracting outer edge as the cells pull apart.
  shade=blur(lit+rest,13)
  front=1-ramp((shade-.14)/.45)
  part=front*lit
  contour=part*(.38+.62*edge(lit,2))*weight[idd]*gain*(.24+.90*q(f,8361,8369))
  # Very few tile cores bleach on their own. Their highlights stay attached to
  # a physical cell index and die on the same frame as that cell.
  spark=ramp((u-.915)/.070)*ramp((p-.035)/.20)*(1-ramp((p-.78)/.22))
  terminal=ramp((p-.40)/.59)**1.55
  spark=lit*(spark[idd]*1.06+terminal[idd]*(.29+.25*v0[idd]))
  # The last overlap at the bun is the same light carried by the remaining ink.
  end=lit*(.085*q(f,8360,8365)+.10*q(f,8367,8374)+.21*q(f,8374,8378))
  ink=lit+rest
  return seam,contour,spark,end,ink
@lru_cache(9)
def remnant(f):
 seam,rim,spark,end,ink=fire(f)
 return blur(.89*seam+rim+.41*spark+end*.5,8)
def fading(f,b):
 if f<8360 or f>8384:return
 region=b[Y:,X:]
 seam,rim,spark,end,ink=fire(f)
 src=seam+rim+spark+end
 trail=sum(remnant(f-m)*k for m,k in [(1,1.25),(2,1.),(3,.70),(4,.45),(5,.20),(6,.06)])
 # Retain soft light where there used to be a fragment, never redraw a second silhouette.
 after=trail*(1-.93*ink)*(.89-.16*q(f,8368,8374))
 soft=blur(src,3.3)*.72+blur(src,10.5)*.74
 wide=blur(src,26)*.82+blur(after,18)*.92
 shoulder=soft*(.96-.38*(ink>0)*(src<.012))
 k=q(f,8369,8375)
 shoulder*=1.-.35*k
 wide*=1.-.31*k
 direct=1.77*seam+1.66*rim+2.13*spark+1.09*end
 region[:]=radiance(region,direct*(1-.22*k),shoulder+after*.63,wide)
S=96
@lru_cache(64)
def star(f):
 z=pin(f)
 a=np.zeros((2*S,2*S,4),np.uint8)
 if z is not None:a[S-R:S+R,S-R:S+R]=z
 return a
def star_alpha(f):
 return star(f)[:,:,3].astype('f')/255
@lru_cache(56)
def pinloss(f):
 a=star_alpha(f);lost0=star_alpha(min(f+1,8405));lost1=star_alpha(min(f+2,8405))
 warm=q(f,8381,8386)*(1-q(f,8386,8391))
 # The gold rim burns off before the facets do. The actual brass is isolated
 # from the intact pin instead of drawing a stroke around its silhouette.
 rgb=star(8379)[:,:,:3].astype('f')
 brass=ramp((rgb[:,:,0]-rgb[:,:,2]-5)/85)*a
 gold=(.38*edge(a,1)+.62*brass)*warm
 # Live cells immediately behind the break, and their final instant before loss.
 retreat=a*np.maximum(0,cv.dilate(1-a,dd,iterations=2)-cv.dilate(1-star_alpha(f-2),dd,iterations=2))
 gone=np.maximum(0,a-lost0)
 now=np.maximum(0,a-lost1)
 loss=np.minimum(1,(gone*.61+now*.42+retreat*.5))
 rim=edge(a,1)
 light=gold+loss*(.60+.47*rim)
 # Expose only vanishing parts of the pin. A small after-image will persist separately.
 return gold,light-gold
def gleam(f,b,cx,cy):
 if not 8382<=f<=8413:return
 region=b[cy-S:cy+S,cx-S:cx+S]
 a=star_alpha(f)
 gold,cut=pinloss(f)
 # The centre is the only surviving cell. It takes a little of the light of its
 # neighbours then returns to the violet of the base jet before the clock stops.
 core=np.zeros_like(gold)
 core[S-2:S+3,S-2:S+3]=q(f,8400,8405)*(1-q(f,8405,8412))
 light=gold+.96*cut+.92*core
 # Modest persistence from coordinates of the exact missing cells, no expanding ring.
 residue=np.zeros_like(light)
 for k,w in ((1,.84),(2,.47),(3,.24),(4,.09)):
  g,c=pinloss(f-k);residue+=w*(c+g*.32)
 residue*=1-a
 energy=light+.85*residue
 inner=blur(energy,1.45)*.98+blur(energy,3.75)*1.33
 outer=blur(energy,8.)*2.42+blur(energy,16)*2.66
 guard=1-.80*a*(1-np.minimum(1,cut+gold))
 guard[S-2:S+3,S-2:S+3]=.10
 inner*=1.-.27*q(f,8392,8399)
 outer*=1.-.16*q(f,8395,8400)
 t=q(f,8386,8394)
 tone=(1.19-.20*t,.74-.33*t,.33+1.14*t)
 corecol=(1.13-.20*t,.89-.06*t,.52+.66*t)
 region[:]=radiance(region,1.63*gold+2.0*cut+.53*core+.68*residue,inner*guard,outer*guard,tone,corecol)
def emission(f):
 if f<8360 or f>=8414:return shot(f,False)
 b=read(f)
 cx,cy=markers[f]
 fading(f,b)
 s=pin(f)
 if s is not None:alpha(b,s,cx-R,cy-R)
 gleam(f,b,cx,cy)
 lock=hair(f)
 if lock is not None:
  if f<8379:
   lock=lock.copy();lock[coverage(f),3]=0
  alpha(b,lock,985,294)
 rail(b,f)
 return b
def view():
 c=I.new('RGB',(4*343,3*267))
 for i,f in enumerate([8360,8361,8362,8364,8366,8367,8368,8369,8371,8374,8377,8378]):
  a=emission(f)
  c.paste(I.fromarray(a[186:,540:1226]).resize((343,267),I.Resampling.LANCZOS),(343*(i%4),267*(i//4)))
  if f in (8364,8369,8374):save(dst/f'check{f}.png',a)
 c.save(dst/'Body.png')
 c=I.new('RGB',(5*234,4*216))
 for i,f in enumerate([8378,8379,8381,8382,8384,8385,8387,8389,8391,8393,8395,8397,8399,8401,8403,8404,8405,8408,8413,8414]):
  a=emission(f)
  c.paste(I.fromarray(a[284:392,920:1037]).resize((234,216),I.Resampling.NEAREST),(234*(i%5),216*(i//5)))
 c.save(dst/'Point.png')
if __name__=='__main__':view()
