import sys,csv,subprocess as sp,hashlib,json
import finish_v4_1 as fx
import cv2 as cv,numpy as np
from pathlib import Path
D=fx.D
n=int(sys.argv[1]);start,end={52:(555,635),53:(635,842),54:(842,1052)}[n]
dest=D/str(n);dest.mkdir(exist_ok=True)
song=next((fx.P.parent/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3'))
if n==52:
 import shot52 as m
 obj=m.Backend()
 def frame(f):
  row=m.ip1.summary(f);row['layers']=row['layers'].replace('tips_b','tips')
  row['tip_follow']=m.motion(f);row['layers']= '|'.join(k for k in row['layers'].split('|') if not k.startswith('Argon/rim/') and not (k.endswith('jaw_fill') and f<586))
  row['rim']='joined contour';return obj.render(f),row
elif n==53: from shot53 import render as frame
else: from shot54 import frame
if 'encode' not in sys.argv:
 with (dest/'frames.csv').open('w',newline='',encoding='utf-8-sig') as handle:
  for f in range(start,end):
   im,row=frame(f);im=fx.clean(im)
   rgb=np.asarray(im)
   assert rgb.shape==(720,1280,3)
   cv.imencode('.png',cv.cvtColor(rgb,cv.COLOR_RGB2BGR),[cv.IMWRITE_PNG_COMPRESSION,1])[1].tofile(str(dest/f'F{f:04}.png'))
   row.update(sample_in=f*1470,sample_out=(f+1)*1470)
   if f==start:w=csv.DictWriter(handle,row.keys());w.writeheader()
   w.writerow(row)
   if f%40==0:print(f,flush=True)
sp.run(['ffmpeg','-v','error','-y','-framerate','30','-start_number',str(start),'-i',str(dest/'F%04d.png'),'-i',str(song),'-map','0:v','-map','1:a','-af',f'atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast','-threads','5','-crf','10','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart',str(dest/f'{n}.mp4')],check=True)
print('done',n)
