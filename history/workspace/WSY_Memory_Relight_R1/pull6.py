"""VI, memory 06. Isolated candidate with the R43 four-pose registration and a shared raster for the desk."""
import six as base
from engine import *
from render import encoder
import pull_scene as scene
from pull_field import Field
from scipy.interpolate import PchipInterpolator
import time
import export as ex
pu=base.pu;sk=pu.sk;ps=pu.ps
out=D/'06_Pullback_R2'
out.mkdir(exist_ok=True)
movie=out/'06_Pullback_RGB.mkv'
land=5459
native=pu.stagepin
nativepin=pu.jewel_stage
keys=np.array([[5382,774,149,1.58,-10.0],[5390,729,163,1.37,-7],[5396,692,180,1.22,-4.5],[5410,611,243,.978,-1.5],[5424,599,254,.838,-.45],[5434,606,273,.765,0],[5451,634,331,.533,0],[5459,640,346,84/173,0],[5470,640,346,84/173,0]])
path=PchipInterpolator(keys[:,0],keys[:,1:],axis=0)
def camera(f):
 if f>=land:return 640.,346.,84/173.,0.
 return tuple(map(float,path(f)))
def stage(f):
 if f>=5471:return native(f)
 x,y,s,a=camera(f)
 return x,y,173*s
def clean_portrait(f):
 return base.paper(f)
# Render the original facet about its real junction at subpixel precision. Use the physical inlay raster once seated.
from pin import SOURCE
chip=np.array(SOURCE.resize((146*3,173*3),I.Resampling.LANCZOS)).astype('f')
chip[:,:,3:]/=255.
chip[:,:,:3]*=chip[:,:,3:]
def jewel(z,f):
 if f>=land:
  if 5478<=f<5488:
   return base.draw_pin(z,f if f<=5483 else 5483 if f==5484 else f)
  return nativepin(z,f)
 x,y,s,a=camera(f)
 left=max(0,int(x-s*115-5));top=max(0,int(y-s*110-5))
 right=min(1280,int(x+s*110+5));bottom=min(720,int(y+s*131+5))
 mat=cv.getRotationMatrix2D((0,0),-a,s)
 mat[:,2]=np.array([(x-left)*3-.5,(y-top)*3-.5])-mat[:,:2]@np.array([86*3-.5,71*3-.5])
 t=cv.warpAffine(chip,mat,((right-left)*3,(bottom-top)*3),flags=cv.INTER_LINEAR)
 u=cv.resize(t,(right-left,bottom-top),interpolation=cv.INTER_AREA)
 roi=z[top:bottom,left:right]
 roi[:]=np.rint(roi*(1.-u[:,:,3:])+u[:,:,:3]).clip(0,255).astype('uint8')
 return z
def actor():
 tile=sk.Surface(2560,1440);ps.b=tile.getCanvas();ps.b.clear(0);ps.b.scale(2,2)
 x,y,s,a=camera(land);u,v=scene.PIV[3]
 with pu.tr(x,y,a,s):
  pu.pic(pu.art(4),-u+9,-v+12,alpha=.47,tint=pu.N)
  pu.pic(pu.art(4),-u+2,-v+1,alpha=.95,tint=pu.sun)
  pu.pic(pu.art(4),-u,-v)
 tex=tile.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
 tex=cv.resize(tex,(1280,720),interpolation=cv.INTER_AREA).astype('f')
 tex[:,:,:3]*=255./np.maximum(1,tex[:,:,3:])
 return write_rgb(tex)
pu.cam=camera;pu.stagepin=stage;pu.jewel_stage=jewel;pu.portrait=scene.portrait
def board(frames,cols,w,name):
 h=w*9//16
 b=I.new('RGB',(w*cols,h*math.ceil(len(frames)/cols)))
 for i,(f,a) in enumerate(frames.items()):
  z=I.fromarray(a).resize((w,h),I.Resampling.LANCZOS)
  p=ImageDraw.Draw(z);p.rectangle((0,h-16,42,h),'#231e33');p.text((4,h-15),str(f),'#ffffff')
  b.paste(z,(w*(i%cols),h*(i//cols)))
 b.save(out/name,quality=97,subsampling=0)
def rough():
 frames={f:pu.composite(f) for f in [5382,5387,5390,5394,5396,5405,5410,5420,5432,5446,5452,5455,5457,5459,5465]}
 board(frames,3,448,'camera.jpg')
 for f in (5396,5420,5459):I.fromarray(frames[f]).save(out/f'check{f}.png')
if __name__=='__main__' and 'test' in sys.argv:rough()

def open_shot():
 t=time.time()
 h=encoder(out/'01_F5382-5459.mkv')
 try:
  for f in range(5382,5460):
   z=pu.composite(f);h.stdin.write(z.tobytes())
   if f%15==0: print('opening',f,round(time.time()-t,1),flush=True)
 finally:
  h.stdin.close();assert h.wait()==0
if __name__=='__main__' and 'open' in sys.argv:open_shot()

# 64x36 -> 32x18 -> 16x9 -> 32x18 -> 64x36. All cells and all children are registered to (0,0).
def reduce_plate(im,n):
 return cv.resize(im.astype('f'),(1280//n,720//n),interpolation=cv.INTER_AREA)
def ink(c,step=6):
 return np.rint(np.clip(np.rint(c/step)*step,[20,23,37],[255,248,255])).astype('uint8')
def expand(c):
 n=720//len(c)
 return np.repeat(np.repeat(c,n,axis=0),n,axis=1)
def tile_up(c,n):
 return cv.resize(c,(1280//n,720//n),interpolation=cv.INTER_NEAREST).astype('f')
def mosaic():
 # A sample of the original K4 exposure supplies only a low-frequency printed impression.
 # No image of the actor can emerge from behind the returning desk.
 empty=clean_portrait(5470).astype('f')
 portrait=pu.render(scene.portrait,5470).astype('f')
 desk=pu.render(pu.leg,5509).astype('f')
 impression=empty*.36+portrait*.64
 # Do not reconstitute the already dissolved face in a finer grid. Transfer its printed tint,
 # with the face reduced to a coarse afterimage, into the surrounding chart.
 low=cv.GaussianBlur(portrait-empty,(0,0),25)
 smooth=empty+np.minimum(low,27.)*.74
 def blocks(n):
  k=reduce_plate(smooth if n<80 else .5*(smooth+impression),n)
  l=k.mean(2,keepdims=True)
  k=l+(k-l)*1.26+(l-83)*.22
  y,x=np.mgrid[0:720:n,0:1280:n]
  near=(np.abs(x+n*.5-640)<max(40,n*.66))&(np.abs(y+n*.5-346)<max(40,n*.69))
  k[near]=[55,33,83]
  return ink(k)
 cold={n:expand(blocks(n)) for n in (20,40)}
 # The shared sheet is computed once, before either branch. The outgoing and incoming stages
 # use the same immutable bytes, not two nearly matching renders or an approximate crossfade.
 common=blocks(80)
 lock=expand(common);lock.flags.writeable=False
 I.fromarray(common).save(out/'Shared_16x9.png')
 I.fromarray(lock).save(out/'Shared_1280x720.png')
 warm={}
 for first,n,t,sigma in [(5485,80,.18,41),(5488,80,.32,38),(5490,40,.54,33),(5496,20,.74,24),(5502,20,.88,16),(5506,20,.97,9)]:
  pal=tile_up(common,n)
  scene1=reduce_plate(cv.GaussianBlur(desk,(0,0),sigma),n)
  room=reduce_plate(desk,n)
  detail=room-scene1
  # Keep the initial furniture contours latent. Later subcells inherit the parent colour before taking on wood and floor detail.
  gain=0 if first<=5490 else (.09 if first==5496 else .21 if first==5502 else .50)
  c=(1-t)*pal+t*(scene1+detail*gain)
  y,x=np.mgrid[0:720:n,0:1280:n]
  near=(np.abs(x+n*.5-640)<max(40,n*.66))&(np.abs(y+n*.5-346)<max(40,n*.69))
  c[near]=np.array([55,33,83])*(1-.36*t)+room[near]*.36*t
  warm[first]=expand(ink(c,6))
 def grid(f):
  if f<5480:
   z=cold[20 if f<5476 else 40].copy()
   if f>=5476:z[307:386,694:698]=[166,106,247]
   return z
  if f<=5483:return lock.copy()
  if f==5484:return lock.copy()
  return warm[max(k for k in warm if k<=f)].copy()
 return grid
def shot2():
 t=time.time()
 tex=actor()
 # The target under the porcelain facets is the actual right bun. The hairline stays at the exposed edge.
 field=Field(6,tex,640,346,671,357,84)
 print('field',field.bbox,len(field.g),len(field.pick),flush=True)
 pu.gridcut=mosaic()
 overlay=pu.m_overlay
 # Strike the first word on the returning light, keeping the actual camera transfer byte identical including type.
 def caption(f):overlay(max(5484,f) if f==5483 else f)
 pu.m_overlay=caption
 out2=encoder(out/'02_F5460-5508.mkv')
 keep={}
 try:
  for f in range(5460,5509):
   if f<5478:
    plate=clean_portrait(f) if f<5471 else pu.gridcut(f)
    pil=I.fromarray(plate)
    field.apply(f,pil,tex,640,346,671,357)
    z=np.array(pil)
    if f<5471:
     area=base.transmission(f)
     z=write_rgb(plate*(1.-area)+z*area)
    z=pu.clean_rgb(jewel(z,f))
   else:
    z=pu.composite(f)
   if 5483<=f<=5484:
    I.fromarray(z).save(out/f'F{f}.png')
    if f==5483:hinge=z.copy()
    else:assert np.array_equal(z,hinge)
   if f in [5460,5463,5466,5469,5470,5471,5474,5476,5477,5478,5480,5483,5484,5485,5488,5490,5496,5502,5506,5508]:keep[f]=z
   out2.stdin.write(z.tobytes())
   if f%4==0:print('transfer',f,round(time.time()-t,1),flush=True)
 finally:
  out2.stdin.close();assert out2.wait()==0
 board(keep,4,352,'transfer.jpg')
if __name__=='__main__' and 'transfer' in sys.argv:shot2()

def labels():
 # Only the ten lettering exposures that could touch the right bun.
 enc=encoder(out/'insert_F5405-5414.mkv')
 try:
  for f in range(5405,5415):enc.stdin.write(pu.composite(f).tobytes())
 finally:enc.stdin.close();assert enc.wait()==0
if __name__=='__main__' and 'labels' in sys.argv:labels()
