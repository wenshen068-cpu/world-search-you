from pathlib import Path
import csv,hashlib,json,subprocess as sp,cv2 as cv,numpy as np
cv.setNumThreads(1)
def read(p):return json.loads(Path(p).read_text())
def rows(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def ff(*args):return sp.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1',*args])
def sha(data):return hashlib.sha256(data).hexdigest()
def audio(p):return sha(ff('-i',p,'-map','0:a','-c:a','copy','-f','adts','-'))
def hashes(p):return [t.split(',')[-1].strip() for t in ff('-i',p,'-map','0:v','-f','framemd5','-').decode().splitlines() if not t.startswith('#')]
src='../89/89.mp4'
dst='92.mp4'
old,new=read('../89/source89.json'),read('source92.json')
assert set(old)==set(new)==set(map(str,range(3292,4555)))
changes=[int(f) for f in old if old[f]!=new[f]]
assert changes and all(3907<=f<=4112 or 4197<=f<=4246 for f in changes)
for p in ['lyrics.csv','base.py','ink_i1.py','finish_v4_1.py','feed.py','song.mp3','v27.lrc']:
 assert Path(p).read_bytes()==(Path('../89')/p).read_bytes(),p
for x,y in zip(rows('frames.csv'),rows('../89/frames.csv')):
 for k in x:
  if k not in ['key','hair_deg']:assert x[k]==y[k]
 if x['key'] and x['shot'] not in ['IV-g','IV-h','IV-i']:
  assert Path(x['key']).read_bytes()==(Path('../89')/x['key']).read_bytes()
assert len(list(Path('keys').glob('*/*.png')))==66
assert audio(src)==audio(dst)
sync=rows('sync.csv')
assert len(sync)==44 and all(int(t['lag'])==0 for t in sync)
summary=dict(source_changed=changes,aac_sha256=audio(dst),sync_min=min(float(t['corr']) for t in sync),sha89=sha(Path(src).read_bytes()),sha92=sha(Path(dst).read_bytes()))
assert summary['sha89']==read('../89/probe.json')['sha256'] and summary['sha92']==read('probe.json')['sha256']
for name in ['pre','post']:
 t=read(name+'.json')
 assert t['events']==read('../89/'+name+'.json')['events'] and t['black']==t['red']==t['hold_peak']==0 and t['max30']==1
 summary[name]={k:t[k] for k in ['events','black','red','hold_peak','max30']}
 for k in ['gold_pct','wide_pct']:summary[name][k]=max(float(row[k]) for row in rows(name+'.csv'))
a,b=map(hashes,[src,dst])
assert len(a)==len(b)==1263
c,d=map(cv.VideoCapture,[src,dst])
delta=[]
with open('compare.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','source_equal','md5_yuv89','md5_yuv92','decoded_changed_px_bgr','max_abs','mean_abs'])
 for i,(x,y) in enumerate(zip(a,b)):
  f=i+3292
  assert c.grab() and d.grab()
  stats=[0,0,0]
  if x!=y:
   diff=cv.absdiff(c.retrieve()[1],d.retrieve()[1])
   stats=[int(np.any(diff,axis=2).sum()),int(diff.max()),float(diff.mean())]
   delta.append([f,*stats])
  w.writerow([f,f not in changes,x,y,*stats])
summary['decoded_changed']=[t[0] for t in delta]
summary['decoded_outside_window']=[t for t in delta if not 3907<=t[0]<=4246]
Path('compare.json').write_text(json.dumps(summary,indent=2))
print(len(changes),len(delta),len(summary['decoded_outside_window']),summary['sync_min'])
