from check_local import show
from localqa import *
p=parts[-1][-1]
show(p,2487,[2857,2858,2859,2864,2869,2870,2871,2876],'paw',(270,406,470,557),210,4)
show(p,2487,[2658,2666,2675],'blue',(0,0,1280,140),680,1)
show(p,2487,[2855,2875],'log',(380,630,900,668),520,1)
rows=np.genfromtxt('76_metrics.csv',delimiter=',',skip_header=1)
for lo,hi in [(2777,2831),(3055,3112)]:
 f=lo+int(np.argmax(rows[lo-2487:hi-2486,3]));im=next(readcap(p,1,f-2487));h=cv.cvtColor(im,cv.COLOR_BGR2HSV);m=cv.inRange(h,(10,65,115),(35,255,255));print(f,np.median(h[m>0],0),np.median(im[m>0],0),cv.boundingRect(m))
 im[m>0]=(0,255,0);cv.imwrite(str(f)+'.png',cv.resize(im,(430,242)))
heights=[]
for im in readcap(p,46,2850-2487):
 y=np.where(im[636:663,390:890,2]<130)[0];heights.append(y.max()-y.min()+1)
print(min(heights),max(heights))
