"""Four print separations with a common 4x origin. The extended foreleg and the
full pose share identical pad pixels. No per-object camera or second small paw."""
from motion import *
from printwork import group,foreleg
SIZE=(3680,2080)
UNIT=476/1774
Z=1.48/UNIT
O=(1840,1120)
INK=(round(O[0]+4*114/Z),round(O[1]+4*55/Z))
def rgba():return I.new('RGBA',SIZE)
def contact(a,name):
 z,u,v=group(name)
 if name=='over':
  arr=np.array(z);arr[:,:,:3]=np.uint8([25,21,39]+arr[:,:,0:1]/255.*np.array([230,198,145]));z=I.fromarray(arr)
 a.alpha_composite(z.resize((round(z.width*4*UNIT),round(z.height*4*UNIT)),L),(round(O[0]+u*4*UNIT),round(O[1]+v*4*UNIT)))
@lru_cache(None)
def layer(name):
 a=rgba()
 if name=='wood':return I.open('wood.png').convert('RGBA')
 if name=='person':
  a.alpha_composite(I.open('dial0.png').convert('RGBA').resize((2204,1240),L),(1104,4))
  body=I.open(P/'art_fill_v4_1/repair_R1_3_43/0006_K1_RGBA.png').convert('RGBA')
  a.alpha_composite(body.resize((1708,1168),L),(1256,36))
 if name=='arms':a.alpha_composite(I.open('arms.png').convert('RGBA'),(1280,680))
 if name=='pad':
  src=foreleg();z=src.resize((round(350*4*UNIT),round(540*4*UNIT)),L)
  a.alpha_composite(z,(1840-round(99*4*UNIT),1120-z.height+1))
 if name=='ink':
  dot(a,*INK,4,N);dot(a,INK[0]+2,INK[1]-3,1,N)
 if name=='cat':
  contact(a,'sleeper')
  # A single pad inversion stencil, cropped behind the sleeping cat's chin.
  p=layer('pad');a.alpha_composite(p.crop((1740,982,2040,1124)),(1740,982))
  contact(a,'over')
 return a
@lru_cache(None)
def horizon():
 # Stage 1: only the engraved lip and surface are exposed. It is a region
 # of the same 4x print, not a rescaled prop at a second set of coordinates.
 a=layer('wood').copy()
 m=I.new('L',SIZE)
 poly(m,[(492,1004),(860,800),(3498,1008),(3504,1145),(3136,1352),(490,1136)],255)
 a.putalpha(I.fromarray(cv.min(np.asarray(m),np.asarray(a)[:,:,3])))
 return a
@lru_cache(None)
def master():
 a=I.new('RGBA',SIZE,PAPER)
 for name in ['person','wood','arms','cat','ink']:a.alpha_composite(layer(name))
 return a.convert('RGB')
@lru_cache(None)
def fit(name):
 a=layer(name)
 return a.resize((920,520),L)
def camera(f):
 if f<=5891:
  ax,ay,x,y=track(min(5890,f));return x,y,Z,ax,ay
 if f<5968:
  u=prog(f,5891,5910);v=prog(f,5928,5942)
  scale=Z*(3.06/Z)**u*(1.20/3.06)**v
  x=round(906-160*prog(f,5892,5908)+111*prog(f,5908,5920)-151*prog(f,5920,5936)-133*prog(f,5936,5948)+114*prog(f,5948,5959)-110*prog(f,5959,5967))
  y=round(213+126*u+101*v)
  return x,y,scale,x,y+5
 x=seq(f,5968,577,5972,577,5973,603,5975,662,5977,631,5980,640)
 return x,380,1.,572,380
def project(im,x,y,z):
 # OpenCV cubic interpolation over pre-multiplied RGBA, or over the full RGB plate.
 d=z/4.
 matrix=np.array([[d,0,x-O[0]*d],[0,d,y-O[1]*d]])
 return I.fromarray(cv.warpAffine(im,matrix,(1280,720),flags=cv.INTER_CUBIC,borderValue=(239,236,230,0) if im.shape[-1]==3 else (0,0,0,0)))
@lru_cache(None)
def raw(name):
 if name=='master':return np.asarray(master())
 im=horizon() if name=='lip' else layer(name)
 return np.asarray(im.convert('RGBa'))
def exposure(z):
 return I.fromarray(np.asarray(z),'RGBa').convert('RGBA')
def projected(f):
 x,y,z,ax,ay=camera(f)
 if f>=5947:return project(raw('master'),x,y,z),None
 page=I.new('RGB',(1280,720),PAPER)
 pad=exposure(project(raw('pad'),x,y,z))
 if f>5891:
  edge=exposure(project(raw('lip'),x,y,z))
  # Travelling engraved impression, parallel to the table's 4.5 degree edge.
  yy,xx=np.ogrid[:720,:1280]
  v=(yy-y-(xx-x)*tan(radians(4.5)))/z
  u=prog(f,5891,5910)
  front=45-123*u
  screen=np.clip((v-front)*.17+.5,0,1)
  keep=screen>.5+.40*np.sin(xx*1.45)*np.sin(yy*1.45)
  edge.putalpha(I.fromarray(np.uint8(keep*np.asarray(edge)[:,:,3])))
  put(page,edge,0,0)
 put(page,pad,0,0)
 put(page,exposure(project(raw('ink'),x,y,z)),0,0)
 mask=np.asarray(pad)[:,:,3]
 if f>=5929:
  # Open the remaining separations from the shared point of contact outwards.
  a=project(raw('master'),x,y,z)
  yy,xx=np.ogrid[:720,:1280]
  r=prog(f,5930,5947)**1.45
  q=np.sqrt(((xx-x)/z)**2+((yy-y)/z*1.5)**2)
  # The extended foreleg retracts into its printed root before the
  # upper end can enter the frame. The slot then opens into an iris.
  u=(xx-x)/z;v=(yy-y)/z
  channel=np.minimum(61-abs(u-18),v+174*prog(f,5929,5933))
  h=np.maximum(r*880-q,np.minimum(channel,-v-21))
  k=(h>np.sin(xx*.74)*np.cos(yy*.74)*min(14,4+20*r))
  page.paste(a,(0,0),I.fromarray(np.uint8(k)*255))
  mask=np.where(k,0,mask)
 return page,mask
def flat():
 a=master().resize((920,520),L)
 return a
if __name__=='__main__':
 master().save('master4x.png',compress_level=2)
 flat().save('print.png')
 for f in [5799,5890,5891,5893,5928,5931,5942,5944]:
  x,y,z,*_=camera(f)
  q,m=projected(f)
  print(f,x,y,z, q.getpixel((round(x+114*z/Z),round(y+55*z/Z))))

