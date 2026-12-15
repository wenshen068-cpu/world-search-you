from review import *
def cross():
 out=D/(full+'.mp4')
 for j in [209,431,555,635,842,1052,1227,2045]:
  seq=readcap(out,60,j-30);hits=[];last=None
  for f,img in enumerate(seq,j-30):
   B,G,R=cv.split(img);y=cv.LUT(B,l*.0722)+cv.LUT(G,l*.7152)+cv.LUT(R,l*.2126)
   if last is not None:
    area=np.mean(cv.absdiff(y,last)>=.1)
    if area>=.25:hits.append(f)
   last=y
  assert all(b-a>=30 for a,b in zip(hits,hits[1:])),hits
  start=(j-12)*1470;stop=(j+12)*1470
  lag,corr=sync(mono(song,start,stop),mono(out,start,stop))
  print(j,hits,lag,corr)
  assert lag==0 and corr>.98
def verify():
 for i in [1,2,3,5,6,7]:
  p=parts[i][3];assert json.loads((D/f'{p.stem}_verified.json').read_text())['sha']==sha(p),p
 for i in [0,4]:
  p=parts[i][3];assert sha(p)==json.loads((V/'assembly_06/I-II_R2_F0000-2486_sources.json').read_text())['segments'][i]['sha256']
if __name__=='__main__':
 verify();cross()
