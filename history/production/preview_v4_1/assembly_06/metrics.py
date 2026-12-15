from assemble import *
import numpy as np,cv2,sys
cv2.setNumThreads(1)
v=Path(sys.argv[1]) if len(sys.argv)>1 else D/(new+'.mp4')
cap=cv2.VideoCapture(str(v))
x=np.arange(256,dtype=np.float32)/255
lut=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
lb,lg,lr=[lut*a for a in (.0722,.7152,.2126)]
rows=[];last=None;hits=[]
while True:
 ok,img=cap.read()
 if not ok:break
 assert img.shape==(720,1280,3)
 i=1052+len(rows)
 black=cv2.countNonZero(cv2.inRange(img,(0,0,0),(0,0,0)))
 red=cv2.countNonZero(cv2.inRange(img,(92,68,225),(92,68,225)))
 b,g,r=cv2.split(img)
 y=cv2.LUT(b,lb)+cv2.LUT(g,lg)+cv2.LUT(r,lr)
 frac=np.count_nonzero(cv2.absdiff(y,last)>=.1)/y.size if last is not None else 0
 if frac>=.25:hits.append(i)
 last=y
 rows.append((i,black,red,round(frac,7)))
cap.release()
assert len(rows)==1435
peak=max([sum(i<=j<i+30 for j in hits) for i in hits] or [0])
bad=[t[:3] for t in rows if t[1] or t[2]]
print(v.name,len(rows),'black/red bad frames',len(bad),bad[:12],'changes',hits,'peak',peak)
if len(sys.argv)==1:
 with (D/'decoded_metrics.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['global_frame','black_px','alarm_red_px','linear_luma_change_fraction']);w.writerows(rows)
 assert not bad and peak<=1
