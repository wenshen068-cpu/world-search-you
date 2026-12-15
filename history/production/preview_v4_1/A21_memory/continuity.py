"""Check the published review copy itself, including both sides of splice points."""
from make import *
def inspect():
 info=json.loads((D/'sources.json').read_text())
 runs=info['runs_inclusive']
 vr=cv.VideoCapture(str(FULL));vs=cv.VideoCapture(str(BASE))
 if not (vs.isOpened() and vr.isOpened()):raise IOError()
 proof=set([0,72,76,77,79,80,84,85,5479,5480,5509,7810,8413,8414,8426])
 for s,e,n in runs:proof.update([s-1,s,e,e+1])
 samples=[];prev=None;prevf=-2;extras=[]
 decoded=0;unchanged=0;maxdiff=0
 chart={}
 for f in range(8857):
  assert vs.grab() and vr.grab(),f
  clip=next((n for s,e,n in runs if s<=f<=e),0)
  changed=any(s<=f<e and t for s,e,t in info['groups_end_exclusive'])
  decoded+=1

  r=vr.retrieve()[1]
  if not clip:
   d=cv.absdiff(vs.retrieve()[1],r)
   mean=float(d.mean())
   if changed:extras.append((f,round(mean,3)))
   else:assert not np.any(d),f
   unchanged+=1;maxdiff=max(maxdiff,mean)
  if f in proof or 8414<=f<=8426:
   p=r[298:386,993:998,::-1].astype('int16')
   chart[f]=[int(x) for x in np.median(p,axis=(0,1))]
   if 8414<=f<=8426 or f==0:
    assert np.max(np.abs(np.asarray(chart[f])-[156,106,247]))<18,(f,chart[f])
  a=cv.resize(cv.cvtColor(r,cv.COLOR_BGR2GRAY),(320,180),interpolation=cv.INTER_AREA)
  if prevf==f-1:samples.append([f,clip,round(float(cv.absdiff(a,prev).mean()),3),round(float(a.mean()-prev.mean()),3)])
  prev=a;prevf=f
 vr.release();vs.release()
 with (QC/'motion.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['frame','edit_id','mean_absolute_delta','signed_luma_delta']);w.writerows(samples)
 data={'decoded':decoded,'source_checks':unchanged,'max_reencoded_MAE':round(maxdiff,4),'top_deltas':sorted(samples,key=lambda a:-a[2])[:15],'decoded_line_rgb_median':chart,'unchanged_reencoded_frames':len(extras)}
 (QC/'continuity.json').write_text(json.dumps(data,indent=2))
 print(list(data.items())[:4],flush=True)
if __name__=='__main__':inspect()
