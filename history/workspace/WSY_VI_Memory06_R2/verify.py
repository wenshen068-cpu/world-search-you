"""Checks the new (not the A21) movie. All frame intervals inclusive."""
from sixth import *
from scipy.signal import correlate, correlation_lags
def ffprobe(p):
 return json.loads(sp.check_output(['ffprobe','-loglevel','error','-of','json','-show_streams',str(p)]))['streams']
def pcm(p):
 a=sp.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','44100','-f','f32le','pipe:1'])
 return np.frombuffer(a,dtype='f').reshape(-1,2)
def clipinfo(name,n,ref):
 p=OUT/name
 v,a=ffprobe(p)
 assert int(v['nb_frames'])==n and (v['width'],v['height'])==(1280,720)
 assert v['r_frame_rate']=='30/1' and abs(float(a['duration'])-n/30)<.001
 x=pcm(p)[:n*1470];y=pcm(A/'parts'/ref)[:n*1470]
 assert x.shape==y.shape==(n*1470,2)
 stats=[]
 for j in range(2):
  c=correlate(x[:,j],y[:,j],mode='full',method='fft')
  peak=int(np.argmax(c)-(len(x)-1))
  r=float(np.corrcoef(x[:,j],y[:,j])[0,1])
  stats.append([peak,round(r,6)])
  assert peak==0 and r>.96
 return {'file':name,'frames':n,'seconds':n/30,'lr_lag_samples_and_correlation':stats,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def reader(p):
 cap=cv.VideoCapture(str(p))
 while True:
  ok,im=cap.read()
  if not ok:break
  yield cv.cvtColor(im,cv.COLOR_BGR2RGB)
 cap.release()
q={'scope':[5382,5534],'presentations':[clipinfo('M06_R2_context_F5321-5623.mp4',303,'A21_VI_context.wav'),clipinfo('M06_R2_F5382-5534.mp4',153,'A21_A_VI.wav')]}
m=OUT/'M06_R2.mkv'
last=None;flips=[];errs=[];forbids=[];f=5381
t,r=tile(68,0,False);a=np.asarray(t);mask=a[:,:,3]==255
ps=np.asarray(a[:,:,:3],int)[mask];star_err=[];purple=[]
for f,p in enumerate(reader(m),5382):
 assert p.shape==(720,1280,3)
 if f<5518:
  d=load_at(f)
  v=p[Y0-r+d:Y0+r+d,X0-r:X0+r][mask]
  if np.max(abs(ps-v))>0:star_err.append(f)
 if 5471<=f<=5508:
  w=phase(f)[1]
  # Everything outside the star, cursor, thin line, lyrics must consist of solid cells.
  roi=p.reshape(720//w,w,1280//w,w,3).transpose(0,2,1,3,4)
  red=(roi!=roi[:,:,:1,:1,:]).any(axis=(2,3,4))
  yy,xx=np.indices(red.shape)
  def overlap(x1,y1,x2,y2):return ((xx+1)*w>x1)&(xx*w<x2)&((yy+1)*w>y1)&(yy*w<y2)
  red&=~(overlap(575,280,705,523)|overlap(347,580,921,661))
  if 5476<=f<=5479:
   if red.any():purple.append(f)
   red&=~overlap(991,302,1002,380)
  if red.any():errs.append(f)
 if ((p[:,:,0]==225)&(p[:,:,1]==68)&(p[:,:,2]==92)).any():forbids.append(f)
 g=cv.cvtColor(p,cv.COLOR_RGB2GRAY)
 if last is not None:flips.append((round(float(cv.absdiff(g,last).mean()),3),f))
 last=g
q.update({'master_decoded_frames':f-5381,'master_sha256':hashlib.sha256(m.read_bytes()).hexdigest(),'star_opaque_pixels':int(mask.sum()),'star_mismatch_excluding_pullback':star_err,'nonuniform_grid_frames_excluding_overlays':errs,'caret_frames':purple,'forbidden_rgb_frames':forbids,'strongest_luma_changes':sorted(flips,reverse=True)[:10]})
assert f==5534 and not errs and not star_err and purple==[5476,5477,5478,5479]
# Compare new scene vs context timestamps. Inspect adjacent source frames for shifted splice.
r1=reader(OUT/'M06_R2_F5382-5534.mp4')
r2=reader(OUT/'M06_R2_context_F5321-5623.mp4')
base=cv.VideoCapture(str(SRC));base.set(1,5321)
c=[];b=[];ss={}
for f in range(5321,5624):
 im=next(r2);ok,orig=base.read();assert ok
 dst=c if 5382<=f<=5534 else b
 ref=next(r1) if 5382<=f<=5534 else cv.cvtColor(orig,cv.COLOR_BGR2RGB)
 mae=float(cv.absdiff(im,ref).mean());dst.append(mae)
 if f in (5381,5382,5534,5535):ss[f]=round(mae,4)
base.release()
q.update({'max_mae_between_context_and_short':round(max(c),4),'max_mae_between_context_handles_and_A21':round(max(b),4),'splice_mae':ss})
print(json.dumps(q,indent=2));(OUT/'validation.json').write_text(json.dumps(q,indent=2),encoding='utf8')
assert max(c)<3 and max(b)<3 and not forbids
