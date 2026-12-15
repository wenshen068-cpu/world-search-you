from act import *
from multiprocessing import Pool
import time,json,hashlib
targets=[('VI_VII_VIII_Context_F6094-7072',6094,7072),('VII_Miniature_R1_F6221-7012',6221,7012),('Twin_Worlds_F6176-6634',6176,6634)]
master=ROOT/'RGB.mkv'
keys=[6220,6221,6242,6318,6353,6371,6380,6396,6419,6465,6499,6504,6513,6522,6558,6622,6634,6635,6659,6669,6719,6762,6785,6806,6829,6868,6869,6878,6928,7012,7013]
def digest(z):return hashlib.sha256(z).hexdigest()
def generate(f):return frame(f).tobytes()
def compose():
 t=time.monotonic()
 proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-','-vcodec','libx264rgb','-threads','3','-crf','0','-preset','ultrafast',str(master)],stdin=sp.PIPE)
 with open('RGB.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['frame','sha256'])
  def send(f,z):
   if not isinstance(z,bytes):z=z.tobytes()
   if f in keys:I.frombytes('RGB',(1280,720),z).save(f'{f}.png')
   w.writerow([f,digest(z)]);proc.stdin.write(z)
   if f%40==0:print(f,round(time.monotonic()-t,1),flush=True)
  for f,z in enumerate(decode(vi_src,773,127),6094):send(f,z)
  with Pool(4) as pool:
   for f,z in enumerate(pool.imap(generate,range(6221,6500)),6221):send(f,z)
   for f,z in enumerate(decode(memory,0,135),6500):send(f,seven(f,z))
   for f,z in enumerate(pool.imap(generate,range(6635,7013)),6635):send(f,z)
  for f,z in enumerate(decode(viii,7013,60),7013):send(f,z)
 proc.stdin.close();assert proc.wait()==0
def export():
 for name,lo,hi in targets:
  print(name,flush=True)
  sp.run(['ffmpeg','-loglevel','error','-y','-threads','4','-i',str(master),'-i',str(S91/'song.mp3'),'-map','0:v:0','-map','1:a:0','-vf',f'trim=start_frame={lo-6094}:end_frame={hi-6093},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af',f'atrim=start_sample={lo*1470}:end_sample={(hi+1)*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','13','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','44100','-ac','2','-movie_timescale','44100','-movflags','+faststart',name+'.mp4'],check=True)
if __name__=='__main__':
 if 'encode' not in sys.argv:compose()
 export()
