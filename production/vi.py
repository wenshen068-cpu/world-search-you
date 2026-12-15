"""Native 1080p artwork pass for VI (still compatible with a 720p assembly)."""
from wbase import *
import time
sys.path.insert(0,str(ROOT.parent/'WSY_VI_Pursuit_R3'))
import pursuit as g
from craft import vi_craft
from food import vi_food
from plant import vi_plant
sk=g.sk
for pkg in (vi_food,vi_plant,vi_craft):pkg.install(g)
from craft import violetstar
violetstar.install(g)
composite=g.composite
stock=g.ps.stock()
old_jewel=g.jewel_stage
nativegrain=cv.resize(stock,(1920,1080),interpolation=cv.INTER_CUBIC)
def render(draw,f,scale=None):
 # The first three insets are native drawings, sampled to a fresh 2x inset plate.
 if scale==1:return g.ps.render(draw,f,2)
 if f<5509:return g.ps.render(draw,f)
 sf=sk.Surface(3840,2160)
 g.ps.b=sf.getCanvas();g.ps.b.scale(3,3);g.ps.b.clear(g.rgb(g.P))
 draw(f)
 assert g.ps.b.getSaveCount()==1
 img=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
 rgb=cv.cvtColor(cv.resize(img,(1920,1080),interpolation=cv.INTER_AREA),cv.COLOR_RGBA2RGB)
 cv.add(rgb,nativegrain,dst=rgb,dtype=cv.CV_8U)
 cv.max(rgb,(20,25,40,0),dst=rgb)
 return g.clean_rgb(rgb)
def jewel_stage(z,f):
 if z.shape[1]==1280:return old_jewel(z,f)
 x,y,h=g.stagepin(f)
 x,y,h=round(x*1.5),round(y*1.5),round(h*1.5)
 t,r=g.jewel(h)
 left=max(0,x-r);right=min(1920,x+r);top=max(0,y-r);bottom=min(1080,y+r)
 if left<right and top<bottom:
  u=t[top-y+r:bottom-y+r,left-x+r:right-x+r]
  a=u[:,:,3:4].astype('f')/255
  b=z[top:bottom,left:right]
  b[:]=np.rint(b*(1-a)+u[:,:,:3]*a)
 return z
g.jewel_stage=jewel_stage
g.render=render
def make(f):
 if f<5509:raise AssertionError('Locked R5_06. Use shared_grid.py for the four reveal frames.')
 z=composite(f)
 if f<=5509:
  old=next(iter(decode(f,f)))
  if z.shape[0]==1080:z[1035:]=cv.resize(old,(1920,1080),interpolation=cv.INTER_CUBIC)[1035:]
  else:z[690:]=old[690:]
 return z
def check():
 out=[]
 for f in [5515,5545,5587,5605,5651,5669,5716,5755,5792]:
  z=make(f)
  I.fromarray(z).save(ROOT/f'qa/vi{f}.jpg',quality=96,subsampling=0)
  out.append(cv.resize(z,(512,288),interpolation=cv.INTER_AREA))
 I.fromarray(np.vstack([np.hstack(out[i:i+3])for i in [0,3,6]])).save(ROOT/'qa/VI.jpg',quality=94,subsampling=0)
def feed(a,b,patch=False):
 w,h=(1920,1080); assert a>=5509
 pipes=[]
 for sz,mul,folder in [('1280x720',1382400,'work'),('1920x1080',3110400,'native')]:
  if w==1280 and folder=='native':continue
  path=(ROOT/'qa'/'overlay' if patch else ROOT)/folder/f'vi_{a}_{b}.yuv';path.parent.mkdir(exist_ok=True,parents=True)
  cmd=ff(['-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',30,'-i','-','-vf','scale='+sz.replace('x',':')+':out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd','-threads',2,'-pix_fmt','yuv420p','-f','rawvideo',path.with_suffix('.part')])
  pipes.append((sp.Popen(cmd,stdin=sp.PIPE),path,mul))
 t=time.time()
 # Until F5509 the existing progress line is on the lower margin.
 for f in range(a,b+1):
  z=make(f)
  assert z.shape==(h,w,3)
  for p,_,_ in pipes:p.stdin.write(np.ascontiguousarray(z))
  if (f-a)%35==0:print('VI',f,round(time.time()-t,2),flush=True)
 for p,path,mul in pipes:
  p.stdin.close();assert p.wait()==0
  assert path.with_suffix('.part').stat().st_size==mul*(b-a+1)
  path.with_suffix('.part').replace(path)

def patch(a,b):
 feed(a,b,True)
 for folder,mul in [('work',1382400),('native',3110400)]:
  src=ROOT/'qa'/'overlay'/folder/f'vi_{a}_{b}.yuv'
  a0=ROOT/folder/'vi_5509_5809.yuv'
  assert a0.stat().st_size==301*mul
  with a0.open('r+b') as out,src.open('rb') as inc:
   out.seek((a-5509)*mul)
   import shutil
   shutil.copyfileobj(inc,out,4*mul)
  print('patch',folder,a,b,flush=True)
if __name__=='__main__':
 if 'check' in sys.argv:check()
 if 'plate' in sys.argv:
  # Use the exact same furniture in the terminal colour grid and in the live plate.
  I.fromarray(g.ps.render(g.leg,5509,2)).save(ROOT/'qa/newTable.png')
 if 'desk' in sys.argv:patch(5509,5534)
 if 'panes' in sys.argv:patch(5594,5681)
 if 'full' in sys.argv:feed(5509,5809)
