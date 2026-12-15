from pull_out import ex,ver,encode,pair
from violet_desk import job as r,out,leg
from sources import D,I,np,cv,readseg,json,sp
import time,hashlib
r.out=out
old=D/'06_Desk_R3'
baseline=(old/'06_RGB.mkv',5382)
movie=out/'06_RGB.mkv'
name=out.name+'/06_Memory_Only_R4'
def render():
 t=time.time()
 h=r.encoder(out/'desk_F5509-5534.mkv')
 try:
  for f in range(5509,5535):
   z=r.pu.composite(f);h.stdin.write(z.tobytes())
   if f in (5509,5515,5521,5524,5528,5530,5534):I.fromarray(z).save(out/f'foot{f}.png')
   if f%6==0:print('table',f,round(time.time()-t,1),flush=True)
 finally:h.stdin.close();assert h.wait()==0
def palette():
 # The master is only the real furniture and the lit floor. The jewel, pointer and captions are not baked in.
 z=r.pu.render(leg,5509)
 I.fromarray(z).save(out/'Table.png')
 for n in [40,80]:
  ref=np.array(I.open(old/f'Argon_desk_{n}.png'))
  b=r.expand(r.ink(r.reduce_plate(z,n)))
  I.fromarray(b).save(out/f'raw{n}.png')
  prior=np.asarray(I.open(out/'prior5509.png'))
  for what,pic in [('R2',prior),('R4',z)]:
   a=r.expand(r.ink(r.reduce_plate(pic,n)))
   print(what,n,pair(ref,a)['mae'],np.corrcoef(ref.mean(axis=2).ravel(),a.mean(axis=2).ravel())[0,1],flush=True)
 if (out/'raw40.png').exists():
  ims=[]
  for n in (80,40):
   for path in (old/f'Argon_desk_{n}.png',out/f'raw{n}.png'):
    ims.append(np.array(I.open(path)))
  r.board(dict(enumerate(ims)),2,512,'plate_comparison.jpg')
if __name__=='__main__':
 import sys
 if 'palette' in sys.argv:palette()
 if 'render' in sys.argv:render()

def finish():
 desk=np.array(I.open(out/'Table.png'))
 # Both previously locked chart stages are preserved byte for byte through F5495.
 # At 20px the desk's own structure is developed within each of these 40px parents.
 p=np.array(I.open(old/'Argon_desk_40.png'))[::20,::20].astype('f')
 end=r.reduce_plate(desk,20)
 levels={}
 for f,t,s,detail in [(5496,.24,13,.14),(5498,.45,11,.32),(5500,.67,9,.46),(5502,.83,8,.61),(5504,.94,6,.7),(5506,1.,4,.87),(5508,1.,2,1.)]:
  soft=r.reduce_plate(cv.GaussianBlur(desk,(0,0),s),20)
  value=p*(1-t)+t*(soft+(end-soft)*detail)
  levels[f]=r.expand(r.ink(value))
 def grid(f):return levels[max(j for j in levels if j<=f)].copy()
 r.pu.gridcut=grid
 encode(5483-5382)
 pcm=ex.music()
 w=ex.output(name,[(6,5382,5534)],pcm)
 h=r.encoder(movie)
 try:
  for f,z in readseg(baseline,5382,5508):
   if f>=5496:z=r.pu.composite(f)
   w.stdin.write(z.tobytes());h.stdin.write(z.tobytes())
  for f,z in readseg((out/'desk_F5509-5534.mkv',5509),5509,5534):
   w.stdin.write(z.tobytes());h.stdin.write(z.tobytes())
 finally:
  for enc in [w,h]:enc.stdin.close();assert enc.wait()==0
 print('encoded',flush=True)
def check():
 frames={};q={};before={}
 keep=[5382,5396,5420,5459,5467,5476,5479,5483,5484,5489,5490,5495,5496,5498,5500,5502,5504,5506,5508,5509,5515,5521,5528,5534]
 for (f,z),(fr,last) in zip(readseg((movie,5382),5382,5534),readseg(baseline,5382,5534),strict=True):
  assert f==fr
  if f<=5495:assert np.array_equal(z,last),f
  if f in keep:before[f]=last
  if 5496<=f<=5519:
   x,y,k=r.pu.stagepin(f)
   t,rad=r.pu.jewel(round(k));x,y=map(round,(x,y))
   mask=t[:,:,3]==255
   diff=pair(z[y-rad:y+rad,x-rad:x+rad],last[y-rad:y+rad,x-rad:x+rad])
   assert np.array_equal(z[y-rad:y+rad,x-rad:x+rad][mask],t[:,:,:3][mask]),f
  if f==5509:assert np.array_equal(z,np.array(I.open(out/'foot5509.png')))
 q['identical_to_R3_RGB']=[5382,5495]
 q['star_core_checked']=[5496,5519]
 for i,z in ver.probe(name,153):
  if 5382+i in keep:frames[5382+i]=z.copy()
 q['MP4']=ver.timeline[name]
 q['hinge']=pair(frames[5483],frames[5484])
 print(q,flush=True)
 assert q['hinge']['changed_pixels']==0
 r.board(frames,4,352,'decoded.jpg')
 b=I.new('RGB',(1280,4*360))
 for i,k in enumerate([5490,5502,5509,5534]):
  for j,z in enumerate([before[k],frames[k]]):
   b.paste(I.fromarray(z).resize((640,360),I.Resampling.LANCZOS),(640*j,360*i))
 b.save(out/'R3_R4.jpg',quality=96,subsampling=0)
 (out/'checks.json').write_text(json.dumps(q,indent=2))
if __name__=='__main__':
 if 'finish' in sys.argv:finish()
 if 'check' in sys.argv:check()
