"""python -B src/render.py 5594 6111"""
from press import *
import time
def scene(f):
 if f<=5809:
  from memory import first
  return first(f)
 from cuts import kiss,roller,eye
 if f<=5835:return kiss(f)
 if f<=5861:return roller(f)
 if f<=5889:return eye(f)
 from fold import turn,legs,drag
 if f<=5915:return turn(f)
 if f<=5941:return legs(f)
 if f<=5967:return drag(f)
 from crash import haul,run,release
 if f<=6017:return haul(f)
 if f<=6093:return run(f)
 return release(f)
def save(f):
 dst=ROOT/'work/rgb'/f'{f}.png'
 z=render(scene,f)
 assert z.shape==(720,1280,3) and z.std()>10
 cv.imencode('.png',z[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])[1].tofile(dst)
 return f
if __name__=='__main__':
 from multiprocessing import Pool
 (ROOT/'work/rgb').mkdir(exist_ok=True)
 t=time.time()
 with Pool(3) as pool:
  for i,f in enumerate(pool.imap(save,range(int(sys.argv[1]),int(sys.argv[2])+1))):
   if i%24==0:print(f,round(time.time()-t,1),flush=True)
 print('OK',f,flush=True)
