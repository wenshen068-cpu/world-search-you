"""Cut on global frames. No shot generation, frame blending, retiming, or audio crossfades."""
from pathlib import Path
import subprocess as sp, csv,json,sys,hashlib
import numpy as np
from scipy.signal import correlate
import cv2
cv2.setNumThreads(2)
out=Path(__file__).resolve().parent
root=Path(r"./inputs/MV\world. search (you);")/'production'/'preview_v4_1'
pre=root/'A20_R1'/'vi_5321_6220.mkv'
link=root/'A21_memory'/'parts'/'06.mkv'
peak=out.parent/'WSY_VI_Climax_R2'/'media'/'VI_R2_F5594-6111_RGB_PCM.mkv'
song=root/'93'/'song.mp3'
head=(pre,5321,5321,5381)
table=(link,5382,5535,5593)
panes=(peak,5594,5594,5658)
end=(pre,5321,6112,6220)
climax=(peak,5594,5594,6111)
def run(*args):
 return sp.check_output(['ffmpeg','-v','error','-nostdin','-y',*map(str,args)])
def meta(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
def pcm(p):
 return run('-i',p,'-map','0:a:0','-ac','2','-ar','44100','-c:a','pcm_f32le','-f','f32le','-')
def sha(f):
 with open(f,'rb') as x: return hashlib.file_digest(x,'sha256').hexdigest()
def clip(p,a,b):
 cap=cv2.VideoCapture(str(p))
 try:
  for i in range(a):assert cap.grab(),p
  for i in range(a,b+1):
   ok,z=cap.read();assert ok and z.shape==(720,1280,3),(p,i)
   yield z
 finally:cap.release()
def make(name,runs,mp4=True):
 start,stop=runs[0][2],runs[-1][3];n=stop-start+1
 assert sum(b-a+1 for src,z,a,b in runs)==n
 assert all(j[3]+1==k[2] for j,k in zip(runs,runs[1:]))
 args=[];fc=[];inputs=[];record=[]
 for i,(p,origin,a,b) in enumerate(runs):
  stream=meta(p)[0];assert stream['r_frame_rate']=='30/1' and (stream['width'],stream['height'])==(1280,720)
  args+=['-threads',2,'-i',p]
  fc.append(f'[{i}:v:0]trim=start_frame={a-origin}:end_frame={b-origin+1},settb=1/30,setpts=N,format=gbrp[p{i}]');inputs.append(f'[p{i}]')
  record.append(dict(source=p.name,first=a,last=b,source_in=a-origin,source_out=b-origin,length=b-a+1,sha256=sha(p)))
 args+=['-i',song]
 fc.append(''.join(inputs)+f'concat=n={len(runs)}:v=1:a=0,settb=1/30,setpts=N[v]')
 fc.append(f'[{len(runs)}:a:0]atrim=start_sample={start*1470}:end_sample={(stop+1)*1470},asetpts=N/SR/TB[a]')
 m=out/(name+'.mkv');v=out/(name+'.mp4')
 run(*args,'-filter_complex_threads',2,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-r',30,'-c:v','libx264rgb','-preset','ultrafast','-crf',0,'-threads',3,'-g',30,'-c:a','pcm_f32le',m)
 if mp4: watch(m,0,n,v)
 check(m,start,n,runs,record,v if mp4 else None)
 return m
def watch(m,off,n,v):
 run('-threads',3,'-i',m,'-vf',f'trim=start_frame={off}:end_frame={off+n},settb=1/30,setpts=N,format=yuv420p','-af',f'atrim=start_sample={off*1470}:end_sample={(off+n)*1470},asetpts=N/SR/TB','-r',30,'-c:v','libx264','-crf',11,'-threads',4,'-preset','veryfast','-c:a','aac','-b:a','320k','-video_track_timescale',15360,'-movie_timescale',44100,'-movflags','+faststart',v)
def verify_watch(v,ref,n):
 info=meta(v);assert int(info[0]['nb_frames'])==n and abs(float(info[1]['duration'])-n/30)<.001
 pts=np.array([float(t.strip().split(',')[0]) for t in sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','csv=p=0',str(v)]).decode().splitlines() if t.strip()])
 assert len(pts)==n and np.max(abs(pts-np.arange(n)/30))<.000001
 samples=np.frombuffer(pcm(v),np.float32).reshape(-1,2)[:n*1470]
 ref=np.frombuffer(ref,np.float32).reshape(-1,2)
 check=[]
 for i in range(2):
  a,b=samples[:,i],ref[:,i]
  lag=int(np.argmax(correlate(a,b,method='fft'))-len(b)+1)
  corr=float(np.corrcoef(a,b)[0,1]);assert lag==0 and corr>.98,(lag,corr)
  check.append([lag,round(corr,6)])
 return check
def check(m,start,n,runs,record,v):
 ref=pcm(song)[start*1470*8:(start+n)*1470*8]
 assert pcm(m)==ref and len(ref)==n*1470*8
 out_stream=clip(m,0,n-1);total=0
 for src,z,a,b in runs:
  for j,orig in enumerate(clip(src,a-z,b-z)):
   frame=next(out_stream)
   assert np.array_equal(frame,orig),(src,a+j)
   total+=1
 assert total==n and next(out_stream,None)==None
 stat=dict(sources=record,frames=total,rgb_exact=True,pcm_exact=True,samples_per_channel=n*1470,sha256=sha(m))
 if v:stat.update(preview=v.name,preview_lr_lag_samples_corr=verify_watch(v,ref,n))
 m.with_suffix('.json').write_text(json.dumps(stat,indent=2,ensure_ascii=False),encoding='utf8')
 print(m.name,n,'frames match; PCM exact',flush=True)
if __name__=='__main__':
 if sys.argv[1]=='handles':
  make('IN_F5321-5381',[head])
  make('OUT_F5535-5658',[table,panes])
 elif sys.argv[1] in ('join','act'):
  p=Path(sys.argv[2]).resolve(strict=True)
  spans={153:(5382,5534),212:(5382,5593),303:(5321,5534)}
  count=int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(p)]))
  if len(sys.argv)==5:
   src0,b=map(int,sys.argv[3:])
  else:
   if count not in spans:raise ValueError('Supply global first frame and inclusive out frame')
   src0,b=spans[count]
  assert b in (5534,5593) and src0<=5382 and src0+count>b
  mem=(p,src0,5382,b)
  cuts=[head,mem]+([table] if b==5534 else [])+[panes]
  if sys.argv[1]=='join':
   make('VI_JOIN_F5321-5658',cuts)
  else:
   make('VI_30s_F5321-6220',cuts[:-1]+[climax,end])
