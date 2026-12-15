from pathlib import Path
import os, csv, json, hashlib, subprocess as sp
import numpy as np
import cv2 as cv
from PIL import Image
os.chdir(Path(__file__).resolve().parent)
ref=Path('../r2b_58')
for name in ('render.py','extract.cjs','plate.py','verify.py'):
 assert Path(name).read_bytes()==(ref/name).read_bytes(),name
for p in (ref/'cache').glob('*.png'):
 assert p.read_bytes()==Path('cache',p.name).read_bytes(),p
def sound(p):
 return sp.check_output(['ffmpeg','-v','error','-i',str(p/'58.mp4'),'-map','0:a','-c:a','copy','-f','hash','-']).decode().strip()
audio=sound(Path('.'))
assert audio==sound(ref)
def rows(p):
 return list(csv.DictReader((p/'frames.csv').open(encoding='utf-8-sig')))
table=rows(Path('.'))
assert table==rows(ref) and len(table)==818
same=[]
for r in table:
 f=int(r['frame'])
 assert int(r['sample_start'])==1470*f and int(r['sample_end_exclusive'])==1470*(f+1)
 if not r['key']:continue
 p=Path(r['key'])
 with Image.open(p) as im:
  assert im.mode=='RGB' and im.size==(1280,720)
  im.load()
 if p.read_bytes()==(ref/p).read_bytes():same.append(f)
assert {1880,1883,1891,1900,1937,1939,1879,2044}<=set(same)
# Per-pixel linearized sRGB luminance on the decoded RGB24 frames.
v=np.arange(256,dtype=np.float32)/255
v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
luts=[v*w for w in (.2126,.7152,.0722)]
cv.setNumThreads(1)
events={}
prev=None
with sp.Popen(['ffmpeg','-v','error','-i','58.mp4','-an','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE) as dec:
 for f in range(1227,2045):
  rgb=np.frombuffer(dec.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3)
  y=sum(cv.LUT(ch,lut) for ch,lut in zip(cv.split(rgb),luts))
  if prev is not None:
   area=float(np.count_nonzero(cv.absdiff(y,prev)>=.10)/y.size)
   if area>=.25:events[f]=area
  prev=y
 assert not dec.stdout.read() and dec.wait()==0
maximum=max(sum(i<=j<i+30 for j in events) for i in range(1228,2045))
out=dict(video_sha256=hashlib.sha256(Path('58.mp4').read_bytes()).hexdigest(),r2b_matching_audio=audio,r2b_identical_png_frames=same,changes_25pct=events,maximum_in_30=maximum)
print(out)
Path('technical.json').write_text(json.dumps(out,indent=2))
assert maximum<=1
