import render as r
import numpy as np, json, csv, subprocess, hashlib
from pathlib import Path
def frame(f):return np.asarray(r.frame(f))
def measure(a):
 y,x=np.where(a[636:663,350:935,1]<115)
 assert y.min()>=0 and y.max()<=26
 result=[int(y.min()+636),int(y.max()+636),int(np.ptp(y)+1)]
 assert result[2]>=16
 return result
out={}
out['P4_source']={f:measure(frame(f)) for f in (2850,2855,2875,2895)}
out['P4_encoded']={}
p=subprocess.Popen(['ffmpeg','-v','error','-i','76.mp4','-vf','select=between(n\\,363\\,408)','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
for f in range(2850,2896):
 out['P4_encoded'][f]=measure(np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3))
assert not p.stdout.read() and p.wait()==0
base=frame(2857)
out['pulse']={}
for f in range(2858,2877):
 a=frame(f)
 diff=np.any(a!=base,axis=2)
 if f>=2875:diff[276:323,82:442]=0
 y,x=np.where(diff)
 if 2864<=f<=2869 or f==2876:
  assert not len(x)
  continue
 assert 340<=min(x)<max(x)<430 and 500<=min(y)<max(y)<565
 out['pulse'][f]=[int(min(x)),int(min(y)),int(max(x)),int(max(y)),len(x)]
assert len(out['pulse'])==12
out['history_width_px']=r.fx.stamp('HISTORY_CLIPBOARD',21,r.W)[0].getbbox()[2]-3
assert out['history_width_px']<226
out['star_max_R']=max(float(v) for v in r.sat.values() if v)
assert out['star_max_R']<=1.06
rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
out['spoken']={}
for ly,(onsets,end,*_) in zip(r.lyrics,r.cues):
 seq=[]
 for row in rows:
  if row['lyric']==ly['text'] and (not seq or row['word']!=seq[-1][0]):seq.append([row['word'],int(row['F'])])
 assert seq==[list(v) for v in zip(ly['text'].split(),onsets)]
 out['spoken'][ly['text']]=seq
for f in range(3100,3117):
 assert rows[f-2487]['word']=='sauce'
 a=frame(f);b=r.singing
 try:
  r.singing=lambda *args:None
  d=frame(f)
 finally:r.singing=b
 y,x=np.where(np.any(a!=d,axis=2))
 assert min(y)>=687 and max(x)<586
out['source_hashes']={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in ['render.py','76.mp4','song.mp3','v27.lrc','dial.json','F2486.png','decoded75.png']}
Path('checks.json').write_text(json.dumps(out,indent=2))
print(out['P4_source'],out['pulse'],out['history_width_px'])
