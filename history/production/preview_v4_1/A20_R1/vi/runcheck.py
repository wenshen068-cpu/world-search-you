from pathlib import Path
import sys,time,json
sys.path.append('..')
import scene as s
import numpy as np, cv2 as cv
t0=time.time()
s8={}
for f in range(5321,6221):
 try:
  b=s.render(f,None)
  assert b.mode=='RGB' and b.size==(1280,720)
  if f%100==0: print(f,round(time.time()-t0,2),flush=True)
  sample=cv.resize(np.asarray(b),(320,180),interpolation=cv.INTER_AREA)
  s8[f]={'mean':round(float(np.mean(sample)),3),'delta':round(float(np.mean(cv.absdiff(sample,last))),3) if f!=5321 else 0.}
  last=sample
 except:
  print('error at',f);raise
Path('tech.json').write_text(json.dumps(s8))
print('elapsed',time.time()-t0)
