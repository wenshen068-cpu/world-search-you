from pathlib import Path
import csv,hashlib,json,subprocess as sp,cv2 as cv,numpy as np
cv.setNumThreads(1)
def read(p):return json.loads(Path(p).read_text())
def rows(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def ff(*args):return sp.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1',*args])
def sha(data):return hashlib.sha256(data).hexdigest()
def audio(p):return sha(ff('-i',p,'-map','0:a','-c:a','copy','-f','adts','-'))
def hashes(p):return [t.split(',')[-1].strip() for t in ff('-i',p,'-map','0:v','-f','framemd5','-').decode().splitlines() if not t.startswith('#')]
src='../84/84.mp4'
dst='85.mp4'
old,new=read('baseline.json'),read('source85.json')
assert set(old)==set(new)==set(map(str,range(3292,4555)))
changes=[int(f) for f in old if old[f]!=new[f]]
assert changes==[4103,*range(4106,4113)]
for row in rows('tremor.csv'):
 assert old[row['F']]==row['sha84'] and new[row['F']]==row['sha85']
for p in ['frames.csv','lyrics.csv','base.py','ink_i1.py','finish_v4_1.py','feed.py','crown.py','song.mp3',*map(str,Path('keys').glob('*/*.png'))]:
 assert Path(p).read_bytes()==(Path('../84')/p).read_bytes(),p
assert len(list(Path('keys').glob('*/*.png')))==66
assert audio(src)==audio(dst)
sync=rows('sync.csv')
assert len(sync)==44 and all(int(t['lag'])==0 for t in sync)
summary=dict(source_changed=changes,aac_sha256=audio(dst),sync_min=min(float(t['corr']) for t in sync),sha84=sha(Path(src).read_bytes()),sha85=sha(Path(dst).read_bytes()))
assert summary['sha84']==read('../84/probe.json')['sha256'] and summary['sha85']==read('probe.json')['sha256']
for name in ['pre','post']:
 t=read(name+'.json')
 assert t['events']==read('../84/'+name+'.json')['events'] and t['black']==t['red']==t['hold_peak']==0 and t['max30']==1
 summary[name]={k:t[k] for k in ['events','black','red','hold_peak','max30']}
 for k in ['gold_pct','wide_pct']:summary[name][k]=max(float(row[k]) for row in rows(name+'.csv'))
a,b=map(hashes,[src,dst])
assert len(a)==len(b)==1263
c,d=map(cv.VideoCapture,[src,dst])
delta=[]
with open('compare.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','source_equal','md5_yuv84','md5_yuv85','decoded_changed_px_bgr','max_abs','mean_abs'])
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
summary['decoded_outside_window']=[t for t in delta if not 4103<=t[0]<=4112]
Path('compare.json').write_text(json.dumps(summary,indent=2))
print(summary)
