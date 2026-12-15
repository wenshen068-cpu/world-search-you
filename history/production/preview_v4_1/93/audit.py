from scene import *
from hashlib import sha256
import datetime
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def table(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def dump(p,z):Path(p+'.json').write_text(json.dumps(z,indent=2,ensure_ascii=False),'utf8')
def code(f):return frame(f).crop((259,530,1021,598)).tobytes()
cert=code(6095)
assert all((code(f)==cert)==(6095<=f<=6136) for f in range(6094,6138))
assert all(clock(f)==(datetime.datetime(2020,12,14,23,57)+datetime.timedelta(seconds=f//30)).strftime('%H:%M:%S') for f in range(5321,6221))
assert frame(5321).tobytes()==up.tobytes()
assert sha('F5320.png')==sha('../83/keys/V-k/F5320.png')
assert sha('song.mp3')==sha(next((P.parent/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3')))
assert frame(6220).tobytes()==I.open('F6220.png').tobytes()==I.open('../91/F6220.png').tobytes()
assert len({frame(f).crop((150,148,1114,241)).tobytes() for f in [6219,6220]})==1
assert frame(5476).tobytes()==frame(5477).tobytes()
assert np.all(np.asarray(frame(5478))==[20,25,40])
with open('chase.csv','w',newline='') as file:
 w=csv.writer(file);w.writerow(['frame','cursor_x','cursor_y','paw_x','paw_y','gap','ink_x','ink_y'])
 for f in range(5799,5891):
  x,y,u,v=track(f);g=hypot(u-x,v-y)
  if f>=5879:assert 4<=g<=6
  w.writerow([f,x,y,u,v,g,u+114,v+55])
x,y,u,v=track(5822)
for f,r in zip([5822,5824,5836,5848],[(-68,0,0,0),(-62,8,0,0),(-26,56,6,32),(16,112,16,88)]):
 a,b,c,d=track(f);assert (a-u,b-v,c-u,d-v)==r
x,y=1020,268
z=np.asarray(frame(5890))[y-7:y+8,x-7:x+8];yy,xx=np.where(np.all(z==[25,30,48],axis=2))
assert (xx.mean(),yy.mean())==(7,7)
dump('anchors',dict(P_STAIN_SCREEN_XY=[x,y],sample=5890,scope='L-Paper to IX-1f L-Glass',slots=X,slots_y=386,LOCK_MUSHROOM_S3=dict(old=[420,260],scale=1.05,to=[640,380],source_rect=[-189.524,-101.905,1029.524,583.81]),sill=dict(old=[790,420],shift=[-150,-40]),leg=dict(old=[968,509],to=[640,380]),ANCHOR_PAW_FIRST=dict(old=[340,480],to=[640,380],span=68),D8_08=-.5,buckets=[[360,194],[920,194]],radii=[176,34],cursor=[640,380],velocity=0))
rows=table('frames.csv')
counts={}
for s in shots:
 n=s['id'];sub=[r for r in rows if r['shot']==n];assert len(sub)==s['frames']
 paths=[r for r in sub if r['key']];assert len(paths)==6
 for r in paths:assert frame(int(r['F'])).tobytes()==I.open(r['key']).tobytes(),r['key']
 counts[n]=len({sha(r['key']) for r in paths})
assert min(counts.values())==6,counts
assert all(r['SYS_CLK']==clock(int(r['F'])) and r['clock_layer']==clock_layer(int(r['F'])) for r in rows)
m=table('sync.csv');assert len(m)==36 and all(int(r['lag'])==0 for r in m)
pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','frame=pts','-of','json','93.mp4']))['frames']
assert [x['pts'] for x in pts]==[512*i for i in range(900)]
a=json.loads(Path('probe.json').read_text());assert a['sha256']==sha('93.mp4')
assert I.open('keys/VI-S9/F6220.png').tobytes()==I.open('F6220.png').tobytes()
z=I.open('../91/keys/VII-a/F6221.png')
assert z.crop((0,39,1280,674)).tobytes()==frame(6220).crop((0,39,1280,674)).tobytes()

files=['song.mp3','v27.lrc','F5320.png','F6220.png','93.mp4','scene.py','render.py','ui.py','base.py','frames.csv','lyrics.csv','../76/flight.png','../76/cache/paw.png','../../acceptance/SIGN-DIAL/v002/vectors/A.svg','../../art_fill_v4_1/repair_R1_3_37/CAT_T send_violet_R37.png']+[f'../../art_fill_v4_1/repair_R1_3_43/0006_K{i}_RGBA.png' for i in range(1,5)]+[r['key'] for r in rows if r['key']]
files+=['printwork.py','layers.cjs','vocals.csv','arms.svg','arms.png','build.cjs','contrast.py','contrast93.csv','contrast90.csv','contrast_source.csv','focus.py','focus.json','F5890-6071.mp4','ledger.py','audit.py','mechanics.py','join.py','changes.csv','mechanics.json','join.json','../74/cache/plate2x.png','../74/cache/hook.png','../../art_fill_v4_1/repair_R1_3_37/CAT_master_r37.psd','../../acceptance/film_qa_v4_1/55/90_VI/REVIEW.md','../../reports/QA_92_90_91_director.md']+['parts/'+n+'.png' for n in parts]
files += sorted(str(p) for p in Path('focus').glob('F*.png'))
assert len(list(Path('focus').glob('F*.png')))==31
for p in Path('focus').glob('F*.png'):
 f=int(p.stem[1:])
 assert sha256(I.open(p).tobytes()).hexdigest()==table('rgb.csv')[f-5321]['sourceRGB_sha256']
dump('hashes',{p:sha(p) for p in files})
dump('audit',dict(video=sha('93.mp4'),aac_samples_per_channel=1323000,source_samples=[5321*1470,6221*1470],max_lag=0,min_corr=min(float(r['corr']) for r in m),pts_count=len(pts),keys_recomputed=counts,code_identical_frames=42,words=len(table('lyrics.csv')),upstream_rgb=True,downstream_copy=True,ink=[x,y],clock_rows=len(rows)))
print(Path('audit.json').read_text())
