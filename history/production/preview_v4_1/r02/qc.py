import cv2 as cv,numpy as np, json,csv
from pathlib import Path
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
def count(img):
 return (cv.countNonZero(cv.inRange(img,(0,0,0),(0,0,0))),cv.countNonZero(cv.inRange(img,(92,68,225),(92,68,225))))
def metric(img):
 g=cv.cvtColor(img,cv.COLOR_BGR2GRAY);a=g[60:100,20:60]
 return float(np.abs(cv.Laplacian(g,cv.CV_32F)).mean()),float((a.astype('f')-cv.GaussianBlur(a,(5,5),1)).std()),float(cv.Laplacian(a,cv.CV_32F).std())
u=np.arange(256,dtype='f')/255
lut=np.where(u<=.04045,u/12.92,((u+.055)/1.055)**2.4)
v=cv.VideoCapture(str(D/'opening_R02_F0000-1051.mp4'));rows=[];prev=None
for f in range(1052):
 ok,b=v.read();assert ok
 n=52 if f<635 else 53 if f<842 else 54
 y=cv.transform(cv.LUT(b,lut),np.array([[.0722,.7152,.2126]],dtype='f'))
 hit=cv.countNonZero(cv.compare(cv.absdiff(y,prev),.1,cv.CMP_GE))/y.size if f else 0
 prev=y;raw=('','')
 if f>=555:raw=count(cv.imdecode(np.fromfile(D/str(n)/f'F{f:04}.png','uint8'),1))
 rows.append([f,*raw,*count(b),hit,*metric(b)])
assert not v.read()[0]
with open(D/'scan.csv','w',newline='') as h:
 w=csv.writer(h);w.writerow('F raw_black raw_red decoded_black decoded_red luma_change edge_lap patch_hf patch_lap_std'.split());w.writerows(rows)
for lo,hi in [(0,555),(555,635),(635,842),(842,1052)]:
 a=np.array(rows[lo:hi],float) if lo else np.array([r[:1]+[0,0]+r[3:] for r in rows[:hi]],float)
 print(lo,hi,a[:,1:5].sum(0),a[:,6:].mean(0),a[a[:,5]>=.25][:,[0,5]],flush=True)
print('window max',np.convolve([int(r[5]>=.25) for r in rows],np.ones(30),'valid').max())
print('bad',[(r[0],r[3],r[4]) for r in rows[555:] if r[3] or r[4]][:18])

