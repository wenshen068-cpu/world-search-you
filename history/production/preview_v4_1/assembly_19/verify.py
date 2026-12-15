from assemble import *
from concurrent.futures import ThreadPoolExecutor
def decode(p):
 h=ff('-i',p,'-an','-fps_mode','passthrough','-f','framemd5','-')
 return [l.split(',')[-1].strip() for l in h.decode().splitlines() if l and l[0]!='#']
with ThreadPoolExecutor(max_workers=2) as pool:
 results=list(pool.map(decode,[D/(full+'.mp4')]+[p[-1] for p in parts]))
ref=sum(results[1:],[])
mismatch=[i for i,(x,y) in enumerate(zip(ref,results[0])) if x!=y]
print(len(ref),len(results[0]),len(mismatch),mismatch[:20],len(set(results[0][-92:])))
assert len(ref)==len(results[0])==8857 and not mismatch
import numpy as np
from scipy.signal import correlate
def pcm(p):
 return np.frombuffer(ff('-i',p,'-vn','-f','f32le','-ac',2,'-ar',44100,'-'),np.float32).reshape(-1,2)
a,b=pcm(song),pcm(D/(full+'.mp4'))
sync={}
for f in [1227,2487,3292,4555,5321,6221,7013,8273,8765]:
 k=f*1470
 sync[f]=[int(correlate(a[k-22050:k+22050,c],b[k-22050:k+22050,c],method='fft').argmax()-44099) for c in range(2)]
print(sync)
(D/'verification.json').write_text(json.dumps(dict(equal_frames=len(ref),freeze_hash_count=len(set(results[0][-92:])),audio_lag=sync,master_samples=len(a),pad=8857*1470-len(a)),indent=2))
