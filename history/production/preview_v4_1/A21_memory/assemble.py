"""Smart splice A21 against A20; re-encode only groups that contain a revision."""
from make import *
import shutil
ROOT=D.parent
def packets(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,dts,flags','-of','json',p]))['packets']
def audio_hash(p):
 return ff('-i',p,'-map','0:a:0','-c','copy','-f','hash','-').decode().strip()
def build():
 assert sha(BASE)=='7ebc89df3febf8957270f5aec1e3cbb9c3cb69db5b22af1a2b3a0bf7719e24c9'
 jobs=sorted((s,e,n) for n,(s,e) in RUN.items())
 # The tail of 8 reuses the exact original clip. No touched images after F7831.
 jobs=[(s,7831 if n==8 else 6634 if n==7 else e,n) for s,e,n in jobs]
 assert all(part(n).exists() for _,_,n in jobs)
 keys=sorted(t['pts']//512 for t in packets(BASE) if 'K' in t['flags'])+[8857]
 groups=[]
 for s,e in zip(keys,keys[1:]):
  touched=any(l<e and r>=s for l,r,n in jobs)
  if groups and groups[-1][2]==touched:groups[-1][1]=e
  else:groups.append([s,e,touched])
 listing='ffconcat version 1.0\n'
 for s,e,touched in groups:
  print(s,e,touched,flush=True)
  dst=PARTS/f'g{s}_{e}.mp4'
  if not touched:
   ff('-ss',s/30,'-i',BASE,'-an','-c:v','copy','-frames:v',e-s,dst)
  else:
   args=[];filters=[];pos=s
   def add(file,offset,n):
    if n<=0:return
    i=len(filters)
    args.extend(['-threads',2,'-ss',offset/30,'-i',file])
    filters.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[s{i}]')
   for l,r,n in jobs:
    if r<s or l>=e:continue
    add(BASE,pos,l-pos);add(part(n),0,r-l+1);pos=r+1
   add(BASE,pos,e-pos)
   fc=';'.join(filters)+';'+''.join(f'[s{i}]' for i in range(len(filters)))+f'concat=n={len(filters)}:v=1:a=0[out]'
   ff(*args,'-filter_complex_threads',3,'-filter_complex',fc,'-map','[out]','-c:v','libx264','-preset','veryfast','-qp',9,'-threads',4,'-r',30,'-video_track_timescale',15360,dst)
  assert int(probe(dst)[0]['nb_frames'])==e-s,(s,e)
  listing+=f"file '{dst.name}'\nduration {(e-s)/30:.9f}\n"
 spec=PARTS/'reel.ffconcat';spec.write_text(listing)
 ff('-f','concat','-safe',0,'-i',spec,'-i',BASE,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart','-movie_timescale',44100,FULL)
 rec={'base':BASE.name,'base_sha256':sha(BASE),'runs_inclusive':jobs,'groups_end_exclusive':groups,'sources':{part(n).name:sha(part(n)) for _,_,n in jobs}}
 (D/'sources.json').write_text(json.dumps(rec,indent=2))
 shutil.copyfile(BASE.parent/'A20_timeline.csv',D/'A21_timeline.csv')
def verify():
 v,a=probe(FULL);assert v['width']==1280 and v['height']==720 and v['avg_frame_rate']=='30/1'
 assert int(v['nb_frames'])==8857 and all(abs(float(s['duration'])-8857/30)<.002 and float(s['start_time'])==0 for s in [v,a])
 pk=packets(FULL)
 assert sorted(x['pts'] for x in pk)==list(range(0,8857*512,512))
 assert all(j['dts']>i['dts'] for i,j in zip(pk,pk[1:]))
 assert audio_hash(BASE)==audio_hash(FULL)
 ff('-xerror','-i',FULL,'-map','0:v','-f','null','-')
 rec={'file':FULL.name,'sha256':sha(FULL),'audio_same_as_A20':audio_hash(FULL),'frames':len(pk),'fps':30,'duration':v['duration'],'decoded':'ok','pts_step':'512/15360','dts':'monotone'}
 (D/'verification.json').write_text(json.dumps(rec,indent=2))
 print(rec,flush=True)
if __name__=='__main__':
 if len(sys.argv)==1:build()
 verify()
