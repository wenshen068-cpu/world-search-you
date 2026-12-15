"""Build in isolated processes. All endpoints are global frames, inclusive."""
import csv, os, sys, json, subprocess as sp, importlib, hashlib
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np, cv2 as cv
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
BASE=next((D.parent/'A20_R1').glob('A20_I-IX*.mp4'))
FULL=D/'A21_I-IX_F0000-8856.mp4'
PARTS=D/'parts'
PARTS.mkdir(exist_ok=True)
QC=D/'check'
QC.mkdir(exist_ok=True)
RUN={1:(555,634),2:(1856,1939),3:(3021,3112),4:(3599,3702),5:(5198,5275),6:(5382,5593),7:(6500,6644),8:(7727,7857),9:(8273,8426),10:(1235,1323),11:(1404,1633),12:(8427,8566),13:(5604,5694),14:(5916,6017)}
TRACK={i:('early' if i<6 else 'vi' if i==6 else 'late' if i<10 else 'table') for i in RUN}
A=[(5382,5534)]
B=[(7732,7831),(8273,8460),(0,86)]
WATCH=[(525,657),(1829,1960),(2992,3140),(3570,3737),(5172,5304),(5350,5593),(6472,6669),(7701,7870),(8245,8460)]
PROOF=[(605,634),(1909,1939),(3082,3112),(3672,3702),(5246,5275),(5460,5534),(6594,6634),(7785,7831),(8348,8426),(0,86)]
def part(n):return PARTS/f'{n:02}.mkv'
def sha(p):
 with open(p,'rb') as inp:return hashlib.file_digest(inp,'sha256').hexdigest()
def ff(*args):
 return sp.check_output(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y',*map(str,args)])
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
def frames(p,l,e):
 cap=cv.VideoCapture(str(p))
 try:
  if l and p.suffix=='.mkv':
   for _ in range(l):assert cap.grab()
  elif l:cap.set(1,l)
  assert abs(cap.get(1)-l)<.1,(p,cap.get(1),l)
  for f in range(l,e+1):
   ok,b=cap.read();assert ok,(p,f)
   yield Image.fromarray(cv.cvtColor(b,cv.COLOR_BGR2RGB))
 finally:cap.release()
def assemble_frames(ranges,selected=None):
 selected=selected or set(RUN)
 for l,e in ranges:
  pos=l
  for n in sorted(selected,key=RUN.get):
   a,b=RUN[n]
   if b<pos or a>e:continue
   if pos<a:yield from frames(BASE,pos,a-1)
   left,right=max(pos,a),min(b,e)
   yield from frames(part(n),left-a,right-a)
   pos=right+1
  if pos<=e:yield from frames(BASE,pos,e)
def encoder(dst,sound=None):
 args=['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-']
 if sound is None:args+=['-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','2','-g','30']
 else:args+=['-i',str(sound),'-c:v','libx264','-pix_fmt','yuv420p','-crf','11','-preset','veryfast','-threads','4','-c:a','aac','-b:a','320k','-movflags','+faststart','-video_track_timescale','15360','-movie_timescale','44100']
 return sp.Popen(args+[str(dst)],stdin=sp.PIPE)
def render(n):
 name=TRACK[n];p=part(n);s,e=RUN[n]
 sys.path.insert(1,str(D/name))
 m=importlib.import_module(name+'.scene' if name!='table' else ('echoes' if n>12 else 'foot'))
 trace=PARTS/f'{n:02}.jsonl'
 trace.write_text('');os.environ['A21_LOG']=str(trace)
 target=p.with_suffix('.new.mkv')
 proc=encoder(target)
 try:
  for f,b in enumerate(frames(BASE,s,e),s):
   im=m.render(f,b.convert('RGBA')).convert('RGB')
   assert im.size==(1280,720)
   if f in [5470,5476,5480,5508,5509,8379,8414,8426,7802,7807,7811,6528,6559,6609,6619,3049,3084,5240,3672]:im.save(QC/f'F{f:04}.png')
   proc.stdin.write(im.tobytes())
   if (f-s)%50==0:print(n,f,flush=True)
 finally:proc.stdin.close();assert proc.wait()==0
 assert sum(1 for _ in frames(target,0,e-s))==e-s+1
 target.replace(p);print('done',p,flush=True)
def montage(name,ranges,selected=None):
 dst=D/(name+'.mp4');wav=PARTS/(name+'.wav')
 args=[];filt=[];ins=[];t=0;rows=[]
 for i,(s,e) in enumerate(ranges):
  cnt=e-s+1
  args+=['-ss',s/30,'-t',cnt/30,'-i',BASE]
  filt.append(f'[{i}:a]atrim=end_sample={cnt*1470},asetpts=PTS-STARTPTS[a{i}]');ins.append(f'[a{i}]')
  rows.append([t,t+cnt-1,s,e]);t+=cnt
 ff(*args,'-filter_complex',';'.join(filt)+';'+''.join(ins)+f'concat=n={len(rows)}:v=0:a=1[o]','-map','[o]','-c:a','pcm_s16le',wav)
 proc=encoder(dst,wav)
 try:
  for im in (assemble_frames(ranges,selected) if selected or not FULL.exists() else (m for s,e in ranges for m in frames(FULL,s,e))):proc.stdin.write(im.tobytes())
 finally:proc.stdin.close();assert proc.wait()==0
 with dst.with_suffix('.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['in','out','global_start','global_end']);w.writerows(rows)
 v,a=probe(dst);assert int(v['nb_frames'])==t and abs(float(a['duration'])-t/30)<.002,(t,a['duration'])
 print(name,t,flush=True)
def main():
 for action in sys.argv[1:]:
  if action=='A':montage('A21_A_VI',A,{6})
  elif action=='B':montage('A21_B_VIII_IX_BOOT',B,{8,9,12})
  elif action=='mem':montage('A21_Memories',WATCH)
  elif action=='trail':montage('A21_Tracks',PROOF)
  else:render(int(action))
if __name__=='__main__': main()
