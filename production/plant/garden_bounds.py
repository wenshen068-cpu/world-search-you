import gardenpass as g
from time import perf_counter
import numpy as np
for f in [3292,3299,3301,3314,3436,3498,3544,3589,3598,3599,3638,3644,3649,3650,3703,3708,7015,7017,7021,7420,7421,7449,7450,7451,7452,7453,7454]:
  t=perf_counter()
  base=np.full((720,1280,3),32,dtype='uint8')
  z=g.apply(f,base)
  diff=g.cv.absdiff(z,np.full_like(z,32))
  coords=g.cv.boundingRect(g.cv.cvtColor(diff,g.cv.COLOR_RGB2GRAY))
  print(f,coords,round(perf_counter()-t,3),flush=True)
