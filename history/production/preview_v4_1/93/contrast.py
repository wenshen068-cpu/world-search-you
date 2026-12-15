from render import *
def filters():
 z=np.asarray(fx.stamp('SEARCHING',116,N)[0])[:,:,3]
 y=221-z.shape[0];x=520-z.shape[1]//2
 m=np.zeros((115,664),np.uint8)
 m[y-118:y-118+z.shape[0],x-188:x-188+z.shape[1]]=z
 n,labels,stats,_=cv.connectedComponentsWithStats((m>126).astype(np.uint8))
 assert n==10,n
 result=[]
 for j,k in enumerate(np.argsort(stats[1:,0])+1):
  ink=cv.erode((labels==k).astype(np.uint8),np.ones((3,3),np.uint8))>0
  d=cv.distanceTransform(np.uint8(labels!=k),cv.DIST_L2,5)
  ring=(d>=4)&(d<=7)&(m==0)
  result.append(('SEARCHING'[j],ink,ring))
 return result
def check(seq,path):
 masks=filters();rows=[]
 for f,img in seq:
  y=luma(img[118:233,188:852])
  for letter,p,q in masks:
   a,b=float(np.median(y[p])),float(np.median(y[q]))
   rows.append([f,letter,a,b,(max(a,b)+.05)/(min(a,b)+.05)])
 with open(path+'.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['F','letter','L_ink','L_ring','ratio']);w.writerows(rows)
 for c in 'SEARCHING':
  values=[r for r in rows if 5904<=r[0]<=5915 and r[1]==c]
  print(c, min((round(r[-1],2),r[0]) for r in values),max(round(r[-1],2) for r in values))
def decoded(p):
 cap=cv.VideoCapture(p);cap.set(cv.CAP_PROP_POS_FRAMES,5891-5321)
 for f in range(5891,5929):
  ok,z=cap.read();assert ok
  yield f,cv.cvtColor(z,cv.COLOR_BGR2RGB)
 cap.release()
if __name__=='__main__':
 check(decoded('../90/90.mp4'),'contrast90')
 check(((f,np.asarray(frame(f))) for f in range(5891,5929)),'contrast_source')
 if Path('93.mp4').exists():check(decoded('93.mp4'),'contrast93')
