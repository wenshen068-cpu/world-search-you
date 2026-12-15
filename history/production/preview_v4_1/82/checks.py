import render as r,hashlib,json,csv
from pathlib import Path
import numpy as np
from PIL import Image
import subprocess as sp
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sha(a):return hashlib.sha256(a).hexdigest()
d={}
d['sources']={p:digest(p) for p in ['../76/76.mp4','../76/keys/III-j/F3291.png','F3291.png','decoded76.png','../../art_fill_v4_1/repair_R1_3_44/0004_master_r44.psd','../../acceptance/SIGN-DIAL/v002/source/dial.cjs','v27.lrc','song.mp3','render.py','base.py','82.mp4']}
assert d['sources']['F3291.png']==d['sources']['../76/keys/III-j/F3291.png']
rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
words=list(csv.DictReader(open('lyrics.csv',encoding='utf-8-sig')))
seq=[(i+3292,row['word']) for i,row in enumerate(rows) if row['word'] and (not i or row['word']!=rows[i-1]['word'])]
assert seq==[(int(t['估起F/画入']),t['词']) for t in words]
d['word_count']=len(seq)
d['keys']={}
for i,s in enumerate(r.shots):
 imgs=[Image.open(p).tobytes() for p in (Path('keys')/s['id']).glob('*.png')]
 d['keys'][s['id']]=len(set(map(sha,imgs)))
assert list(d['keys'].values())==[6]*11
d['alpha_790_420']={f:r.actor(r.pose(f)).getpixel((790-(14 if f>=3686 else 0),420))[3] for f in [3664,3686,3694]}
d['arc_gap_max_alpha']=max(r.art('d'+str(f)).getpixel((790,420))[3] for f in range(3686,3699))
d['hair_deg']={f:float(r.angle(f)) for f in [4009,4021,4034,4044,4049,4054,4088]}
d['freeze_source_unique']=len({sha(r.frame(f).tobytes()) for f in range(4449,4521)})
d['error_cover_rect_minus_slot']=(1243*623-230*165)/(1280*720)
d['core_uppercase_heights']={s:r.fx.stamp('E',s,r.N)[0].getchannel('A').getbbox()[3]-r.fx.stamp('E',s,r.N)[0].getchannel('A').getbbox()[1] for s in range(23,31)}
def ink(a):
 y=np.where(a[636:663,265:1015,1]>160)[0];return [int(y.min())+636,int(y.max())+636,int(np.ptp(y))+1]
d['P5_source']={f:ink(np.asarray(r.frame(f))) for f in [3855,3878,3905]}
d['P5_decoded']={}
hashes=set();maxmean=0
with sp.Popen(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i','82.mp4','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as proc:
 for f in range(3292,4555):
  raw=proc.stdout.read(1280*720*3);a=np.frombuffer(raw,np.uint8).reshape(720,1280,3)
  if 3855<=f<=3905:d['P5_decoded'][f]=ink(a)
  if 4449<=f<=4520:
   if f==4449:first=a
   hashes.add(sha(raw));maxmean=max(maxmean,float(r.cv.absdiff(first,a).mean()))
d['freeze_decoded_unique']=len(hashes);d['freeze_decoded_max_mean_abs_vs_first']=maxmean
for n in ['pre','post']:
 a=list(csv.reader(open('../76/'+n+'.csv')))[-29:]+list(csv.reader(open(n+'.csv')))[1:]
 events=[int(row[0]) for row in a if float(row[3])>=.25]
 d[n+'_events']=events
 assert min(np.diff(events))>=30
assert min(t[2] for t in d['P5_decoded'].values())>=16
Path('checks.json').write_text(json.dumps(d,indent=2))
print({k:v for k,v in d.items() if k not in ('sources','P5_decoded')})


