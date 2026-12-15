from pathlib import Path
import json,os,sys,subprocess as sp,hashlib
import numpy as np,cv2 as cv
from PIL import Image as I,ImageDraw,ImageFont
from functools import lru_cache
cv.setNumThreads(1)
d=Path(__file__).absolute().parent
qadir=d/'qa'
a22=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1/assembly_22'
assets=a22/'sources'
v=a22.parent
hub=Path(json.loads((assets/'import.json').read_bytes())['source'])
show=hub.parent
home=show.parent
rel=home/'WSY_IV_V_Motion_R3'; vii=home/'WSY_VII_Miniature_R1'
wind=Path('./inputs/WSY_VIII_Wind_R1')
os.environ['NUMBA_CACHE_DIR']=str(d/'cache')
os.environ['PYTHONDONTWRITEBYTECODE']='1'
ff=['ffmpeg','-v','error','-xerror','-nostdin','-threads','2','-filter_threads','1']
def native(n,l,h):
 start,stop,name=json.loads((assets/'import.json').read_bytes())['R5'][str(n)]
 assert start<=l<=h<=stop
 p=sp.Popen(ff+['-ss','%.10f'%((l-start)/30),'-i',str(assets/name),'-frames:v',str(h-l+1),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 for f in range(l,h+1):
  z=np.frombuffer(p.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3).copy()
  yield f,z
 assert not p.stdout.read(1) and p.wait()==0
def frame(n,f):return list(native(n,f,f))[0][1]
def checktile(z,tag):
 I.fromarray(z).save(qadir/(tag+'.png'),compress_level=2)
def renderpatch(fn,l,h,items,picks=()):
 to=d/(fn+'.mkv')
 assert not to.exists(),to
 tmp=d/(fn+'.partial.mkv')
 out=sp.Popen(ff+['-y','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-','-an','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-g','20','-threads','3',str(tmp)],stdin=sp.PIPE)
 seen=0
 try:
  for f,z in items:
   assert f==l+seen and z.dtype==np.uint8 and z.shape==(720,1280,3)
   if f in picks:checktile(z,'r'+str(f))
   out.stdin.write(z.tobytes())
   seen+=1
   if seen%40==0:print(fn,f,flush=True)
 finally:out.stdin.close();assert not out.wait()
 assert seen==h-l+1
 tmp.rename(to);print(to.name,seen,to.stat().st_size,flush=True)

