"""R3 chrome, live viewport and exposure masks. The actor stays in the R5 scene."""
from core23 import *
sys.path.insert(0,str(rel))
import boards as b,style as s,recovery as rec,run
from PIL import ImageFilter
def shell(f):
 rec.pic(s.bg())
 rec.panel(48,52,1184,577,'QUERY  /  ARCHIVE',rec.chalk,rec.blue)
 for y in [111,589]:
  for i in range(8):
   rec.ln([(x,y+6*rec.sin(x*.039+i*.45)+4*rec.cos(x*.062+i*.34)) for x in range(92,1190,3)],rec.a(rec.blue,.5),.7)
 for x in (86,1194):
  rec.foilbar(x-6,146,12,408)
  for y in [146,554]:s.screw(x,y,8)
 s.strip(f,20,False)
 rec.box(358,677,639,39,rec.ink0)
 rec.tx('[ SEARCH_OS ]',473,696,15,rec.sea)
def iv():
 ref=frame(4,3702)
 # Remove just the outgoing pin from the unbroken tiled paper. Read the R3 gleam through it.
 ref[160:272,710:815]=ref[160:272,550:655]
 for f in range(3703,3709):
  bg=b.render(lambda f:s.scene(5,f,run.draw),f,scale=1)
  gleam=bg[233:277,737:779].copy()
  bg[76:633,62:1218]=ref[76:633,62:1218]
  # Let the loose petal fold toward the first palm leaf without disturbing the pot.
  u=smooth((f-3703)/6)
  if u>0:
   petal=ref[499:537,523:594]
   matte=np.clip((197.-petal[:,:,1].astype('f'))/26.,0.,1.)
   bg[499:537,523:594]=ref[499:537,843:914]
   M=cv.getRotationMatrix2D((36,19),8*u,1+.08*u)
   M[:,2]+=[20+2*u,12+30*u]
   moved=cv.warpAffine(petal,M,(116,96),flags=cv.INTER_CUBIC)
   mask=cv.warpAffine(matte,M,(116,96))[:,:,None]
   dest=bg[487:583,503:619]
   dest[:]=np.rint(dest+(moved.astype('f')-dest)*mask)
  # Scale and remount the remaining warm highlight about the actual star centre.
  u=(f-3703)/6;center=(765,208)
  scale=(1.37-.86*u)
  patch=cv.resize(gleam,None,fx=scale,fy=scale,interpolation=cv.INTER_CUBIC)
  a=np.clip((patch[:,:,0].astype('f')-patch[:,:,2]-18.)/42,0,1)
  h,w=a.shape;x=center[0]-w//2;y=center[1]-h//2
  old=bg[y:y+h,x:x+w]
  old[:]=np.rint(old+(patch.astype('f')-old)*a[:,:,None])
  yield f,bg
def smooth(t):
 t=np.clip(t,0.,1.);return t*t*(3-2*t)
def window():
 entry=np.load(d/'cache/open5.npy',mmap_mode='r')
 rail=np.load(d/'cache/rail5.npy',mmap_mode='r')
 phrase=I.open(d/'cache/phrase.png').convert('RGBA').crop((132,154,360,219))
 for f,orig in native(5,5198,5275):
  idx=f-5198
  bg=b.render(shell,f,scale=1)
  # The unsliced native cel stays behind the moving steel query aperture.
  art=entry[idx] if f<5211 else orig
  sheet=cv.resize(art[47:636,84:1197],(990,524),interpolation=cv.INTER_LANCZOS4)
  if f>=5265:
   # Bring the star back to the original R3 pivot before the cut to INPUT.
   zoom=smooth((f-5264)/11.)
   sx=(990/1113)*(1-zoom)+zoom;sy=(524/589)*(1-zoom)+zoom
   M=np.float32([[sx,0,495-639.999*sx],[0,sy,-47*(524/589)*(1-zoom)-94*zoom]])
   sheet=cv.warpAffine(art,M,(990,524),flags=cv.INTER_LANCZOS4)
  a=smooth((f-5197)/14.)
  x=round(192-47*a);l=1280-x;y=round(352-258*a);h=round(459+159*a)
  bg[y:h,x:l]=sheet[y-94:h-94,x-145:l-145]
  cv.rectangle(bg,(x-8,y-8),(l+7,h+7),(29,30,50),2,cv.LINE_AA)
  cv.rectangle(bg,(x-4,y-4),(l+3,h+3),(215,214,207),6,cv.LINE_AA)
  cv.rectangle(bg,(x-1,y-1),(l,h),(52,68,94),2,cv.LINE_AA)
  if f<5211:
   # The old title and the playback title share one moving baseline.
   u=smooth((f-5198)/12.)
   im=I.fromarray(bg)
   label=phrase.resize((round(203+46*(1-u)),round(58+13*(1-u))),I.Resampling.LANCZOS)
   px,py=round(188-33*(1-u)),round(189-42*(1-u))
   rect=ImageDraw.Draw(im)
   rect.rectangle((round(139+64*u),round(153+41*u),round(419-40*u),round(214+20*u)),fill=(26,28,49))
   im.paste(label,(px,py),label)
   bg=np.array(im)
  ink,T=rail[idx];base=bg[649:676]
  base[:]=np.clip(np.rint(ink+T.astype('f')*base/255),0,255)
  yield f,bg
if __name__=='__main__':
 if 'bake' in sys.argv:
  renderpatch('IV_sill',3703,3708,iv(),[3703,3708])
  renderpatch('V_window',5198,5275,window(),[5198,5201,5206,5211,5240,5261,5275])
 else:
  checktile(next(iv())[1],'iv')
  for f,z in window():
   if f in [5198,5201,5206,5210,5211,5240,5275]:checktile(z,'t'+str(f))

