from scene import *
import hashlib
from itertools import chain
report={}
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
report['sha256']=digest('83.mp4')
for n in ['lyrics.csv','anchors.json','song.mp3','v27.lrc']:
 assert digest(n)==digest('../81/'+n)
assert Path('frames.csv').read_text('utf-8-sig').splitlines()[0]==Path('../81/frames.csv').read_text('utf-8-sig').splitlines()[0]
def rows(p):
 for r in csv.DictReader(open(p,encoding='utf-8-sig')):
  del r['key'];yield r
assert list(rows('frames.csv'))==list(rows('../81/frames.csv'))
report['timeline_except_key_paths_identical_81']=True
for f in range(4914,4972):
 xs,ws,n=layout(f)
 assert n==sum(f>=k for k in [4926,4934,4947,4960])
 for i in range(3):assert xs[i+1]-xs[i]>(ws[i]+ws[i+1])/2
 assert all(w>=88 for w in ws)
 if n:assert xs[2]-xs[1]-88>=30*n
 if f>=4956:assert (xs[1],xs[3],Y)==(560,880,386)
assert layout(4910)[0]==X
report['accordion']={f:layout(f) for f in [4910,4914,4921,4926,4934,4947,4956,4960,4971]}
for f in range(5088,5094):
 u=[0,.42,.86][(f-5058)%6//2];x=round(576-79*(5+u))+17
 w=round(390-48*u)
 z=leaf(5).resize((w,455),L)
 roi=(round(138*w/329),144,round(300*w/329),306)
 assert fx.clean(z).crop(roi).tobytes()==frame(f).crop(tuple(a+d for a,d in zip(roi,(x,138,x,138)))).tobytes()
report['hook_unoccluded']=[5088,5093]
for f in range(5192,5210):
 b=old.copy();chrome(b,f,'QUERY',True)
 for roi in [(0,674,1280,720),(0,0,1280,39)]:
  assert frame(f).crop(roi).tobytes()==fx.clean(b).crop(roi).tobytes(),f
report['chrome_intact']=[5192,5209]
for lo,hi in [(4655,4690),(5125,5165)]:
 roi=(411,636,869,663)
 assert len({frame(f).crop(roi).tobytes() for f in range(lo,hi+1)})==1
 cmd=['ffmpeg','-v','error','-threads','1','-filter_threads','1','-i','83.mp4','-an','-vf',f'trim=start_frame={lo-4555}:end_frame={hi-4554},setpts=PTS-STARTPTS,format=gray,crop=458:27:411:636','-f','rawvideo','-']
 a=np.frombuffer(sp.check_output(cmd),np.uint8).reshape(hi-lo+1,27,458)
 err=np.abs(a.astype(int)-a[0]);assert err.max()<80
 report[str(lo)]=dict(end=hi,source_identical=True,decoded_max_difference=int(err.max()))
for p in Path('cache').glob('*.png'):assert digest(p)==digest(Path('../81')/p)
Path('checks.json').write_text(json.dumps(report,indent=2))
print(report)

