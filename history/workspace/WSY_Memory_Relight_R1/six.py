from engine import *
from render import encoder,part
import time
sys.path.insert(0,str(home/'WSY_VI_Pursuit_R3'))
import pursuit as pu
sk=pu.sk
ps=pu.ps
# The changing block size and entrance of the physical foot stay frame locked.
ranges[6]=(5382,5392,5460,5478,5534)
start=5460
def actor(f):
 tile=sk.Surface(2560,1440);ps.b=tile.getCanvas();ps.b.clear(0);ps.b.scale(2,2)
 x,y,k,angle=pu.cam(f)
 with pu.tr(x,y,angle,k):
  pu.pic(pu.art(4),-619+9,-485+12,alpha=.47,tint=pu.N)
  pu.pic(pu.art(4),-619+2,-485+1,alpha=.95,tint=pu.sun)
  pu.pic(pu.art(4),-619,-485)
 a=tile.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
 a=cv.resize(a,(1280,720),interpolation=cv.INTER_AREA).astype('f')
 a[:,:,:3]*=255./np.maximum(1,a[:,:,3:])
 return write_rgb(a)
def paper(f,solid=None):
 old=pu.pic
 def hide(im,*a,**kw):
  if im is pu.art(4):
   if solid is not None:ps.b.clear(solid)
   return
  old(im,*a,**kw)
 try:
  pu.pic=hide
  z=pu.render(pu.portrait,f)
 finally:pu.pic=old
 return z
def transmission(f):
 w=paper(f,sk.ColorWHITE);b=paper(f,sk.ColorBLACK)
 return np.clip((w.astype('f')-b[:,:,:])/np.float32([235,230,215]),0.,1.).mean(axis=2)[:,:,None]
def draw_pin(z,f):
 # Match the current pin at entry and return it untouched to the material prop on the leg.
 if f<=5477 or f>=5488:return oldstage(z,f)
 u=signal(6,f)
 a=oldstage(z.copy(),f)
 mount(z,640,346,84,0,False,u)
 w=q(f,5477,5479)*(1-q(f,5485,5488))
 return write_rgb((1-w)*a.astype('f')+w*z.astype('f'))
oldstage=pu.jewel_stage
def pin(f,z):
 x,y,h=pu.stagepin(f)
 return pu.clean_rgb(pu.jewel_stage(z,f))
def build():
 t=time.time()
 bare=paper(5470)
 orig_grid=pu.mats
 def back(n):
  g,l=orig_grid(n)
  if n not in (16,32,64):return g,l
  return cv.resize(bare,(g.shape[1],g.shape[0]),interpolation=cv.INTER_AREA).astype('f'),l
 field=Field(6,actor(5463),640,346,696,346,85)
 print('6',len(field.g),field.bbox,flush=True)
 out=encoder(part/'06.mkv')
 board=I.new('RGB',(4*320,4*180));chosen=[5459,5462,5465,5468,5469,5470,5471,5472,5474,5476,5478,5480,5483,5484,5497,5509]
 try:
  for f,z in readseg(clip(6),5382,5534):
   if start<=f<5478:
    x,y,h=pu.stagepin(f)
    if f<=5470:
     original=paper(f)
     area=transmission(f)
     z=original.copy()
    else:
     try:
      pu.mats=back
      z=pu.gridcut(f)
     finally:pu.mats=orig_grid
    b=I.fromarray(z)
    field.apply(f,b,actor(min(5470,f)),x,y,696,346)
    z=np.array(b)
    if f<=5470:
     z=write_rgb(original*(1-area)+z*area)
    z=pin(f,z)
   elif 5478<=f<5488:
    try:
     if f<=5483:pu.mats=back
     pu.jewel_stage=draw_pin
     z=pu.composite(f)
    finally:
     pu.mats=orig_grid
     pu.jewel_stage=oldstage
   out.stdin.write(z.tobytes())
   if f in chosen:
    j=chosen.index(f);im=I.fromarray(z)
    board.paste(im.resize((320,180),I.Resampling.LANCZOS),(320*(j%4),180*(j//4)))
    if f in [5467,5469,5472,5483]:im.save(part/f'{f}.png')
   if f%15==0: print(f,round(time.time()-t,1),flush=True)
 finally:
  out.stdin.close();assert out.wait()==0
 board.save(D/'six.jpg',quality=97)
 (part/'06.json').write_text(json.dumps({'cells':len(field.g),'first':start,'clean':5478,'travel':field.pick.tolist()}))
if __name__=='__main__':build()

