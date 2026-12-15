from shot import *
import time
song=v/'91/song.mp3'
branches={True:'09_Light',False:'09_Plain'}
def pack(light):
 fn=branches[light]
 ext=fn+'_RGB.mkv'
 t=time.perf_counter()
 common=['ffmpeg','-v','error','-xerror','-nostdin','-y']
 proc=sp.Popen(common+['-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','pipe:0','-c:v','libx264rgb','-preset','ultrafast','-crf','0','-threads','3',ext],stdin=sp.PIPE)
 try:
  for f in range(first,last+1):
   z=shot(f,light)
   proc.stdin.write(z.tobytes())
   if f%50==0:print(fn,f,round(time.perf_counter()-t,1),flush=True)
 finally:
  proc.stdin.close();assert proc.wait()==0
 opts=['-c:v','libx264','-preset','fast','-crf','11','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-r','30','-threads','4','-movflags','+faststart','-movie_timescale','44100','-video_track_timescale','44100']
 vid=['-filter_threads','2','-threads','3','-i',ext]
 sp.run(common+vid+['-i',str(song),'-map','0:v:0','-map','1:a:0','-vf','setpts=N/(30*TB),scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af',f'atrim=start_sample={first*1470}:end_sample={(last+1)*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','256k','-ar','44100','-ac','2']+opts+[fn+'.mp4'],check=True)
 if light:
  sp.run(common+vid+['-vf','trim=start_frame=57:end_frame=154,crop=320:180:780:256,scale=1280:720:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p,settb=1/30,setpts=N*4,tpad=stop_mode=clone:stop=3,fps=30','-frames:v','388','-an']+opts+['09_Detail_4x.mp4'],check=True)
 print('done',fn,round(time.perf_counter()-t,1),flush=True)
if __name__=='__main__':
 pack(sys.argv[1]=='light')
