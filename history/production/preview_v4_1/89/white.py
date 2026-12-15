import cv2 as cv,csv
with open('white.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['version','F','area','cx','cy','dx_vs_4102'])
 for ver,path in [(89,'89.mp4')]:
  c=cv.VideoCapture(path)
  c.set(1,4102-3292)
  for f in range(4102,4113):
   ok,a=c.read();assert ok
   _,_,stats,centers=cv.connectedComponentsWithStats(cv.inRange(a[135:235,304:399],(235,235,235),(255,255,255)))
   i=1+stats[1:,4].argmax()
   x,y=centers[i]+[304,135]
   if f==4102:start=x
   w.writerow([ver,f,stats[i,4],round(x,3),round(y,3),round(x-start,3)])
  c.release()
