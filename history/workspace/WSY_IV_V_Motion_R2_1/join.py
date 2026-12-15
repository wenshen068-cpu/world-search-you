from run import *
import json
import numpy as np
from PIL import Image,ImageDraw
vi=base/'WSY_VI_OldSelf_Join_R3_1/media/VI_R3_1_F5321-6220_RGB_PCM.mkv'
def ff(*args):
 sp.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def piece(src,a,b,o):
 p=pieces/o
 if not p.exists():
  ff('-i',src,'-an','-vf',f'trim=start_frame={a}:end_frame={b},setpts=N/30/TB,format=yuv420p','-frames:v',b-a,'-r',30,'-c:v','libx264','-preset','veryfast','-crf',12,'-threads',6,'-bf',0,'-video_track_timescale',15360,p)
 v=cv.VideoCapture(str(p));assert int(v.get(7))==b-a,(p,v.get(7));v.release()
def assemble(lo,name,items):
 (pieces/'join.txt').write_text(''.join(f"file '{i}.mp4'\n" for i in items),encoding='ascii')
 dest=out/name
 ff('-f','concat','-safe','0','-i',pieces/'join.txt','-i',src,'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=N*512:dts=N*512:duration=512','-af',f'atrim=start_sample={1470*lo}:end_sample={1470*6221},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-movie_timescale',44100,'-video_track_timescale',15360,'-movflags','+faststart',dest)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dest)]))['streams']
 print(name,[(z['codec_name'],z['start_pts'],z['time_base'],z['duration_ts'],z['duration']) for z in info],flush=True)
 assert info[1]['duration_ts']==1470*(6221-lo)
 pts=np.array([int(x) for x in sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',str(dest)]).splitlines()])
 assert len(pts)==6221-lo and (pts==np.arange(len(pts))*512).all()
 dst=cv.VideoCapture(str(dest));ref=cv.VideoCapture(str(src));ref.set(1,5382)
 v=cv.VideoCapture(str(pieces/'VI.mp4'))
 errs=[];frames=[5275,5339,5358,5370,5382,5415]
 board=Image.new('RGB',(1280,1080))
 for f in range(lo,6221):
  ok,x=dst.read();assert ok,f
  if f>=5382:
   ok,z=v.read();assert ok and np.array_equal(x,z),f
   ok,z=ref.read();assert ok
   errs.append(float(cv.absdiff(z,x).mean()))
  if f in frames:
   i=frames.index(f)
   board.paste(Image.fromarray(cv.cvtColor(cv.resize(x,(640,360),interpolation=3),cv.COLOR_BGR2RGB)),(640*(i%2),360*(i//2)))
 assert not dst.read()[0]
 print('VI vs A21',np.mean(errs),max(errs),np.argmax(errs)+5382,flush=True)
 board.save(out/'entry.jpg',quality=94)
if __name__=='__main__':
 piece(vi,61,900,'VI.mp4')
 piece(src,3220,3292,'III.mp4')
 assemble(5198,'WSY_V_to_VI.mp4',['p21','p22','p23','VI'])
 assemble(3220,'WSY_III_tail_IV_V_VI.mp4',['III']+[f'p{i:02}' for i in range(24)]+['VI'])

