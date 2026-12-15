"""IX single exposure test. Imports run with -B. No writing to shared sources."""
from pathlib import Path
import sys,os,subprocess as sp,json,importlib.util as il
import numpy as np
from PIL import Image as I,ImageDraw
import cv2 as cv
out=Path(__file__).resolve().parent
project=Path.home()/'Documents/MV/world. search (you);'
v=project/'production/preview_v4_1'
scene=v/'A21_09_quiet'
first,last=8273,8426
os.environ.pop('A21_LOG',None)
sys.path[:0]=[str(scene),str(out.parent/'WSY_VII_Miniature_R1/lib')]
markers={r['f']:tuple(map(round,r['star'])) for r in map(json.loads,(scene/'tiles.jsonl').read_text().splitlines())}
F=out/'plate'
def load_original():
 import sequence as q
 import disperse as dis
 proj=il.spec_from_file_location('still9',v/'A21_memory_R2/late/scene.py')
 dog=il.module_from_spec(proj);proj.loader.exec_module(dog)
 dog.pointer=lambda *args:None
 return q,dis,dog
def prepare():
 q,dis,dog=load_original()
 # Original camera and performance. The pointer is held in its final position.
 fg={}
 def left(f):
  f=min(8359,f)
  if f not in fg:
   z=q.sc.clear();dog.foreground(z,f)
   q.sc.pointer(z,420,560,18,.92)
   fg[f]=z.crop((0,230,536,677))
  return fg[f]
 def single(f):
  b=q.field(f)
  if f<8379:
   z,pt=q.sitter(f)
   assert tuple(map(round,pt))==markers[f],(f,pt,markers[f])
   if f<8285:dis.pixel_entry(b,z,f,9,8273,8285)
   elif f<8360:dis.over(b,z)
   else:dis.flight(b,z,f,9,pt,(995,342),68,8360,8379,None)
  q.sc.put(b,left(f),0,230)
  if f<=8343:q.sc.lyrics(b,f,[(8279,'If'),(8316,"you're"),(8323,'a'),(8328,'dog')])
  elif f<=8409:q.sc.lyrics(b,f,[(8366,'A'),(8372,'little'),(8386,'puppy')])
  elif f>=8418:
   d=ImageDraw.Draw(b);q.ink(d,66,73,'Going',32,q.INK,'lm')
   d.rectangle((52,59,56,90),fill='#366967')
   d.rectangle((66,94,161,98),fill='#366967');d.rectangle((172,93,174,98),fill='#366967')
  return np.maximum(np.asarray(b.convert('RGB')),np.uint8([12,10,24]))
 F.mkdir(exist_ok=True)
 for f in range(first,last+1):
  if (F/f'{f}.png').exists():continue
  a=single(f)
  (F/f'{f}.png').write_bytes(cv.imencode('.png',a[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])[1].tobytes())
  if f%20==0:print('plate',f,flush=True)
 print('ready',flush=True)
if __name__=='__main__':prepare()
