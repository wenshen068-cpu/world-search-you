from pathlib import Path
import cv2 as c,numpy as np
v=c.VideoCapture(str(next(Path('../assembly_19').glob('*A19.mp4'))))
def get(f):
 v.set(1,f)
 return v.read()[1]
def grid(ns,fn='check.jpg',w=400,n=3):
 a=[]
 for f in ns:
  im=c.resize(get(f),(w,w*9//16),interpolation=c.INTER_AREA)
  c.putText(im,str(f),(4,35),0,.5,(0,0,255),1)
  a.append(im)
 c.imwrite(fn,np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]))
if __name__=='__main__':
 grid([0,30,48,58,68,81,1431,1448,1466,1487,1505,1527])
