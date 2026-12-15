from release import *
from hashlib import sha256
def pcm(src):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(src),'-map','0:a','-f','f32le','-ac','2','-ar','44100','-']),'f4')
def frames(src,n):
 p=sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',str(src),'-an','-filter_threads','2','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24' if str(src).endswith('mp4') else 'format=rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 for i in range(n):
  a=p.stdout.read(720*1280*3)
  assert len(a)==720*1280*3
  yield np.frombuffer(a,np.uint8).reshape(720,1280,3)
 assert not p.stdout.read(1) and p.wait()==0
ref=pcm(song)[first*2940:(last+1)*2940]
records={}
sc=load_original()[0].sc
h=sc.clear();sc.pointer(h,420,560,18,.92);pointer=np.asarray(h)[:,:,3]==255
assert pointer.sum()>900
lock=hair(8405);solid=lock[:,:,3]==255;assert solid.sum()>300
original={}
phases=[8348,8366,8379,8386,8392,8398,8405,8414]
contact=I.new('RGB',(4*320,2*180))
both=I.new('RGB',(3*414,2*320))
for light,name in branches.items():
 mp4=name+'.mp4'
 rec=records[name]={}
 audio=pcm(mp4)[:ref.size]
 rec['correlation']=float(np.corrcoef(audio,ref)[0,1]);assert rec['correlation']>.99
 rec['audio_sha256']=sha256(audio).hexdigest();rec['frames']=0
 hairlock=[];ptr=[];holds=[];errors=[];decodedstate={}
 for f,(a,z) in enumerate(zip(frames(name+'_RGB.mkv',154),frames(mp4,154),strict=True),first):
  rec['frames']+=1
  ptr.append(sha256(a[pointer].tobytes()).hexdigest())
  if f>=8405:
   assert np.array_equal(lock,hair(f))
   local=a[294:390,985:1017]
   if f==8405:local0=local.copy()
   assert cv.absdiff(local,local0).max()<=1
   hairlock.append(sha256(local[solid].tobytes()).hexdigest())
   if f<8414:holds.append(a[335:340,956:961].tolist())
   decodedstate[f]=float(cv.mean(z[336:339,957:960])[1])
  errors.append(round(float(cv.absdiff(a,z).mean()),4))
  if f in phases and light:
   tile=I.fromarray(z[256:436,780:1100]);original[f]=np.array(tile)
   i=phases.index(f)
   contact.paste(tile,(320*(i%4),180*(i//4)))
  if f in (8348,8379,8392):
   both.paste(I.fromarray(z[174:494,672:1086]),(414*(8348,8379,8392).index(f),0 if not light else 320))
  if f==8348 and light:save('Light_Still.png',z)
  if f==8414 and light:save('Rest_Still.png',z)
 assert len(set(hairlock))==1
 assert len(set(ptr))==1
 assert len(holds)==9 and np.all(np.asarray(holds)==np.array([145,77,216]))
 assert max(decodedstate[f] for f in range(8405,8414))<130
 assert min(decodedstate[f] for f in range(8414,8427))>190
 rec.update(last_pixel_green=decodedstate,max_error=max(errors),stationary_hair=True,stationary_cursor=True)
 print(name,rec['frames'],rec['correlation'],rec['max_error'],flush=True)
assert records['09_Light']['audio_sha256']==records['09_Plain']['audio_sha256']
records['slow']={}
for i,z in enumerate(frames('09_Detail_4x.mp4',388)):
 f=8330+i//4
 if f in phases and i%4==0:
  vs=cv.resize(z,(320,180),interpolation=cv.INTER_AREA)
  er=float(cv.absdiff(vs,original[f]).mean())
  records['slow'][f]=er;assert er<5
both.save('Optical_AB.png')
contact.save('Phases.png')
(out/'checks.json').write_text(json.dumps(records,indent=2),encoding='utf8')
print('verified')
