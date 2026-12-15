from pathlib import Path
import cv2 as c,numpy as np
def audit(p,out):
 v=c.VideoCapture(str(p))
 frames=[1236,1246,1285,1323,1332,1365,1416,1430,1431,1450,1492,1528,1537,1566,1599,1633,1643,1734,8427,8444,8460,8465,8482,8510,8540,8566,8600,8640,8686,8703]
 imgs=[]
 for f in frames:
  v.set(1,f);im=v.read()[1];x,y=(970,519) if f<8000 else (323,570)
  a=im[y-130:y+150,x-91:x+91].copy()
  c.putText(a,str(f),(4,20),0,.55,(118,255,230),1,c.LINE_AA);imgs.append(a)
 c.imwrite(out,np.vstack([np.hstack(imgs[i:i+10]) for i in range(0,len(imgs),10)]))
if __name__=='__main__':audit(next(Path('../A20_R1').glob('A20_I-IX*.mp4')),'A20_legs.jpg')
