"""Nonvisual regression tests for the six director notes."""
import render as r, numpy as np, json, csv, hashlib, subprocess
from pathlib import Path
from PIL import Image
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def data(p):return np.asarray(Image.open(p).convert('RGB'))
def rgb(f):return np.asarray(r.frame(f))
d={}
src=Path('../78')
d['baseline']={p.name:digest(p) for p in [src/k for k in ['78.mp4','render.py','base.py','side_layer.py','raw.png','song.mp3','v27.lrc','HANDOFF.md']]}
for k in ['raw.png','song.mp3','base.py','v27.lrc','dial.json','finish_v4_1.py','ink_i1.py',*Path('cache').glob('*.png')]:
 assert digest(k)==digest(src/k)
mask=Image.new('L',(1280,720))
r.ln(mask,[(460,540),(457,512),(462,479)],255,4)
for sign in (-1,1):
 r.poly(mask,[(461,499),(460+sign*24,497),(460+sign*35,473),(460+sign*10,480)],255,255)
m=np.asarray(mask)>0
a=data('../76/keys/III-j/F3291.png')
b=rgb(3292)
assert np.array_equal(a[m],b[m])
d['green_matched_px']=int(m.sum())
d['bud_bounds_exclusive']=mask.getbbox()
d['lock_bottom_inclusive']=r.pane(3836)[1]+r.pane(3836)[3]+3
d['finger_top_inclusive']=106+r.palm().getbbox()[1]
d['free_rows']=d['finger_top_inclusive']-d['lock_bottom_inclusive']-1
assert d['free_rows']>=16
d['profile_free_cols']=885-(405+408+4)
assert d['profile_free_cols']>0
d['pane_bottom_max']=max(y+h+3 for x,y,w,h in map(r.pane,range(3907,3963)))
assert d['pane_bottom_max']<=658
for f in range(3907,3963):
 x,y,w,h=r.pane(f)
 top=round(672-488*r.prog(f,3906,3944))
 assert x>=832 or y+h+4<=top
 ref=r.warm.copy();r.chrome(ref,f,'CALIBRATE')
 assert np.array_equal(np.array(r.fx.clean(ref))[674:],rgb(f)[674:])
d['clear_taskbar_frames']=56
d['max_dark_run_252']=0
for f in range(3966,4010):
 row=rgb(f)[252]
 runs=np.diff(np.flatnonzero(np.r_[True,row.max(axis=1)>95,True]))-1
 d['max_dark_run_252']=max(d['max_dark_run_252'],int(runs.max()))
assert d['max_dark_run_252']<350
assert np.array_equal(rgb(3699),rgb(3700)) and all(r.lineat(f)==None for f in range(3699,3703))
assert all(r.lineat(f)==5 for f in range(3907,3912)) and r.lineat(3912)==None
d['star_rgb_sha']=hashlib.sha256(rgb(3699).tobytes()).hexdigest()
d['same_keys_78']=[]
for p in sorted(Path('keys').glob('*/*.png')):
 f=int(p.stem[1:])
 if 3310<=f<=3698 or f>=4113:
  assert digest(p)==digest(src/p),p
  d['same_keys_78'].append(f)
d['F4554_png_sha']=digest('keys/IV-j/F4554.png')
assert 4554 in d['same_keys_78']
rows=lambda p:list(csv.DictReader(open(p,encoding='utf-8-sig')))
a,b=rows(src/'lyrics.csv'),rows('lyrics.csv')
assert len(a)==len(b)==58
assert [(v['词'],v['估起F/画入']) for v in a]==[(v['词'],v['估起F/画入']) for v in b]
d['unchanged_onsets']=len(b)
# Verify decoded seam independently from 76 video, including the rolling 30-frame window.
buf=subprocess.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-sseof','-1','-i','../76/76.mp4','-pix_fmt','rgb24','-f','rawvideo','-'])
tail=np.frombuffer(buf,np.uint8).reshape(-1,720,1280,3)
assert len(tail)>=30 and np.array_equal(tail[-1],data('decoded76.png'))
prev=r.luma(tail[-30]);events=[]
for f,im in enumerate(tail[-29:],3263):
 cur=r.luma(im)
 if (np.abs(cur-prev)>=.1).mean()>=.25:events.append(f)
 prev=cur
d['upstream_events']=events
d['stream_sha']=digest('80.mp4')
for stage in ('pre','post'):
 rr=rows(stage+'.csv')
 assert len(rr)==1263
 q=json.loads(Path(stage+'.json').read_text())
 assert q['black']==q['red']==0 and q['max30']<=1
 assert all(y-x>=30 for x,y in zip(events+q['events'],(events+q['events'])[1:]))
 for key in ['gold_pct','wide_pct']:
  d[stage+'_'+key]=max((float(z[key]),int(z['frame'])) for z in rr)
  assert d[stage+'_'+key][0]<=2
Path('regression.json').write_text(json.dumps(d,indent=2))
print(d)
