import os,sys
from pathlib import Path
import subprocess as sp
import time,concurrent.futures
import boards as b
from boards import shots,base,out,cv,render
from bisect import bisect_right
src=base/'Review_07_full/WSY_I-IX_A21_Star_VI-R3.1.mp4'
pieces=out/'parts';pieces.mkdir(exist_ok=True)
def rng(i):
 return shots[i][2],shots[i][3]
def index(f):
 return bisect_right([s[2] for s in shots],f)-1
def draw(i,f):
 import act4 as g
 cues=[
 [3292,3299,3316,3337,3358,3364],[3395,3413,3427,3445,3465,3484],[3498,3518,3531,3551,3560,3584],[],[],
 [3703,3709,3720,3737,3769,3776],[3805,3819,3839,3855,3875,3895],[3907,3922,3942,3962,3982,4001],[4010,4028,4043,4054,4075,4094],
 [4113,4126,4150,4172,4202,4226],[4247,4312,4430,4447,4481,4521],
 [4555,4573,4596,4602,4609,4626],[4644,4651,4659,4665,4671,4682],[4693,4706,4726,4735,4749,4759],
 [4766,4780,4796,4804,4816,4835],[4849,4860,4867,4874,4880,4896],[4910,4919,4929,4941,4956,4968],
 [4972,4990,5012,5024,5039,5051],[5058,5069,5076,5083,5089,5100],[5113,5121,5127,5139,5148,5160],[5168,5172,5177,5180,5188,5194],[],
 [5276,5281,5284,5291,5299,5313],[5321,5328,5336,5347,5362,5370]]
 j=bisect_right(cues[i],f)-1
 if i<9:g.show(i,j,f)
 elif i<=10:
  import queue_motion
  queue_motion.go(f)
 else:
  import fifth
  fifth.go(f,i,j)
def seg(n):
 import act4,style
 key=n
 if n>=100:
  lo=4247+77*(n-100);hi=lo+76;n=10
 else:lo,hi=rng(n)
 movie=pieces/f'p{key:02}.mp4'
 t=time.monotonic()
 if n in [3,4,21]:
  cap=cv.VideoCapture(str(src));cap.set(1,lo)
 cmd=['ffmpeg','-loglevel','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-c:v','libx264','-bf','0','-crf','12','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','15360','-an',str(movie)]
 with sp.Popen(cmd,stdin=sp.PIPE) as p:
  for f in range(lo,hi+1):
   if n in [3,4,21]:
    ok,z=cap.read();assert ok;ar=cv.cvtColor(z,cv.COLOR_BGR2RGB)
   else:
    try: ar=render(lambda f:style.scene(n,f,draw),f,scale=int(os.getenv('MAGNIFY','1')))
    except:print('FAILED',n,f,flush=True);raise
   p.stdin.write(ar.tobytes())
   if (f-lo)%50==49: print('at',f,flush=True)
 assert p.returncode==0
 print('complete',n,round(time.monotonic()-t,1),flush=True)
def mux():
 (pieces/'ten.txt').write_text(''.join(f"file 'p{i}.mp4'\n" for i in range(100,104)),encoding='ascii')
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(pieces/'ten.txt'),'-c:v','copy','-bsf:v','setts=pts=N*512:dts=N*512:duration=512','-video_track_timescale','15360',str(pieces/'p10.mp4')],check=True)
 f0=3292;end=5382
 for i in range(24):
  z=cv.VideoCapture(str(pieces/f'p{i:02}.mp4'));assert int(z.get(7))==rng(i)[1]-rng(i)[0]+1,(i,z.get(7));z.release()
 (pieces/'all.txt').write_text(''.join(f"file 'p{i:02}.mp4'\n" for i in range(24)),encoding='ascii')
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(pieces/'all.txt'),'-i',str(src),'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512:dts=N*512:duration=512','-af',f'atrim=start_sample={1470*f0}:end_sample={1470*end},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-movie_timescale','44100','-video_track_timescale','15360','-movflags','+faststart',str(out/'WSY_IV-V_LOVE_R2_1.mp4')],check=True)
if __name__=='__main__':
 if sys.argv[1]=='mux':mux()
 else:
  with concurrent.futures.ProcessPoolExecutor(max_workers=3) as pool:
   list(pool.map(seg,map(int,sys.argv[1:])))

