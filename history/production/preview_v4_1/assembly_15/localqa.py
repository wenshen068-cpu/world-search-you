from assemble import *
import cv2 as cv,numpy as np
cv.setNumThreads(1)
def readcap(p,count,start=0):
 c=cv.VideoCapture(str(p))
 if start:c.set(cv.CAP_PROP_POS_FRAMES,start)
 for n in range(count):
  ok,b=c.read();assert ok and b.shape==(720,1280,3)
  yield b
 c.release()
def gold(b):
 return cv.countNonZero(cv.inRange(cv.cvtColor(b,cv.COLOR_BGR2HSV),(12,85,145),(35,255,255)))/9216
def color(b):
 return [cv.countNonZero(cv.inRange(b,c,c)) for c in [(0,0,0),(92,68,225)]]
def stats(p):
 x=np.arange(256,dtype=np.float32)/255
 l=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
 rows=[];last=None
 import itertools
 for i,img in enumerate(itertools.chain(readcap(parts[1][3],1,221),readcap(p,124),readcap(parts[3][3],1)),430):
  b,g,r=cv.split(img)
  y=cv.LUT(b,l*.0722)+cv.LUT(g,l*.7152)+cv.LUT(r,l*.2126)
  delta=np.mean(cv.absdiff(last,y)>=.1) if i>430 else 0
  last=y
  rows.append([i,*color(img),gold(img),delta])
 a=np.array(rows[1:-1]);print(p.name,'black red',a[:,1:3].sum(0),'gold mean peak',a[:,3].mean(),a[:,3].max(),'changes',[(r[0],round(float(r[-1]),4)) for r in rows if r[-1]>=.25], 'max internal',a[1:,-1].max())
 with open(p.stem+'_decoded.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['F','black','red','gold_pct','luma_area']);w.writerows(rows)
if __name__=='__main__':
 import sys
 stats(Path(sys.argv[1]))
