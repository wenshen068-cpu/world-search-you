"""Read-only source cut. The overlap in the neighbour's preview is deliberately discarded."""
from package import *
FIRST,LAST=5321,6220
FULL=PRE/'R3_VI_F5321-6220.mkv'
INSERT=PRE/'R3_insert_F5382-5809.mkv'
CRASH=MID/'media/VI_R2_2_F5594-6111_RGB_PCM.mkv'
MEDIA=[('VI_R3_1_F5321-6220',5321,6220),('VI_R3_1_IMPACTS_OLD_SELF_F6009-6220',6009,6220),('VI_R3_1_OLD_SELF_F6094-6220',6094,6220)]
WAV=A/'VI_5321-6220.wav'
def ledger(p):return json.loads(p.read_text(encoding='utf8'))
def frames(p,l,h):
 args=['ffmpeg','-nostdin','-v','error','-threads','3','-i',p,'-vf',f'trim=start_frame={l}:end_frame={h+1},settb=1/30,setpts=N','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
 with sp.Popen(args,stdout=sp.PIPE) as pr:
  for k in range(l,h+1):
   v=pr.stdout.read(1280*720*3);assert len(v)==1280*720*3
   yield v
  assert not pr.stdout.read() and pr.wait()==0
def read(f):
 return cv.cvtColor(cv.imdecode(np.fromfile(P/f'{f}.png',dtype='uint8'),1),cv.COLOR_BGR2RGB)
def hashbuf(z):return hashlib.sha256(z).hexdigest()
def prepare():
 import shutil
 P.mkdir(parents=True,exist_ok=True)
 assert sha(INSERT)==ledger(INSERT.with_suffix('.json'))['sha256']
 assert sha(FULL)==ledger(FULL.with_suffix('.json'))['sha256']
 assert sha(CRASH)==ledger(MID/'technical.json')[CRASH.name]['sha256']
 assert sha(SOURCE)=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
 hashes={}
 for k,buf in enumerate(frames(FULL,0,488)):
  f=k+5321;hashes[f]=hashbuf(buf)
  z=np.frombuffer(buf,dtype=np.uint8).reshape(720,1280,3)
  cv.imencode('.png',z[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])[1].tofile(P/f'{f}.png')
 print('R3 raw 489',flush=True)
 for k,buf in enumerate(frames(INSERT,0,427)):assert hashes[k+5382]==hashbuf(buf)
 print('R3 insert matches full head',flush=True)
 for k,buf in enumerate(frames(CRASH,216,499)):
  f=k+5810;hashes[f]=hashbuf(buf)
  shutil.copyfile(MID/f'work/rgb/{f}.png',P/f'{f}.png')
  assert hashes[f]==hashbuf(read(f)),f
 assert len(hashes)==773
 print('R2.2 raw 284',flush=True)
 (ROOT/'input_hashes.json').write_text(json.dumps(dict(source_sha256={str(p):sha(p) for p in [FULL,INSERT,CRASH,SOURCE]},source_RGB=hashes),indent=2),encoding='utf8')
 raw('-i',SOURCE,'-af',f'atrim=start_sample={5321*1470}:end_sample={6221*1470},asetpts=PTS-STARTPTS','-ar',44100,'-ac',2,'-c:a','pcm_f32le',WAV)
def encode(name,l,h,master=False):
 n=h-l+1;offset=(l-FIRST)*1470
 args=['-framerate',30,'-start_number',l,'-t',f'{n/30:.12f}','-i',P/'%d.png','-i',WAV,'-map','0:v','-map','1:a','-af',f'atrim=start_sample={offset}:end_sample={offset+1470*n},asetpts=PTS-STARTPTS','-threads',4]
 if master:
  raw(*args,'-c:v','libx264rgb','-crf',0,'-preset','ultrafast','-g',30,'-c:a','pcm_f32le',M/(name+'_RGB_PCM.mkv'))
 else:
  ids=[5382,5471,5535,5594,5682,5810,5836,5862,5890,5916,5942,5968,6009,6018,6044,6070,6094,6111,6137,6157,6189]
  keys=','.join(str((k-l)/30) for k in ids if l<=k<=h)
  raw(*args,'-vf','scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-crf',11,'-preset','veryfast','-g',60,'-force_key_frames',keys,'-c:a','aac','-b:a','320k','-movie_timescale',44100,'-video_track_timescale',15360,'-movflags','+faststart',M/(name+'.mp4'))
 print(name,n,master,flush=True)
if __name__=='__main__':
 if 'prep' in sys.argv:prepare()
 if 'pack' in sys.argv:
  M.mkdir(exist_ok=True)
  for data in MEDIA[::-1]:encode(*data)
  encode(*MEDIA[0],True)

