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
OLD=D.parent/'A21_memory'
EIGHT=OLD/'A21_Eight.mp4'
RUN={1:(555,634),2:(1856,1939),3:(3021,3112),4:(3599,3702),5:(5198,5275),7:(6500,6634),8:(7727,7831),9:(8273,8426)}
TRACK={1:'card',2:'dish',3:'dish',4:'sill',5:'sill',8:'late',9:'late'}
with (OLD/'A21_Eight.csv').open() as fp:
    WATCH={n:tuple(map(int,row)) for n,row in zip(RUN,list(csv.reader(fp))[1:])}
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
def encoder(dst,sound=None):
 args=['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-']
 if sound is None:args+=['-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','2','-g','30']
 else:args+=['-i',str(sound),'-c:v','libx264','-pix_fmt','yuv420p','-crf','11','-preset','veryfast','-threads','4','-c:a','aac','-b:a','320k','-movflags','+faststart','-video_track_timescale','15360','-movie_timescale','44100']
 return sp.Popen(args+[str(dst)],stdin=sp.PIPE)
def render(n):
 name=TRACK[n];p=part(n);s,e=RUN[n]
 sys.dont_write_bytecode=True;sys.path.insert(1,str(D/name))
 m=importlib.import_module(name+'.scene')
 trace=PARTS/f'{n:02}.jsonl'
 trace.write_text('');os.environ['A21_LOG']=str(trace)
 target=p.with_suffix('.new.mkv')
 proc=encoder(target)
 try:
  for f,b in enumerate(frames(BASE,s,e),s):
   im=m.render(f,b.convert('RGBA')).convert('RGB')
   assert im.size==(1280,720)
   if f in np.linspace(s,e,6).round():im.save(QC/f'F{f:04}.png')
   proc.stdin.write(im.tobytes())
   if (f-s)%50==0:print(n,f,flush=True)
 finally:proc.stdin.close();assert proc.wait()==0
 assert sum(1 for _ in frames(target,0,e-s))==e-s+1
 target.replace(p);print('done',p,flush=True)
if __name__=='__main__':
 for i in sys.argv[1:]:render(int(i))
