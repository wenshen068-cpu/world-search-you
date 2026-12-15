import pathlib, time, sys
import cv2 as cv
import numpy as np
base=pathlib.Path(__file__).resolve().parent
cap=cv.VideoCapture('./inputs/MV/world. search (you);/production/preview_v4_1/assembly_23/WSY_A23_I-IX_F0000-8856.mp4')
if __name__=="__main__":
 pre=sys.argv[1]
 if pre!='src': import effect5
 w=int(sys.argv[2]); n=int(sys.argv[3])
 fs=[int(f) for f in sys.argv[4:]]
 prev=None
 arr=[]
 for f in fs:
  if not prev or f-prev>60 or f<=prev:cap.set(1,f)
  else:
   for i in range(prev+1,f):cap.grab()
  prev=f
  ok,fr=cap.read(); assert ok
  if pre!='src':
   t=time.perf_counter()
   fr=cv.cvtColor(effect5.apply(f,cv.cvtColor(fr,cv.COLOR_BGR2RGB)),cv.COLOR_RGB2BGR)
   print(f,round((time.perf_counter()-t)*1e3,1),end=';')
  fr=cv.resize(fr,(w,int(w*9/16)),interpolation=cv.INTER_AREA)
  if len(fs)>1:
   cv.rectangle(fr,(0,0),(49,18),(35,27,32),-1);cv.putText(fr,str(f),(3,14),cv.FONT_HERSHEY_SIMPLEX,.45,(240,240,247),1,cv.LINE_AA)
  arr.append(fr)
 while len(arr)%n:arr.append(np.zeros_like(fr))
 out=np.concatenate([np.concatenate(arr[i:i+n],axis=1) for i in range(0,len(arr),n)],axis=0)
 (base/(pre+'.jpg')).write_bytes(cv.imencode('.jpg',out,[1,96])[1].tobytes())

