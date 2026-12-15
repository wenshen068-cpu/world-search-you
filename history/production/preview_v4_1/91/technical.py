from render import *
import hashlib
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def px(a):return hashlib.sha256(a.tobytes()).hexdigest()
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
a=read('frames.csv');c=read('lyrics.csv');s=read('sync.csv')
assert len(a)==792 and len(c)==36 and len(s)==20
assert all(r['lag']=='0' for r in s)
assert all(len(list(Path('keys',x['id']).glob('*.png')))==6 for x in shots)
h=json.loads(Path('source91.json').read_text())
for row in a:
 f=int(row['F'])
 assert row['word']==word(f) and row['lyric']==shown(f)
 if row['key']:assert h[str(f)]==px(I.open(row['key']))
for j,r in enumerate(c):
 f=max(6221,int(r['display_in']))
 assert word(f)==r['word'] and all(r['word'] in a[i-6221]['lyric'].split() for i in range(f,int(r['display_last'])+1))
def src(f):
 z=frame(f);assert px(z)==h[str(f)];return np.array(z)
prev=np.array(I.open('../90/keys/VI-S9/F6220.png').convert('RGB'))
assert np.array_equal(prev[39:674],src(6221)[39:674])
assert len(set(px(src(f)[110:670,380:1010]) for f in range(6574,6592)))==1
assert len(set(px(src(f)[112:592,430:850]) for f in range(6869,6961)))==1
assert len(set(px(src(f)[45:632]) for f in (6633,6634)))==1
for f in (6596,6606,6634,6635):
 z=src(f)
 assert bool((z[580,760]==[102,67,131]).all())==(f!=6596)
for j,(l,r) in enumerate(windows):
 assert r-l+1==[22,22,23,23][j]
 assert sum(k['event']==f'SHARD_0{j+1}' for k in a)==r-l+1
for x,y in [(6470,6545),(6680,6750),(6895,6960)]:
 z={px(np.array(frame(i))[636:663,240:1040]) for i in range(x,y+1)}
 assert len(z)==1,(x,len(z))
z=src(7012)
for x,y,w,h0 in [(160,52,123,488),(0,540,1280,86)]:
 v=np.array(view())[y:y+h0,x:x+w];m=v[:,:,3]==255
 assert np.array_equal(z[y:y+h0,x:x+w][m],np.array(fx.clean(view()))[y:y+h0,x:x+w][m])
meta=json.loads(Path('probe.json').read_text());assert sha(out)==meta['sha256']
source=next(Path('../../../v27_pack').rglob('*.mp3'))
assert sha(source)==sha(song)==sha('../90/song.mp3')==sha('../85/song.mp3')==sha('../83/song.mp3')
files=[source,Path('../90/keys/VI-S9/F6220.png'),Path('../90/90.mp4'),Path('../../art_fill_v4_1/repair_R1_3_49/0007_master_r49.psd'),Path('../../art_fill_v4_1/repair_R1_3_42/0008_K01_ACTOR.png'),Path('../85/cache/window.png'),Path('v27.lrc'),Path('song.mp3'),Path('scene.py'),Path('render.py'),Path('prepare.py'),Path(out)]
r=dict(sha256={str(p):sha(p) for p in files},keys=30,frames=len(a),words=len(c),audio_tests=len(s),min_corr=min(float(t['corr']) for t in s),max_lag=0,source_delta_6220_6221_y39_673=0,listen_roi_delta=0,source_portrait_delta=0,prior_center_delta=0,shard_frames=[b-a+1 for a,b in windows],sill_latch_opaque_delta=0)
for k in ('pre','post'):
 data=json.loads(Path(k+'.json').read_text());assert data['max30']<=1 and data['black']==data['red']==0
 r[k]=dict(events=data['events'],max30=data['max30'],core_gold_max=max(i[1] for i in data['gold'].values()),wide_max=max(float(i['wide_pct']) for i in read(k+'.csv')),portrait_max=data['hold_peak'])
Path('technical.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),'utf8');print(r)
