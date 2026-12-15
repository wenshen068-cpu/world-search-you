from base import *
import hashlib
raw=D.parent/'86/try4/raw.png'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='0a5605f37ca7c3206d8013da709e8f0a672c2dd4f1f9066d7b1fc7a056edd84f'
def split():
 rgb=np.asarray(I.open(raw).convert('RGB')).astype('f')
 # White matte, including the enclosed spaces between curls.
 a=np.clip((250-rgb.min(2))/49,0,1)
 rgb=np.clip(255+(rgb-255)/np.maximum(a[:,:,None],.01),0,255)
 yy,xx=np.indices(a.shape)
 strand=np.zeros_like(a,'uint8')
 cv.fillPoly(strand,[np.int32([[290,5],[429,5],[429,69],[422,69],[409,51],[386,35],[346,35],[346,115],[290,115]])],1)
 strand=strand.astype(bool)
 assert not strand[55,360]
 rgb[a==0]=0
 I.fromarray(np.uint8(np.dstack((rgb,a*255)))).resize((390,390),L).save('rest.png')
 for name,m in [('tuft',strand),('body',~strand)]:
  layer=I.fromarray(np.uint8(np.dstack((rgb,a*m*255))))
  if name=='tuft':layer=layer.crop((294,5,435,119))
  layer.save(name+'.png')
if __name__=='__main__':split()
@lru_cache(1)
def portrait():return I.open('body.png').convert('RGBA').resize((390,390),L)
@lru_cache(1)
def rest():return I.open('rest.png').convert('RGBA')
@lru_cache(1)
def source():
 z=I.new('RGBA',(1024,1024))
 z.paste(I.open('tuft.png'),(294,5))
 return z
@lru_cache(128)
def deform(a,lag):
 # Only articulated frames use remapping. The equilibrium pose uses the untouched source.
 z=source()
 if a!=31.8:
  t=max(0,1-a/31.8)
  rot=radians(max(0,a-31.8))
  c,s=cos(rot),sin(rot)
  yy,xx=np.indices((176,200),dtype='f')
  u=xx+260-425
  v=yy-28-70
  sx=425+c*u+s*v
  sy=70+(-s*u+c*v)/(1-.73*t)
  sy-=np.clip((sy-65)/38,0,1)*np.clip((425-sx)/80,0,1)*lag*.53
  patch=cv.remap(np.asarray(z.convert('RGBa')),sx.astype('f'),sy.astype('f'),cv.INTER_CUBIC)
  assert not (patch[[0,-1],:,3].any() or patch[:,[0,-1],3].any())
  z=I.new('RGBA',(1024,1024))
  z.paste(I.fromarray(patch,'RGBa').convert('RGBA'),(260,-28))
 part=z.resize((390,390),L)
 alpha=np.asarray(part)[:,:,3]
 # Track the load-bearing left shoulder in the resampled strand.
 rx,ry=310-425,50-70
 u=radians(max(0,a-31.8))
 sy=round((70+(rx*sin(u)+ry*cos(u))*(1-.73*max(0,1-a/31.8)))*390/1024)
 sx=round((425+rx*cos(u)-ry*sin(u))*390/1024)
 yy,xx=np.where(alpha>115)
 i=np.argmin((xx-sx)**2+(yy-sy)**2)
 return part,(int(xx[i])-162,int(yy[i])-27)
def crown(f,X,Y,a,lag):
 z,(dx,dy)=deform(a,lag)
 return z,(X+dx,Y+dy)
def retry_tuft():
 z=source()
 # Uniform print scale, no independent width/height constraints.
 return z.resize((768,768),L).crop((224,7,323,85))
def comb(f,z,X,Y):
 # Follow a single long sprung tooth while keeping the remaining teeth clear of the ears.
 alpha=np.asarray(z)[:,:,3]
 t=tick(f,3963) if f<3998 else f
 probe=seq(t,3963,1612,3995,510,3998,492,4009,477,4021,468,4026,-21)
 v=probe-(X-162)
 if 3998<=f<=4021:
  top=int(np.where(alpha[:,v]>80)[0][0])+Y-27
  j=top-60
 else:j=seq(f,3995,146,3998,164,4021,183,4026,128)
 return probe-323,j,62
