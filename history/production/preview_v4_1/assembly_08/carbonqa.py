from localqa import *
oldc=V/'r03/carbon/carbon.mp4'
pc=parts[1][3]
def colors(p):
 a=np.array([color(x) for x in readcap(p,222)])
 print(p.name,'frames',np.sum(a>0,0),'px',a.sum(0))
 return a
if __name__=='__main__':
 old=colors(oldc);curr=colors(pc)
 assert not curr.any()
 frames=sorted((pc.parent/'source').glob('F????.png'));assert len(frames)==222
 def decode(s):return cv.imdecode(np.frombuffer(s.read_bytes(),np.uint8),1)
 levels=np.array([decode(s).min((0,1)) for s in frames])
 print('RGB floor',levels.min(0)[::-1])
 assert np.all(levels.min(0)>=[40,25,20])
 for i in (265,284,289,294,298,321):
  im=decode(oldc.parent/f'F{i:04d}.png')
  target=np.maximum(im,np.uint8([40,25,20]))
  target[(target==[92,68,225]).all(2),2]=224
  dst=decode(frames[i-209])
  print(i,'unexpected px',np.any(dst!=target,2).sum())
 with open('colors.csv','w',newline='') as h:
  w=csv.writer(h);w.writerow(['F','old_black','old_red','new_black','new_red']);w.writerows([[209+i,*a,*b] for i,(a,b) in enumerate(zip(old,curr))])
