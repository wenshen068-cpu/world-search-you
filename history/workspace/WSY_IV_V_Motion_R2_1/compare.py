from run import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ranges=[(3220,3292),(3292,3402),(3940,3997),(4055,4215),(4383,4480),(4587,4693),(5042,5113),(5266,5382)]
def generate():
 old=base/'WSY_IV_V_Motion_R2/WSY_IV-V_LOVE_R2.mp4'
 new=out/'WSY_IV-V_LOVE_R2_1.mp4'
 dest=out/'WSY_compare.mp4'
 hdr=Image.new('RGB',(1600,50),'#161d31');d=ImageDraw.Draw(hdr)
 ft=ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',22)
 for x,label,c in [(24,'R2    /    黄铜版','#f7d795'),(824,'R2.1    /    桌面回调版','#b1ddd6')]:d.text((x,9),label,font=ft,fill=c)
 ar=np.zeros((500,1600,3),np.uint8);ar[:50]=np.array(hdr)[:,:,::-1]
 fc=';'.join(f'[1:a]atrim=start_sample={a*1470}:end_sample={b*1470},asetpts=PTS-STARTPTS[a{i}]' for i,(a,b) in enumerate(ranges))+';'+''.join(f'[a{i}]' for i in range(len(ranges)))+f'concat=n={len(ranges)}:v=0:a=1[a]'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1600x500','-r','30','-i','-','-i',str(src),'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-threads','5','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movie_timescale','44100','-movflags','+faststart',str(dest)]
 vv=[cv.VideoCapture(str(x)) for x in (src,old,new)]
 with sp.Popen(cmd,stdin=sp.PIPE) as p:
  for a,b in ranges:
   caps=vv[:1] if a<3292 else vv[1:]
   for v in caps:v.set(1,a if a<3292 else a-3292)
   for f in range(a,b):
    for i,v in enumerate(caps):
     ok,x=v.read();assert ok
     ar[50:,800*i:800*(i+1)]=cv.resize(x,(800,450),interpolation=cv.INTER_AREA)
    if len(caps)==1:ar[50:,800:]=ar[50:,:800]
    for x in (660,1460):
     ar[:50,x:x+140]=[49,29,22]
     cv.putText(ar,'F%04d'%f,(x,33),cv.FONT_HERSHEY_DUPLEX,.65,(204,198,184),1,cv.LINE_AA)
    ar[50:,799:801]=[49,29,22]
    p.stdin.write(ar.tobytes())
 assert p.returncode==0
 v=cv.VideoCapture(str(dest));assert v.get(7)==sum(b-a for a,b in ranges)
 print(dest,v.get(7))
 frames=[]
 for f in [3376,4180,4675]:
  v.set(1,sum(b-a for a,b in ranges if b<=f)+f-next(a for a,b in ranges if a<=f<b))
  ok,x=v.read();assert ok
  frames.append(x if not frames else x[50:])
 Image.fromarray(cv.cvtColor(cv.resize(np.vstack(frames),(1088,952),interpolation=cv.INTER_AREA),cv.COLOR_BGR2RGB)).save(out/'compare.jpg',quality=94)
if __name__=='__main__':generate()

