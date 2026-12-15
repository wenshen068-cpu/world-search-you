import csv,subprocess as sp,numpy as np,render as r
from scipy.signal import correlate,correlation_lags
def pcm(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-threads','1','-filter_threads','1','-i',p,'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
a=pcm('../91/song.mp3')[7013*1470:8273*1470]
b=pcm('96.mp4')[:len(a)]
with open('sync.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['shot','start','end','channel','lag','corr'])
 for s in r.shots:
  for end in [s['start']+9,s['end']]:
   for channel in (0,1):
    x,y=[v[(s['start']-7013)*1470:(end-7012)*1470,channel].astype('float64') for v in (a,b)]
    z=correlate(y,x,method='fft')/(np.linalg.norm(x)*np.linalg.norm(y))
    lag=correlation_lags(len(y),len(x))[z.argmax()]
    w.writerow([s['id'],s['start'],end,channel,lag,z.max()])
    assert lag==0 and z.max()>.98


