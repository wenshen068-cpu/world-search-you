from render import *
import hashlib,itertools,pairs
from scipy.signal import correlate
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def read(p):return json.loads(Path(p).read_text('utf8'))
oldhash=read('../88/source88.json');newhash=read('source91.json')
def intervals(f):
 return [[g[0],g[-1]] for _,v in itertools.groupby(f,lambda i,c=itertools.count():i-next(c)) if (g:=list(v))]
def coded(p):
 return sha(sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-c','copy','-f','adts','-']))
def samples(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
def decoded(p):
 with sp.Popen(['ffmpeg','-v','error','-threads','2','-i',p,'-map','0:v','-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=sp.PIPE) as process:
  for i in range(792):yield np.frombuffer(process.stdout.read(1382400),np.uint8)
  assert not process.stdout.read()
 assert not process.returncode
def bounds(f):
 if f<=6229:return 'P0-67'
 if 6486<=f<=6538:return 'P2-01'
 if 6560<=f<=6632:return 'P1-01'
 if 6675<=f<=6868:return 'P1-02'
 return ''
a=coded(out);assert a==coded('../88/88.mp4')
start,end=6205,6247
z=np.concatenate([samples('../90/90.mp4')[(start-5321)*1470:900*1470],samples(out)[:(end-6221)*1470]])
ref=samples('song.mp3')[start*1470:end*1470];corr=[]
for x,y in zip(z.T,ref.T):
 x=x.astype(float);y=y.astype(float);r=correlate(x,y,method='fft')/(np.linalg.norm(x)*np.linalg.norm(y))
 assert r.argmax()==len(y)-1 and r.max()>.99
 corr.append(r.max())
import wave
with wave.open('seam.wav','wb') as o:
 o.setparams((2,2,44100,0,'NONE',''));o.writeframes((z.clip(-1,1)*32767).astype('<i2').tobytes())
changed=[];decoded_diff=[];peak=0
with open('diff.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['F','scope','source_changed','decoded_yuv_max','decoded_yuv_MAE','source_sha'])
 for f,(x,y) in enumerate(zip(decoded('../88/88.mp4'),decoded(out),strict=True),6221):
  d=cv.absdiff(x,y);mx=int(d.max());diff=oldhash[str(f)]!=newhash[str(f)]
  if diff:
   assert bounds(f),f
   changed.append(f)
  if mx:decoded_diff.append(f)
  if not bounds(f):peak=max(mx,peak)
  w.writerow([f,bounds(f),int(diff),mx,round(d.mean(),6),newhash[str(f)]])
assert changed and not any(i>=6869 for i in changed)
prev=rows('../90/frames.csv');now=rows('frames.csv')
assert all(r['word']=='' for r in prev[-7:]+now[:6])
assert [x['word'] for x in now[6:22]]==['Each']*15+['one']
for f in (6214,6220,6221):
 z=I.open(('../90/keys/VI-S9/' if f<=6220 else 'keys/VII-a/')+f'F{f}.png')
 assert len(z.crop((589,611,692,650)).getcolors())==1
for f in range(6222,6228):
 q=prog(f,6221,6229);y=round(630-546*q);w=round(104+820*q)
 z=frame(f);assert sha(z.tobytes())==newhash[str(f)]
 n=len(z.crop((640-w//2+2,y-19,640+w//2-2,y+20)).getcolors(20000))
 assert (n==1)==(f<6227),(f,n)
# read back encoded Y planes over both sides of the seam
def lumas(p,count):
 a=sp.check_output(['ffmpeg','-v','error','-sseof','-1','-i',p,'-vf','crop=98:34:592:614,extractplanes=y','-f','rawvideo','-'])
 return np.frombuffer(a,np.uint8).reshape(-1,34,98)[-count:]
assert np.ptp(lumas('../90/90.mp4',7))<16
with open('knock.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['F','width','height','art_x','art_y','bucket_x','bucket_y','base_minor_radius','tip_x','tip_y','gap_to_center','cross'])
 for f in range(6574,6627):
  n,t,x,y,k,tip,lift=knock.state(f)
  scale=knock.S/724
  v=[knock.X+x*scale,knock.Y+y*scale,(17+58*t)*scale,knock.X+tip[0]*scale,knock.Y+tip[1]*scale,hypot(x-tip[0],y-tip[1])*scale]
  if f in (6596,6606):assert v[3:]==[760,580,0]
  if 6602<=f<=6605:assert v[-1]>0
  w.writerow([f,knock.S,knock.S,knock.X,knock.Y,*[round(x,2) for x in v],int(f>=6606)])
with open('gestures.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['F','quadrant','row','copy','phase','face_pair_rgb_sha256','back_window'])
 for f in range(6697,6869):
  for g,(a0,e) in enumerate(windows):
   for j in range(4):
    for col in range(2):
     t=pairs.key(g,j,col,min(f,6841))
     w.writerow([f,g+1,j+1,col+1,t,sha(pairs.stage(g,j,t).tobytes()),int(a0<=f<=e)])
r=dict(source_changed=len(changed),source_equal=792-len(changed),source_ranges=intervals(changed),decoded_ranges=intervals(decoded_diff),decoded_outside_scope_peak=peak,seam_audio_corr=corr,seam_audio_lag=0,aac_same_as_88=a,zero_ink=[6214,6226],first_each=6227,one=6242)
Path('delta.json').write_text(json.dumps(r,indent=2));print(r)
