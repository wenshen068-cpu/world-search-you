from technical import *
from scipy.signal import correlate,correlation_lags
def excerpt(a,z):
 p=f'96_F{a}-{z}_1x.mp4';start=a-7013;n=z-a+1
 filt=f'trim=start_frame={start}:end_frame={start+n},setpts=PTS-STARTPTS'
 audio=f'atrim=start_sample={1470*start}:end_sample={1470*(start+n)},asetpts=PTS-STARTPTS'
 args=['ffmpeg','-v','error','-filter_threads','1','-threads','2','-y','-i','96.mp4']
 sp.run(args+['-vf',filt,'-af',audio,'-c:v','libx264','-preset','veryfast','-threads','3','-qp','0','-c:a','aac','-b:a','320k','-movie_timescale','44100','-movflags','+faststart',p],check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
 v,s=info['streams'];assert int(v['nb_frames'])==n and s['duration_ts']==n*1470 and v['avg_frame_rate']=='30/1'
 def pixels(name,vf):
  output=sp.check_output(['ffmpeg','-v','error','-threads','2','-i',name,'-an','-vf',vf,'-pix_fmt','yuv420p','-f','framemd5','-'])
  return [l.split(',')[-1].strip() for l in output.decode().splitlines() if not l.startswith('#')]
 hashes=pixels(p,'null')
 assert len(hashes)==n and hashes==pixels('96.mp4',filt)
 assert len(set(hashes[7766-a:7780-a]))==1
 def snd(name,af):
  return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',name,'-vn','-af',af,'-ac','1','-f','f32le','-']),'<f4')[:1470*n]
 x,y=snd('96.mp4',audio),snd(p,'anull')
 c=correlate(y,x,method='fft')/np.linalg.norm(x)/np.linalg.norm(y);lag=int(correlation_lags(len(y),len(x))[c.argmax()])
 assert lag==0
 return dict(name=p,frames=n,samples=s['duration_ts'],audio_lag=lag,correlation=float(c.max()),decoded_pixels_equal=True,sha256=hashfile(p))
if __name__=='__main__':
 z=[excerpt(7627,7779),excerpt(7612,7794)]
 Path('excerpt.json').write_text(json.dumps(z,indent=1));print(z)
