from run import *
import numpy as np,json
from PIL import Image,ImageDraw
def check():
 path=out/'WSY_IV-V_LOVE_R2_1.mp4'
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
 print([(z['codec_name'],z['start_pts'],z['time_base'],z['duration_ts'],z['duration']) for z in info],flush=True)
 pts=np.array([int(x) for x in sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',str(path)]).splitlines()])
 assert len(pts)==2090 and (pts==np.arange(len(pts))*512).all()
 v=cv.VideoCapture(str(path))
 old=None;diff=[];lums=[];n=0;output=[]
 for i,sh in enumerate(shots):
  preview=Image.new('RGB',(6*288,162))
  for f in range(sh[2],sh[3]+1):
   ok,ar=v.read();assert ok,(f,ok)
   n+=1
   if f in sh[4]:
    im=Image.fromarray(cv.cvtColor(cv.resize(ar,(288,162),interpolation=cv.INTER_AREA),cv.COLOR_BGR2RGB))
    d=ImageDraw.Draw(im);d.rectangle((0,0,33,13),'#14192e');d.text((2,0),str(f),'white')
    preview.paste(im,(sh[4].index(f)*288,0))
   small=cv.resize(ar,(160,90),interpolation=cv.INTER_AREA)
   lums.append(float(small.mean()))
   if old is not None:diff.append((f,float(cv.absdiff(old,small).mean())))
   old=small
  output.append(preview)
 for start in range(0,24,8):
  board=Image.new('RGB',(1728,8*164))
  for i in range(8):board.paste(output[i+start],(0,i*164))
  board.save(out/f'QA{start}.jpg',quality=90)
 print('frames',n, 'min mean',min(lums),'max mean',max(lums),'top jumps',sorted(diff,key=lambda d:-d[1])[:20],flush=True)
 print('near still',[(f,d) for f,d in diff if d<.08][:12])
 def wav(path,af):
  return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0','-af',af,'-ac','1','-ar','44100','-f','f32le','-']),np.float32)
 s=wav(src,'atrim=start_sample=4839240:end_sample=7911540')
 r=wav(path,'anull')
 print('audio',len(s),len(r),[np.corrcoef(s[i:i+44100],r[i:i+44100])[0,1] for i in [10000,1500000,3010000]])
if __name__=='__main__':check()

