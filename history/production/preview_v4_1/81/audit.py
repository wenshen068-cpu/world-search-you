from pathlib import Path
import numpy as np, subprocess as sp,csv,json,hashlib
from scipy.signal import correlate,correlation_lags
from PIL import Image
import render as r
def sound(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
src=sound(r.song)[4555*1470:5321*1470].mean(1)
dst=sound('81.mp4').mean(1)
assert len(src)==1126020 and len(dst)>=len(src)
out={'video':hashlib.sha256(Path('81.mp4').read_bytes()).hexdigest(),'track_samples':len(src),'decoder_samples':len(dst),'correlation':[]}
for i in [0,round(len(src)/2)-44100,len(src)-88200]:
 a,b=src[i:i+88200],dst[i:i+88200]
 c=correlate(b,a,method='fft')/np.linalg.norm(a)/np.linalg.norm(b)
 lag=int(correlation_lags(len(b),len(a))[c.argmax()])
 out['correlation'].append([i,lag,float(c.max())]);assert abs(lag)<=1
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out['upstream']=sha('../78/78.mp4')
assert out['upstream']=='289c18ea1dfe353dbb987d13b17d9bcd590c30ea30a4e233bc26903ce4df52dd'
assert sha('../78/keys/IV-j/F4554.png')==sha('F4554.png')
out['files']={str(p):sha(p) for p in ['scene.py','render.py','base.py','F4554.png','song.mp3','v27.lrc','../../art_fill_v4_1/repair_R1_3_02/0005_master_r02.psd','../../art_fill_v4_1/repair_R1_3_02/0005_map_r02.csv']}
out['keys']={}
for shot,ks in zip(r.shots,r.keys):
 hashes=[]
 for f in ks:
  p=Path('keys')/shot['id']/f'F{f}.png'
  a=Image.open(p)
  assert a.tobytes()==r.frame(f).tobytes()
  h=hashlib.sha256(a.tobytes()).hexdigest()
  hashes.append(h);out['keys'][str(p)]=h
 assert len(set(hashes))==6,(shot['id'],ks)
rows=list(csv.DictReader(open('lyrics.csv',encoding='utf-8-sig')))
assert [w['word'] for w in rows]==[t for s in r.lines for t in s.split()]
out['words']=len(rows)
assert len(rows)==42
assert r.frame(5259).tobytes()==r.frame(5260).tobytes()
assert r.frame(5261).tobytes()==r.frame(5262).tobytes()
assert len({r.frame(f).tobytes() for f in range(5100,5113)})==1
for mode in ['pre','post']:
 data=list(csv.reader(open('../78/'+mode+'.csv')))[-29:]+list(csv.reader(open(mode+'.csv')))[1:]
 assert len(data)==795
 events=[int(a[0]) for a in data if float(a[3])>=.25]
 peak=max(sum(f<=k<f+30 for k in events) for f in range(4526,5321))
 out[mode]=dict(cross_seam_fraction=float(data[29][3]),events=events,max30=peak)
 assert peak<=1
meta=json.loads(Path('probe.json').read_text());assert meta['sha256']==out['video']
pts=json.loads(sp.check_output(['ffprobe','-v','error','-threads','2','-select_streams','v:0','-show_entries','frame=pts','-of','json','81.mp4']))
assert [k['pts'] for k in pts['frames']]==list(range(0,766*512,512))
Path('audit.json').write_text(json.dumps(out,indent=2))
print({k:v for k,v in out.items() if k not in ('keys','files')})

