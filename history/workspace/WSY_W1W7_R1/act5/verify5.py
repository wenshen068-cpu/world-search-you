"""Local verification of the A23 → act5 operator. Sample pictures for human review."""
from pathlib import Path
import time, json
import cv2 as cv
import numpy as np
import effect5 as fx
D=Path(__file__).resolve().parent
source=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1/assembly_23/WSY_A23_I-IX_F0000-8856.mp4'
c=cv.VideoCapture(str(source))
cv.setNumThreads(1)
begin=time.perf_counter()
pictures={}
pages={
 'sequence':(3,544,[4918,4959,5012,5024,5032,5057,5061,5074,5085,5093,5097,5108,5322,5335,5351]),
 'junctions':(4,440,[4909,4910,4971,4972,5023,5024,5057,5058,5093,5094,5099,5100,5112,5113,5313,5314,5327,5328,5363,5364]),
 'folding':(4,432,[5058,5061,5064,5067,5070,5073,5076,5079,5082,5085,5088,5091,5094,5096,5098,5099])}
frames={f for col,sz,ls in pages.values() for f in ls}
detail={4938,5032,5093,5341}
notes=[]
last=None
for lo,hi in fx.RANGES:
 c.set(1,lo-1)
 for f in range(lo-1,hi+2):
  success,orig=c.read()
  assert success
  orig=cv.cvtColor(orig,cv.COLOR_BGR2RGB)
  out=fx.apply(f,orig.copy())
  assert out.shape==(720,1280,3) and out.dtype==np.uint8
  delta=cv.absdiff(orig,out)
  if f in (lo-1,hi+1):assert not np.any(delta)
  assert not delta[:34].any() and not delta[673:].any(),f
  if f in frames:
   pictures[f]=cv.cvtColor(out,cv.COLOR_RGB2BGR)
  if f in detail:
   (D/f'F{f}.jpg').write_bytes(cv.imencode('.jpg',cv.cvtColor(out,cv.COLOR_RGB2BGR),[1,96])[1].tobytes())
  if f==5100:blank=out.copy()
  record={'frame':f,'mean_change':round(float(delta.mean()),3),'mean_adjacent':round(float(cv.absdiff(last,out).mean()),3) if f!=lo-1 else None}
  if 5100<=f<=5112:
   record['blank_body_change']=float(cv.absdiff(blank[148:556,160:1120],out[148:556,160:1120]).mean())
  notes.append(record);last=out
  if f%20==0:print(f,round(time.perf_counter()-begin,2),flush=True)
for key,(col,w,imgs) in pages.items():
 rows=[]
 for f in imgs:
  pic=cv.resize(pictures[f],(w,round(w*9/16)),interpolation=cv.INTER_AREA)
  cv.rectangle(pic,(0,0),(49,18),(35,27,32),-1)
  cv.putText(pic,str(f),(3,14),cv.FONT_HERSHEY_SIMPLEX,.45,(240,240,247),1,cv.LINE_AA)
  rows.append(pic)
 board=np.concatenate([np.concatenate(rows[i:i+col],axis=1) for i in range(0,len(imgs),col)],axis=0)
 (D/(key+'.jpg')).write_bytes(cv.imencode('.jpg',board,[1,94])[1].tobytes())
(D/'local_checks.json').write_text(json.dumps({'source':str(source),'ranges':fx.RANGES,'timing_sec':round(time.perf_counter()-begin,2),'samples':notes},ensure_ascii=False,indent=1),'utf8')
print('Complete',len(notes),max(r.get('blank_body_change',0) for r in notes))

