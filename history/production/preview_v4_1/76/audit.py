from pathlib import Path
import numpy as np, subprocess as sp,csv,json,hashlib
from scipy.signal import correlate,correlation_lags
from PIL import Image
import render as r
def sound(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
src=sound(r.song)[2487*1470:3292*1470].mean(1)
dst=sound('76.mp4').mean(1)
assert len(src)==1183350 and len(dst)>=len(src)
out={'video':hashlib.sha256(Path('76.mp4').read_bytes()).hexdigest(),'track_samples':len(src),'decoder_samples':len(dst),'correlation':[]}
for i in [0,round(len(src)/2)-44100,len(src)-88200]:
 a,b=src[i:i+88200],dst[i:i+88200]
 c=correlate(b,a,method='fft')/np.linalg.norm(a)/np.linalg.norm(b)
 lag=int(correlation_lags(len(b),len(a))[c.argmax()])
 out['correlation'].append([i,lag,float(c.max())]);assert abs(lag)<=1
def bounds(f,g):
 a,b=[np.array(r.frame(h)) for h in [f,g]]
 z=np.nonzero(np.any(a!=b,axis=2))
 return [int(z[1].min()),int(z[0].min()),int(z[1].max()),int(z[0].max())] if z[0].size else None
# Separate the lyric/body and tail motions with frame-difference tests.
out['diff_inclusive']={f'{f}-{g}':bounds(f,g) for f,g in [(2858,2859),(2864,2869),(2870,2871),(3109,3110),(3111,3112)]}
out['keys']={}
for z in Path('keys').glob('*/*.png'):
 f=int(z.stem[1:]);a=np.array(Image.open(z));b=np.array(r.frame(f))
 assert np.array_equal(a,b),f
 out['keys'][z.as_posix()]=hashlib.sha256(z.read_bytes()).hexdigest()
assert len(out['keys'])==66
assert out['video']==json.loads(Path('probe.json').read_text())['sha256']
Path('audit.json').write_text(json.dumps(out,indent=2))
print({k:v for k,v in out.items() if k!='keys'})
pre,post=[json.loads(Path(n+'.json').read_text()) for n in ['pre','post']]
with open('gold.csv','w',newline='',encoding='utf-8-sig') as fl:
 w=csv.writer(fl);w.writerow(['shot','pre_mean_pct','pre_max_pct','pre_F','post_mean_pct','post_max_pct','post_F'])
 for k in pre['gold']:w.writerow([k,*pre['gold'][k],*post['gold'][k]])

