"""Normal-speed production review window. Reuse uncompressed RGB and original audio."""
from scene import *
from hashlib import sha256
from scipy.signal import correlate
FIRST,LAST=5890,6071
name='F5890-6071.mp4'
samples=(LAST-FIRST+1)*1470
inspect=[5890,5891,5895,5903,5904,5909,5915,5916,5928,5929,5935,5965,5967,5968,5972,5973,5976,5981,5988,5996,5997,6007,6008,6017,6018,6043,6044,6055,6069,6070,6071]
def sound(p,start):
 data=sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-af',f'atrim=start_sample={start}:end_sample={start+samples}','-ar','44100','-ac','2','-f','f32le','-'])
 return np.frombuffer(data,'<f4').reshape(-1,2)
def make():
 Path('focus').mkdir(exist_ok=True)
 Path('focus/index.md').write_text('# F5890–6071\n\n'+' · '.join(f'[F{i}](F{i}.png)' for i in inspect),'utf8')
 src={int(r['F']):r['sourceRGB_sha256'] for r in csv.DictReader(open('rgb.csv'))}
 assert len(src)==900
 cmd=['ffmpeg','-v','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i','song.mp3','-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={FIRST*1470}:end_sample={(LAST+1)*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-qp','8','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart',name]
 with sp.Popen(cmd,stdin=sp.PIPE) as p:
  for f in range(FIRST,LAST+1):
   b=frame(f);z=b.tobytes()
   assert sha256(z).hexdigest()==src[f]
   if f in inspect:b.save(f'focus/F{f}.png',compress_level=2)
   p.stdin.write(z)
 assert p.returncode==0
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',name]))['streams']
 assert (v['nb_frames'],v['avg_frame_rate'],v['width'],v['height'],v['start_pts'])==('182','30/1',1280,720,0)
 assert a['time_base']=='1/44100' and a['duration_ts']==samples and a['start_pts']==0
 x=sound(name,0);y=sound('song.mp3',FIRST*1470);assert x.shape==y.shape==(samples,2)
 lag=[]
 for a,b in zip(x.T,y.T):
  z=correlate(a,b,method='fft')/(np.linalg.norm(a)*np.linalg.norm(b))
  lag.append([int(z.argmax())+1-len(a),float(z.max())])
  assert lag[-1][0]==0 and lag[-1][1]>.99
 result={'sha256':sha256(Path(name).read_bytes()).hexdigest(),'first':FIRST,'last':LAST,'fps':30,'frames':182,'key_count':len(inspect),'source_samples':[FIRST*1470,(LAST+1)*1470],'per_channel':samples,'lag_corr':lag}
 Path('focus.json').write_text(json.dumps(result,indent=2))
 print(result)
if __name__=='__main__':make()
