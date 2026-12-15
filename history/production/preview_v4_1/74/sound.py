import numpy as np, subprocess as sp
from pathlib import Path
src=Path('../../../v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3')
pcm=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(src),'-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
def read(f):
 i=f*1470+735
 a=pcm[i-2048:i+2048]
 l,r=np.fft.rfft(a.T*np.hanning(4096))
 p=np.maximum(0,abs(l+r)-1.6*abs(l-r))
 bins=np.arange(210,760,5)
 s=np.stack([p[np.rint(bins*j/10.7666).astype(int)] for j in range(1,9)])
 score=np.sqrt(s).sum(0)
 return [bins[score.argmax()],round(score.max()),round(np.linalg.norm(p[35:330])),round(np.linalg.norm(p[360:800]))]
if __name__=='__main__':
 import csv
 rows=[[f,*read(f)] for f in range(1227,2045)]
 with open('sound.csv','w',newline='') as h:
  w=csv.writer(h); w.writerow(['frame','harmonic_hz_est','strength','mid','high']);w.writerows(rows)
 for start,end in zip([1227,1324,1431,1530,1634,1735,1837,1940],[1324,1431,1530,1634,1735,1837,1940,2045]):
  for j in range(start,end,20):
   print(j,' '.join('%d/%d/%d'%(p,t,h) for f,p,t,m,h in rows[j-1227:min(j+20,end)-1227:2]))
