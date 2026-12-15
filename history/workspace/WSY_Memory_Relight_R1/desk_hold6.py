"""VI memory 06 only. Match the two coarsest levels on either side of the change of scene."""
from pull_out import ex,ver,encode,pair
import pull6 as r
from sources import D,I,np,cv,readseg,json,sp
import hashlib
prev=r.movie
out=D/'06_Desk_R3'
out.mkdir(exist_ok=True)
r.out=out
name=out.name+'/06_Memory_Only_R3'
rgb=out/'06_RGB.mkv'
def build():
 grid=r.mosaic()
 # Reuse the actual 16x9 chart and 32x18 chart. Strip only the transient caret from the 40px grid.
 fine=grid(5479)
 assert np.array_equal(fine[:,694:698][307:386],np.broadcast_to([166,106,247],(79,4,3)))
 fine[307:386,694:698]=fine[307:386,688:689]
 coarse=grid(5483)
 for layer,n in [(coarse,80),(fine,40)]:
  assert np.array_equal(layer,r.expand(layer[::n,::n]))
  layer.flags.writeable=False
  I.fromarray(layer).save(out/f'Argon_desk_{n}.png')
 # Make the inherited 40px colours the local starting colour of all four 20px children.
 # Each pair of frames is a held drawing. Resolve on the original "you" exposure.
 p=fine[::20,::20].astype('f')
 target=grid(5496)[::20,::20].astype('f')
 stages={5484:coarse,5490:fine}
 for f,gain in [(5496,.14),(5498,.36),(5500,.62),(5502,.85)]:
  stages[f]=r.expand(r.ink((1-gain)*p+gain*target))
 stages[5504]=grid(5496)
 stages[5506]=grid(5502)
 stages[5508]=grid(5506)
 def held(f):
  return stages[max(j for j in stages if j<=f)].copy()
 r.pu.gridcut=held
 report={'matching_backgrounds':{},'time_range':[5382,5534]}
 for n,left,right,last,layer in [(80,5483,5484,5489,coarse),(40,5479,5490,5495,fine)]:
  assert all(np.array_equal(held(t),layer) for t in range(right,last+1))
  report['matching_backgrounds'][n]=dict(outgoing=left,returning=[right,last],dimensions=[1280//n,720//n],sha256=hashlib.sha256(layer).hexdigest())
 chosen=[5471,5476,5479,5480,5483,5484,5486,5489,5490,5495,5496,5498,5500,5502,5504,5506,5508,5509]
 frames={}
 h=r.encoder(rgb)
 encode(5483-5382)
 music=ex.music()
 v=ex.output(name,[(6,5382,5534)],music)
 try:
  for f,z in readseg((prev,5382),5382,5534):
   if 5484<=f<=5508:z=r.pu.composite(f)
   if f in chosen:frames[f]=z
   h.stdin.write(z.tobytes())
   v.stdin.write(z.tobytes())
 finally:
  for enc in (h,v):enc.stdin.close();assert enc.wait()==0
 print('encoded',flush=True)
 r.board(frames,3,384,'desk_sequence.jpg')
 def compare(frames):
  comparisons={}
  for n,old,a,b in [(80,5483,5484,5489),(40,5479,5490,5495)]:
   rows=[]
   for t in range(a,b+1):
    ref=frames[old];z=frames[t]
    diff=cv.absdiff(ref,z)
    whole=pair(ref,z)
    diff[220:535,494:800]=0
    diff[592:696,466:815]=0
    rows.append(dict(frame=t,whole_frame=whole,background_max=int(diff.max()),background_mae=float(diff.mean())))
   comparisons[n]=rows
  return comparisons
 raw={}
 ref=readseg((prev,5382),5382,5534)
 for (f,z),(fr,zr) in zip(readseg((rgb,5382),5382,5534),ref,strict=True):
  assert fr==f
  if f<=5484 or f>=5508:assert np.array_equal(z,zr),f
  if 5479<=f<=5495:raw[f]=z
 report['rgb']=compare(raw)
 assert all(t['background_max']==0 for grp in report['rgb'].values() for t in grp)
 assert np.array_equal(raw[5483],raw[5484])
 decoded={}
 for i,z in ver.probe(name,153):
  f=5382+i
  if 5479<=f<=5510 or f in [5382,5396,5420,5459,5471,5476,5534]:decoded[f]=z.copy()
 report['mp4']=compare(decoded)
 report['timing']=ver.timeline[name]
 assert np.array_equal(decoded[5483],decoded[5484])
 for n in (80,40):
  j=report['mp4'][n]
  print('grid',n,'maximum background MAE',max(t['background_mae'] for t in j),'whole frame MAE',max(t['whole_frame']['mae'] for t in j),flush=True)
 r.board({f:decoded[f] for f in [5483,5484,5479,5490]},2,576,'matching_frames.jpg')
 r.board({f:decoded[f] for f in [5382,5396,5420,5459,5471,5476,5483,5489,5490,5495,5496,5498,5500,5502,5504,5506,5508,5509,5510,5534]},4,320,'decoded.jpg')
 (out/'checks.json').write_text(json.dumps(report,indent=1))
if __name__=='__main__':build()
