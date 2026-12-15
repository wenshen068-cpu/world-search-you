from pathlib import Path
import subprocess as sp,hashlib,json
import numpy as np
from scipy.signal import correlate
D=Path(__file__).resolve().parent
root=D.parents[2]
old=root/'review_director_brief03/film'
song=next((root/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3'))
inputs=[old/'I-1_full_cut_v4_1.mp4',old/'I2a-IP1-v4-preview.mp4']+[D/str(n)/f'{n}.mp4' for n in (52,53,54)]
counts=[431,124,80,207,210]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
fingerprints=[sha(p) for p in inputs]
def run(*args):return sp.check_output(['ffmpeg','-nostdin','-loglevel','error','-y',*map(str,args)])
def audio(p):
 return np.frombuffer(run('-i',p,'-ar','44100','-ac','2','-f','f32le','-'),np.float32).reshape(-1,2)
def hashes(p):
 lines=run('-i',p,'-map','0:v','-fps_mode','passthrough','-f','framemd5','-').decode().splitlines()
 f=[line.split(',') for line in lines if not line.startswith('#')]
 assert all(int(x[2])==i and int(x[3])==1 for i,x in enumerate(f))
 return [x[-1].strip() for x in f]
def mux(src,start,n,target):
 run(*src,'-i',song,'-map','0:v:0','-map','1:a:0','-af',f'atrim=start_sample={start*1470}:end_sample={(start+n)*1470},asetpts=PTS-STARTPTS','-c:v','copy','-c:a','aac','-b:a','320k','-ar',44100,'-movflags','+faststart','-movie_timescale',44100,target)
clip=D/'I-2a_v4_F0431-0554.mp4'
parts=[]
for idx,(p,n) in enumerate(zip(inputs,counts)):
 tmp=D/f'source_{idx}.video.mp4'
 run('-i',p,'-map','0:v','-an','-frames:v',n,'-c:v','copy',tmp)
 parts.append(tmp)
mux(['-i',parts[1]],431,124,clip)
results={}
for first,name in [(0,'opening_R02_F0000-1051'),(2,'new_R02_F0555-1051')]:
 lst=D/(name+'.ffconcat')
 lst.write_text('ffconcat version 1.0\n'+''.join(f"file '{p.name}'\nduration {n/30:.9f}\n" for p,n in zip(parts[first:],counts[first:])),encoding='utf8')
 out=D/(name+'.mp4')
 mux(['-f','concat','-safe','0','-i',lst],sum(counts[:first]),sum(counts[first:]),out)
 print(name,out.stat().st_size,flush=True)
ref=sum([hashes(p)[:n] for p,n in zip(inputs,counts)],[])
original=audio(song)
for p,i,n in [(clip,431,124),(D/'opening_R02_F0000-1051.mp4',0,1052),(D/'new_R02_F0555-1051.mp4',555,497)]:
 h=hashes(p)
 assert h==ref[i:i+n],(p,len(h),[j for j,(x,y) in enumerate(zip(h,ref[i:i+n])) if x!=y][:5])
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',str(p)]))['streams']
 print(p.name,len(h),[(m['duration'],m['start_time']) for m in meta],flush=True)
 assert meta[0]['r_frame_rate']=='30/1' and all(abs(float(m['duration'])-n/30)<.001 and float(m['start_time'])==0 for m in meta)
 x=original[i*1470:(i+n)*1470];y=audio(p)[:len(x)]
 assert len(x)==len(y)
 lags=[int(correlate(y[:,ch],x[:,ch],method='fft').argmax()-len(x)+1) for ch in range(2)]
 assert lags==[0,0]
 results[p.name]=dict(frames=n,first=i,last=i+n-1,decoded_frame_hash_match=True,lag=lags,corr=[float(np.corrcoef(x[:,k],y[:,k])[0,1]) for k in range(2)],sha256=sha(p))
 print(results[p.name],flush=True)
assert fingerprints==[sha(p) for p in inputs]
(D/'verified.json').write_text(json.dumps(dict(sources=dict(zip([p.name for p in inputs],fingerprints)),song=sha(song),outputs=results),indent=2))
