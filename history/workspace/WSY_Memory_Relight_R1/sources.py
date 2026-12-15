from pathlib import Path
import numpy as np, cv2 as cv, os,sys, json,subprocess as sp, importlib.util as ilu
from PIL import Image as I,ImageDraw
from functools import lru_cache
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
home=D.parent
V=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1'
starhome=home/'Argon_09_Farewell_R1'
sys.path[:0]=[str(starhome),str(home/'WSY_VII_Miniature_R1/lib')]
orig=V/'A21_memory';r2=V/'A21_memory_R2';r3=V/'A21_memory_R3';clock=V/'A21_memory_time'
wear=V/'A21_star_wear'
scene={1:r2/'card',2:r2/'dish',3:r3/'dish',4:r3/'sill',5:r2/'sill',7:orig/'late',8:r3/'late'}
iv=home/'WSY_IV_V_Motion_R3/WSY_IV-V_LOVE_R3.mp4'
vi=home/'WSY_VI_OldSelf_Join_R3_1/media/VI_R3_1_F5321-6220_RGB_PCM.mkv'
vii=home/'WSY_VII_Miniature_R1/R5/VII_R5_F6221-7012.mp4'
ix=starhome/'Prism/Star/09_Star_RGB.mkv'
main=orig/'A21_I-IX_F0000-8856.mp4'
song=V/'91/song.mp3'
os.environ.pop("A21_LOG",None)
# first, first fully drawn, first launch, first clean frame, final exposure (inclusive)
ranges={1:(555,564,613,625,634),2:(1856,1865,1917,1930,1939),3:(3021,3032,3090,3103,3112),4:(3599,3610,3680,3693,3702),5:(5198,5209,5254,5266,5275),6:(5382,5392,5455,5471,5509),7:(6500,6514,6604,6619,6634),8:(7727,7759,7795,7810,7831),9:(8273,8285,8349,8379,8426)}
def getscene(n):
 sys.path[:0]=[str(orig),str(r2)]
 k=ilu.spec_from_file_location('draw'+str(n),scene[n]/'scene.py')
 m=ilu.module_from_spec(k);k.loader.exec_module(m)
 return m
def clip(n):
 return (vi,5321) if n==6 else (ix,8273) if n==9 else (clock/'parts'/f'{n:02}.mkv',ranges[n][0])
def context(n):
 return (iv,3292) if n in (4,5) else (vii,6221) if n==7 else (vi,5321) if n==6 else (main,0)
def readseg(src,first,last):
 path,offset=src;cap=cv.VideoCapture(str(path)); assert cap.isOpened(),path
 if path.suffix=='.mkv':
  for _ in range(first-offset):assert cap.grab()
 else:cap.set(1,first-offset)
 assert abs(cap.get(1)-(first-offset))<.1,(path,cap.get(1))
 for f in range(first,last+1):
  ok,a=cap.read();assert ok,(f,path)
  yield f,cv.cvtColor(a,cv.COLOR_BGR2RGB)
 cap.release()
def board():
 b=I.new('RGB',(5*292,8*165),'#312942')
 for n in range(1,9):
  _,_,a,c,d=ranges[n]
  fs=(a-5,a+6,c,d,d+1) if n!=6 else (5450,5464,5472,5481,5509)
  for i,f in enumerate(fs):
   im=next(readseg(clip(n) if f<=d else context(n),f,f))[1]
   z=I.fromarray(im).resize((292,164),I.Resampling.LANCZOS);p=ImageDraw.Draw(z);p.rectangle((0,144,43,164),'#292238');p.text((4,146),str(f),'white')
   b.paste(z,(i*292,(n-1)*165))
 b.save(D/'incoming.jpg',quality=96)
if __name__=='__main__':board()

