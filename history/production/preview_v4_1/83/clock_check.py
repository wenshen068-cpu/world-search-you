from scene import *
from datetime import datetime,timedelta
import hashlib
rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
assert len(rows)==766
assert Path('lyrics.csv').read_bytes()==Path('../81/lyrics.csv').read_bytes()
assert Path('anchors.json').read_bytes()==Path('../81/anchors.json').read_bytes()
assert clock(5400)=='00:00:00'
assert np.array_equal(np.array(up),np.array(I.open('keys/V-a/F4555.png')))
for f in range(4559,4576):
 # The source rectangle must contain the full original word at the original cue.
 b=I.new('RGB',(1280,720),K)
 txt(b,246,364,'If',46,W)
 roi=(239,338,299,391)
 assert frame(f).crop(roi).tobytes()==fx.clean(b).crop(roi).tobytes(),f
refs={}
for sec in range(31,58):
 t=f'23:59:{sec:02}'
 z=I.new('RGB',(208,32),N)
 tx(z,105,16,'12.14 '+t,24,W)
 refs[t]=np.array(z.convert('L'))[3:29,3:206].astype('f')
times=list(refs);templates=np.stack(list(refs.values()))
hits=[];samples={}
with sp.Popen(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i','83.mp4','-an','-vf','crop=208:32:1038:680,format=gray','-f','rawvideo','-'],stdout=sp.PIPE) as p:
 for f,row in enumerate(rows,4555):
  t=(datetime(2000,1,1,23,57)+timedelta(seconds=f//30)).strftime('%H:%M:%S')
  assert t==row['SYS_CLK']
  px=np.frombuffer(p.stdout.read(208*32),np.uint8).reshape(32,208)[3:29,3:206]
  if row['clock_layer']=='bar':
   errs=np.mean(abs(templates-px),axis=(1,2))
   assert times[errs.argmin()]==t,(f,t,times[errs.argmin()])
   hits.append(float(errs.min()));samples.setdefault(t,f)
 assert not p.stdout.read()
assert p.returncode==0
data=dict(video=hashlib.sha256(Path('83.mp4').read_bytes()).hexdigest(),formula_frames=len(rows),decoded_visible=len(hits),max_gray_MAE=max(hits),first_visible=samples,upstream_source_equal=True,If_full_glyph_frames=[4559,4575],lyrics_and_anchors_identical=True)
Path('clock.json').write_text(json.dumps(data,indent=2))
print(data)

