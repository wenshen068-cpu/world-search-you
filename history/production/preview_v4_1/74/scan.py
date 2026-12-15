from pathlib import Path
import numpy as np,cv2 as cv,json
class Scan:
 def __init__(self):
  self.prev=None
  self.events={}
  self.gold={}
  v=np.arange(256,dtype=np.float32)/255
  self.luts=[np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)*w for w in (.2126,.7152,.0722)]
 def add(self,f,name,a):
  mask=cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255))
  self.gold.setdefault(name,[]).append(cv.countNonZero(mask)/mask.size*100)
  y=sum(cv.LUT(ch,lut) for ch,lut in zip(cv.split(a),self.luts))
  if self.prev is not None:
   area=float(np.count_nonzero(cv.absdiff(y,self.prev)>=.10)/y.size)
   if area>=.25:self.events[f]=area
  self.prev=y
 def save(self,name):
  gold={s:dict(mean=round(float(np.mean(a)),5),peak=round(max(a),5),frames=len(a)) for s,a in self.gold.items()}
  maximum=max(sum(i<=j<i+30 for j in self.events) for i in range(1228,2045))
  data=dict(gold_percent=gold,changes_25pct=self.events,max30=maximum)
  Path(name+'.json').write_text(json.dumps(data,indent=2))
  print(data,flush=True)
  assert maximum<=1 and all(v['mean']<=2 for s,v in gold.items() if s!='II-P1')
