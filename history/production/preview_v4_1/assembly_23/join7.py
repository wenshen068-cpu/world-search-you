from core23 import *
sys.path.insert(0,str(vii))
import register5 as r,duo5 as duo
im=I.open(qadir/'instrument.png').convert('RGB')
asset=r.bitmap(im)
duo.last7=lambda:asset
def gen():
 yield 6635,np.array(im)
 for f in range(6636,6646):
  z=r.version5(f)
  # The emitter survives the shot change at the R5 location.
  if f<=6639:
   y,x=np.ogrid[350:418,366:431]
   w=np.clip((29-np.hypot(x-399,y-384))/6,0,1)[:,:,None]
   z=z.copy();sub=z[350:418,366:431]
   sub[:]=np.rint(sub*(1-w)+np.asarray(im)[350:418,366:431]*w)
  yield f,z
renderpatch('VII_relay',6635,6645,gen(),[6635,6640,6645])

