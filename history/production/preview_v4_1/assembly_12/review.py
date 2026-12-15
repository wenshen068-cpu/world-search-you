from localqa import *
import sys
x=np.arange(256,dtype=np.float32)/255
l=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def mono(p,a,b):
 return np.frombuffer(ff('-i',p,'-af',f'atrim=start_sample={a}:end_sample={b},asetpts=PTS-STARTPTS','-ac',1,'-ar',44100,'-f','f32le','-'),np.float32)
def sync(a,b):
 assert len(a)==len(b)
 z=cv.matchTemplate(a.reshape(1,-1),b[1470:-1470].reshape(1,-1),cv.TM_CCORR_NORMED).flatten()
 return int(np.argmax(z))-1470,round(float(z.max()),7)
def run(k):
 name,a,b,p=parts[k];n=b-a+1
 vs,au=meta(p);assert int(vs['nb_frames'])==n and vs['avg_frame_rate']=='30/1' and au['duration_ts']==1470*n
 audio=sync(mono(song,1470*a,1470*(b+1)),mono(p,0,n*1470))
 print(name,'audio',audio)
 rows=[];last=None
 for i,img in enumerate(readcap(p,n),a):
  B,G,R=cv.split(img);y=cv.LUT(B,l*.0722)+cv.LUT(G,l*.7152)+cv.LUT(R,l*.2126)
  delta=np.mean(cv.absdiff(y,last)>=.1) if last is not None else 0
  last=y
  g=cv.countNonZero(cv.inRange(cv.cvtColor(img,cv.COLOR_BGR2HSV),(10,65,115),(35,255,255)))/9216
  rows.append([i,*color(img),g,round(delta,6)])
 with open(f'{p.stem}_metrics.csv','w',newline='') as h:
  w=csv.writer(h);w.writerow(['F','black','red','gold_pct','luma']);w.writerows(rows)
 for shot,lo,hi in shots:
  if a<=lo<=hi<=b:
   z=np.array(rows[lo-a:hi-a+1]);print(shot,'forbidden',int(z[:,1:3].sum()),'gold',round(z[:,3].mean(),3),round(z[:,3].max(),3),'hits',[int(t) for t in z[z[:,4]>=.25,0]])
 (D/f'{p.stem}_verified.json').write_text(json.dumps(dict(sha=sha(p),audio=audio)))
if __name__=='__main__':
 for k in sys.argv[1:]:run(int(k))
