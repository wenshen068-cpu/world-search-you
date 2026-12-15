from review import *
def cross():
 out=D/(full+'.mp4')
 for j in [4555]:
  seq=readcap(out,60,j-30-3292);hits=[];last=None
  for f,img in enumerate(seq,j-30):
   B,G,R=cv.split(img);y=cv.LUT(B,l*.0722)+cv.LUT(G,l*.7152)+cv.LUT(R,l*.2126)
   if last is not None:
    area=np.mean(cv.absdiff(y,last)>=.1)
    if area>=.25:hits.append(f)
   last=y
  assert all(b-a>=30 for a,b in zip(hits,hits[1:])),hits
  start=(j-12)*1470;stop=(j+12)*1470
  lag,corr=sync(mono(song,start,stop),mono(out,start-3292*1470,stop-3292*1470))
  print(j,hits,lag,corr)
  assert lag==0 and corr>.98
def verify():
 for i in [0,1]:
  p=parts[i][3];assert json.loads((D/f'{p.stem}_verified.json').read_text())['sha']==sha(p),p

if __name__=="__main__":verify();cross()
