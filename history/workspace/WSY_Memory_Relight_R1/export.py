from sources import *
import csv,wave,hashlib
from PIL import ImageFont
part=D/'parts'
src={n:(part/('05_worn.mkv' if n==5 else f'{n:02}.mkv'),ranges[n][0]) for n in range(1,9)}
src[9]=clip(9)
opts=['ffmpeg','-v','error','-nostdin','-y','-xerror','-filter_threads','2','-threads','3']
enc=['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','10','-threads','5','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-r','30','-movflags','+faststart','-movie_timescale','44100','-video_track_timescale','44100','-c:a','aac','-b:a','256k','-ar','44100']
def music():
 return np.frombuffer(sp.check_output(opts+['-i',str(song),'-map','0:a','-f','s16le','-ac','2','-ar','44100','-']),np.int16).reshape(-1,2)
def output(name,spans,pcm):
 target=D/(name+'.mp4');sound=target.with_suffix('.wav')
 with wave.open(str(sound),'wb') as fp:
  fp.setparams((2,2,44100,0,'NONE','uncompressed'))
  for n,l,h in spans:fp.writeframes(pcm[1470*l:1470*(h+1)].tobytes())
 return sp.Popen(opts+['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-i',str(sound),'-map','0:v','-map','1:a']+enc+[str(target)],stdin=sp.PIPE)
first5=[(n,ranges[n][0]-9,ranges[n][-1]+18) for n in range(1,6)]
later=[(6,5382,5529),(7,6500,6655),(8,7740,7839),(9,8273,8426)]
def view(n,first,last):
 a,e,b,c,d=ranges[n]
 if n==6:d=5534
 if first<a:yield from readseg(context(n),first,a-1)
 for f,z in readseg(src[n],max(a,first),min(d,last)):
  if n==7 and f==6634:last_wet=z[350:418,366:431].copy()
  yield f,z
 if last>d:
  for f,z in readseg(context(n),d+1,last):
   if n==7 and 6635<=f<=6639:
    # The first five R5 exposures extend the previous frame while the grid approaches.
    region=z[350:418,366:431]
    y,x=np.ogrid[350:418,366:431]
    weight=np.clip((29-np.hypot(x-399,y-384))/6,0,1)[:,:,None]
    region[:]=np.rint(region*(1.-weight)+last_wet*weight).astype(np.uint8)
   yield f,z
def expect(n):
 if n==6:return 5483
 if n==9:return 8388
 return ranges[n][3]+9
def export(name,spans,pcm):
 out=output(name,spans,pcm)
 rows=[];at=0
 try:
  for n,lo,hi in spans:
   entry=at
   for f,z in view(n,lo,hi):
    assert f==lo+at-entry
    out.stdin.write(z.tobytes());at+=1
   assert at-entry==hi-lo+1
   rows.append([n,lo,hi,entry,at-1,expect(n),expect(n)-lo+entry])
   print(name,n,at,flush=True)
 finally:out.stdin.close();assert out.wait()==0
 with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['memory','global_in','global_out','reel_in','reel_out','recovery_global','recovery_in_reel']);w.writerows(rows)
def compare(pcm):
 pts=[(5,5198,5275)]
 old=(part/'05.mkv',5198)
 v=output('05_Scale',pts,pcm)
 solo=output('05_Fit_and_Cut',[(5,5189,5293)],pcm)
 try:
  for (f,a),(_,b) in zip(readseg(old,5198,5275),readseg(src[5],5198,5275),strict=True):
   # True 1:1 on both sides. Same motion and frame, only the proportional correction changes.
   z=np.hstack((a[:,599:1239],b[:,599:1239]))
   z[:,639:641]=[49,38,61]
   v.stdin.write(z.tobytes())
  for f,z in view(5,5189,5293):solo.stdin.write(z.tobytes())
 finally:
  v.stdin.close();solo.stdin.close();assert v.wait()==solo.wait()==0
def full():
 pcm=music()
 compare(pcm)
 export('01-05_Relight',first5,pcm)
 export('06-09_Relight',later,pcm)
if __name__=='__main__':full()

