from phosphor import *
from hashlib import sha256
import time
common=['ffmpeg','-nostdin','-y','-v','error','-xerror','-threads','3','-filter_threads','2']
rgb=dst/'09_Emission_RGB.mkv'
movie=dst/'09_Emission.mp4'
slow=dst/'09_Emission_detail_4x.mp4'
plain=out/'09_Plain_RGB.mkv'
audio_ref=out/'09_Plain.mp4'
def frames(src,n):
 decode='scale=in_color_matrix=bt709:in_range=tv,format=rgb24' if str(src).endswith('mp4') else 'format=rgb24'
 p=sp.Popen(common+['-i',str(src),'-an','-vf',decode,'-threads','2','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 for i in range(n):
  raw=p.stdout.read(720*1280*3)
  assert len(raw)==720*1280*3
  yield np.frombuffer(raw,np.uint8).reshape(720,1280,3)
 assert not p.stdout.read(1) and p.wait()==0
def detail(f,img):
 if f<8379:
  # 2nd exposure. Right pane, then optical cut to the pin on the first clear frame.
  roi=img[164:704,320:1280]
  return cv.resize(roi,(1280,720),interpolation=cv.INTER_LANCZOS4)
 roi=img[252:432,812:1132]
 return cv.resize(roi,(1280,720),interpolation=cv.INTER_NEAREST)
def render():
 t=time.time()
 pix=['-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','pipe:0']
 p=sp.Popen(common+pix+['-c:v','libx264rgb','-preset','ultrafast','-crf','0','-threads','4',str(rgb)],stdin=sp.PIPE)
 try:
  for f,z in enumerate(frames(plain,154),first):
   z=emission(f) if 8360<=f<8414 else z
   p.stdin.write(z.tobytes())
   if f%30==0:print(f,round(time.time()-t,1),flush=True)
 finally:
  p.stdin.close();assert p.wait()==0
 video=['-c:v','libx264','-preset','fast','-crf','11','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-r','30','-threads','4','-movflags','+faststart','-movie_timescale','44100','-video_track_timescale','44100']
 filt='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
 sp.run(common+['-i',str(rgb),'-i',str(audio_ref),'-map','0:v:0','-map','1:a:0','-c:a','copy','-vf','setpts=N/(30*TB),'+filt]+video+[str(movie)],check=True)
 print('normal',round(time.time()-t,1),flush=True)
 p=sp.Popen(common+pix+['-vf',filt+',settb=1/30,setpts=N*4,tpad=stop_mode=clone:stop=3,fps=30','-frames:v','292','-an']+video+[str(slow)],stdin=sp.PIPE)
 try:
  for f,z in enumerate(frames(rgb,154),first):
   if f>=8354:p.stdin.write(detail(f,z).tobytes())
 finally:
  p.stdin.close();assert p.wait()==0
 print('done',round(time.time()-t,1),flush=True)
if __name__=='__main__':render()

