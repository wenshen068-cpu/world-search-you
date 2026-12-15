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
 for name,m in [('tuft',strand),('body',~strand)]:
  layer=I.fromarray(np.uint8(np.dstack((rgb,a*m*255))))
  if name=='tuft':layer=layer.crop((294,5,435,119))
  layer.save(name+'.png')
if __name__=='__main__':split()
@lru_cache(1)
def portrait():return I.open('body.png').convert('RGBA').resize((390,390),L)
@lru_cache(128)
def deform(a,lag):
 # Parting (425,70), shoulder (310,50). Preserve the entire hooked end.
 z=np.asarray(I.open('tuft.png').convert('RGBa'))
 d=round(174-35*(a/31.8)-14*max(0,(a-31.8)/13.2))
 h=round(d*tan(radians(a)))
 y,x=np.indices((211,215),dtype='f')
 u=(195-x)/d
 s=.44+.47*min(1,a/31.8)
 sx=131-u*115
 sy=65-20*u+(y-168+h*u)/s
 sy-=np.clip((sy-56)/42,0,1)*lag*.33*np.clip(u*2,0,1)
 sy-=3*np.clip(1-abs(u)*8,0,1)
 part=cv.remap(z,sx,sy.astype("f"),cv.INTER_CUBIC,borderMode=cv.BORDER_CONSTANT)
 assert not (part[[0,-1],:,3].any() or part[:,[0,-1],3].any())
 return I.fromarray(part,'RGBa').convert('RGBA'),(-d,-h)
def crown(f,X,Y,a,lag):
 z,(dx,dy)=deform(a,lag)
 return z,(X+dx,Y+dy)
def retry_tuft():
 z=deform(31.8,0)[0]
 return z.crop(z.getbbox()).resize((98,73),L)
def comb(f,z,X,Y):
 # Each tooth descends to the envelope. The trailing edge clears the ears.
 alpha=np.asarray(z)[:,:,3]
 yy,xx=np.where(alpha>96)
 top=Y-168+yy.min()
 t=tick(f,3963) if f<3998 else f
 left=seq(t,3963,1290,3995,395,3998,371,4009,315,4021,139,4026,-364)
 j=seq(f,3995,115,3998,top-44,4021,top-44,4026,116)
 return left,j,46
