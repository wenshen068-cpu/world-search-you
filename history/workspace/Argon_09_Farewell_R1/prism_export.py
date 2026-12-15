from emit_release import frames, common, audio_ref, plain
from prism_flow import *
from prism_spark import dustidx
import time
rgb=P/'09_Prism_RGB.mkv'
prior=out/'Emission'/'09_Emission_RGB.mkv'
movie=P/'09_Prism.mp4'
slow=P/'09_Prism_4x.mp4'
pair=P/'09_Before_After.mp4'
video=['-c:v','libx264','-preset','fast','-crf','10','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-r','30','-threads','4','-movflags','+faststart','-movie_timescale','44100','-video_track_timescale','44100']
filt='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
pix=['-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','pipe:0']
def cut(f):
 z=render(f)
 if f<8379:
  # 144-degree shutter integrated on the moving layer; text and register stay sharp.
  a=render(f,-.162);b=render(f,.162)
  roi=np.s_[T:,L:]
  z[roi]=write_rgb(.28*a[roi].astype('f')+.28*b[roi].astype('f')+.44*z[roi].astype('f'))
 return z
def mainrender():
 now=time.time()
 print('residuals',len(dustidx),flush=True)
 p=sp.Popen(common+pix+['-c:v','libx264rgb','-preset','ultrafast','-crf','0','-threads','4',str(rgb)],stdin=sp.PIPE)
 try:
  for f,z in enumerate(frames(prior,154),first):
   if 8349<=f<8407:z=cut(f)
   p.stdin.write(z.tobytes())
   if f%8==0:print(f,round(time.time()-now,1),flush=True)
 finally:p.stdin.close();assert p.wait()==0
 sp.run(common+['-i',str(rgb),'-i',str(audio_ref),'-map','0:v:0','-map','1:a:0','-c:a','copy','-vf','setpts=N/(30*TB),'+filt]+video+[str(movie)],check=True)
 print('original timing done',round(time.time()-now,1),flush=True)
def closer(f,z):
 if f<8383:
  return cv.resize(z[153:693,320:1280],(1280,720),interpolation=cv.INTER_LANCZOS4)
 return cv.resize(z[252:432,812:1132],(1280,720),interpolation=cv.INTER_NEAREST)
def studies():
 # Detailed playback repeats the actual frames of the shot, preserving smear and focus.
 p=sp.Popen(common+pix+['-vf',filt+',settb=1/30,setpts=N*4,tpad=stop_mode=clone:stop=3,fps=30','-frames:v','332','-an']+video+[str(slow)],stdin=sp.PIPE)
 try:
  for f,z in enumerate(frames(rgb,154),first):
   if f>=8344:p.stdin.write(closer(f,z).tobytes())
 finally:p.stdin.close();assert p.wait()==0
 # Synchronised side-by-side crop, frame-locked, without diagnostics in the picture.
 cmd=common+['-i',str(prior),'-i',str(rgb),'-i',str(audio_ref),'-filter_complex_threads','2','-filter_complex',
 '[0:v]setpts=N/(30*TB),crop=640:720:544:0[left];[1:v]setpts=N/(30*TB),crop=640:720:544:0[right];[left][right]hstack=inputs=2,drawbox=x=638:y=0:w=3:h=720:color=0x483159@0.4:t=fill,'+filt+'[v]','-map','[v]','-map','2:a:0','-c:a','copy']
 sp.run(cmd+video+[str(pair)],check=True)
 print('detail and comparison done',flush=True)
if __name__=='__main__':
 mainrender()
 studies()

