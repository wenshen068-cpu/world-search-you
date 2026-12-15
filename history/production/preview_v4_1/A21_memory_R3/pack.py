"""R3 review assembly. Preserve A21 cut list, original AAC, #7 and unchanged handles."""
from make import *
import shutil
OUT=D/'A21_01-05_07-08_R3.mp4'
RUN={n:t for n,t in RUN.items() if n!=9}
WATCH={n:t for n,t in WATCH.items() if n!=9}
def source(n):
 return (OLD if n==7 else D)/'parts'/f'{n:02}.mkv'
def clip(n):
 first,last,a,b=WATCH[n]
 l,h=RUN[n]
 # Original decoded handles, replacing only the designated shots.
 old=cv.VideoCapture(str(EIGHT))
 old.set(1,first)
 new=frames(source(n),0,h-l)
 for f in range(a,b+1):
  assert old.grab()
  if l<=f<=h:im=np.asarray(next(new))
  else:im=cv.cvtColor(old.retrieve()[1],cv.COLOR_BGR2RGB)
  yield f,im
 old.release()
def pack(floor,qp):
 assert sha(EIGHT).upper()=='D0B00FEDF67595B61E9A3622F98FAA05B0C879AAC54D0AA2EA2756989B3158EE'
 dst=D/'rendering.mp4'
 args=['ffmpeg','-v','error','-y','-f','rawvideo','-video_size','1280x720','-r','30','-pix_fmt','rgb24','-i','-','-i',str(EIGHT),'-t','36.1','-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-threads','5','-pix_fmt','yuv420p','-qp',str(qp),'-preset','veryfast','-video_track_timescale','15360','-movie_timescale','44100','-movflags','+faststart',str(dst)]
 proc=sp.Popen(args,stdin=sp.PIPE)
 k=0
 try:
  for n in RUN:
   for f,src in clip(n):
    # Neutral floor on near-black only. Do not clamp chromatic artwork.
    lum=cv.cvtColor(src,cv.COLOR_RGB2GRAY)
    m=lum<floor
    a=src.copy()
    a[m]=np.maximum(a[m],np.array([floor,floor,floor+8],np.uint8))
    red=cv.inRange(a,(225,68,92),(225,68,92))
    if cv.countNonZero(red):a[red>0]=(221,72,96)
    proc.stdin.write(a.tobytes())
    k+=1
   assert k==WATCH[n][1]+1
   print(n,k,flush=True)
 finally:
  proc.stdin.close();assert proc.wait()==0
 v,a=probe(dst)
 assert v['avg_frame_rate']=='30/1' and int(v['nb_frames'])==1083 and all(float(r['start_time'])==0 and abs(float(r['duration'])-36.1)<.024 for r in [v,a])
 ha=lambda p:ff('-i',p,'-t','36.1','-map','0:a','-c','copy','-f','hash','-').decode().strip()
 assert ha(dst)==ha(EIGHT)
 OUT.with_suffix('.csv').write_text('\n'.join((OLD/'A21_Eight.csv').read_text().splitlines()[:8])+'\n')
 dst.replace(OUT)
 (QC/'encode.json').write_text(json.dumps(dict(frames=k,fps=30,duration=36.1,floor=floor,qp=qp,source=sha(EIGHT),sha=sha(OUT),audio=ha(OUT)),indent=2))
if __name__=='__main__':pack(*map(int,sys.argv[1:3]))
