from make import *
def snd(p):
 return np.frombuffer(ff('-i',p,'-map','0:a:0','-ac','1','-ar','44100','-f','f32le','-'),np.float32)
song=snd(FULL)
out={}
for name in (sys.argv[1:] or ['A21_Tracks','A21_Memories','A21_VI_context']):
 p=D/(name+'.mp4')
 audio=snd(p);cap=cv.VideoCapture(str(p));tests=[]
 with p.with_suffix('.csv').open() as fp:
  for line in csv.reader(list(fp)[1:]):
   t,te,s,e=map(int,line)
   a=song[s*1470:(e+1)*1470];b=audio[t*1470:(te+1)*1470]
   cc=round(float(np.corrcoef(a,b)[0,1]),5) if a.std()>1e-6 else None
   assert cc is None or cc>.97,(name,s,cc)
   assert cap.get(1)==t
   peak=0
   for f,im in enumerate(frames(FULL,s,e),s):
    ok,r=cap.read();assert ok
    diff=float(cv.absdiff(cv.cvtColor(r,cv.COLOR_BGR2RGB),np.asarray(im)).mean())
    peak=max(peak,diff)
    assert diff<3,(f,diff)
   tests.append([s,e,cc,round(peak,4)])
 assert not cap.grab()
 cap.release()
 out[name]=tests
 print(name,tests,flush=True)
(QC/('eight_check.json' if sys.argv[1:] else 'review_check.json')).write_text(json.dumps(out,indent=2))