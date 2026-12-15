from finish import *
from PIL import Image,ImageDraw
import numpy as np
import cv2 as cv
def stream(name):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(name),'-map','0:a','-ac','1','-ar','44100','-f','f32le','-']),dtype='<f4')
track=stream(v/'91/song.mp3')
rows=[]
ins=[6961,7012,7013,7033,7090,7150,7236,7315,7351,7415,7445,7471,7517,7578,7605,7616,7623,7657,7692,7726,7727,7767,7796,7831,7832,7845,7867,7898,7936,7986,8090,8180,8243,8272,8273,8386]
sheet=Image.new('RGB',(4*320,9*180),'#262839')
def stats(l,h,fn):
 name=fn+'.mp4'
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,nb_frames,r_frame_rate,start_time,duration,width,height,sample_rate,channels,color_space','-of','json',name]))
 n=h-l+1
 video,audio=info['streams']
 assert (int(video['nb_frames']),video['r_frame_rate'],video['width'],video['height'])==(n,'30/1',1280,720)
 assert abs(float(video['duration'])-float(audio['duration']))<.00001
 assert float(audio['start_time'])==float(video['start_time'])==0
 raw=stream(name)
 src=track[l*1470:(h+1)*1470]
 assert len(raw)>=len(src)
 corr=float(np.corrcoef(src,raw[:len(src)])[0,1]); assert corr>.985,corr
 cmd=['ffmpeg','-v','error','-xerror','-threads','4','-i',name,'-an','-filter_threads','2','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-pix_fmt','rgb24','-f','rawvideo','-']
 p=sp.Popen(cmd,stdout=sp.PIPE)
 ref={};med=[];mins=[]; prev=None;seam={}
 for f in range(l,h+1):
  data=p.stdout.read(1280*720*3)
  assert len(data)==1280*720*3,f
  ar=np.frombuffer(data,dtype=np.uint8).reshape(720,1280,3)
  if f in (7013,7727,7831,8272,8273):
   key=np.array(Image.open(out/'src'/f'{f}.png').convert('RGB'))
   ref[f]=round(cv.PSNR(ar,key),2)
   assert ref[f]>27
  if 7845<=f<=7877 and (f-7845)%19<13:
   rgb=np.median(ar[347:373,632:634],axis=(0,1)).tolist()
   assert rgb[0]<rgb[1]<rgb[2] and rgb[0]<90,(f,rgb)
   med.append(rgb)
  if f in ins and l==6961:
   ii=ins.index(f); im=Image.fromarray(cv.resize(ar,(320,180),interpolation=cv.INTER_AREA))
   draw=ImageDraw.Draw(im);draw.rectangle((0,163,44,179),fill='#21263a');draw.text((4,164),f'F{f}',fill='white')
   sheet.paste(im,(320*(ii%4),180*(ii//4)))
  if f in (7412,7657,7867,8090) and l==7013:Image.fromarray(ar).save('output_%d.png'%f)
  if f in (7013,7014,7421,7606,7727,7832,7896,8040,8151,8272,8273) and prev is not None:
   seam[f]=round(float(cv.absdiff(prev,ar).mean()),3)
  prev=ar;mins.append(float(ar[::20,::20].mean()))
 assert not p.stdout.read(1) and p.wait()==0
 result=dict(file=name,streams=info['streams'],decodedFrames=n,decoded_min_max=[min(mins),max(mins)],zero_lag_mono_corr=corr,ref_psnr=ref,seam_mad=seam,caret_RGB=np.median(med,axis=0).tolist(),caret_frames=len(med))
 rows.append(result);print(result,flush=True)
for version in versions:stats(*version)
sheet.save(out/'Indoor_overview.jpg',quality=95,subsampling=0)
(out/'technical.json').write_text(json.dumps(rows,indent=2),encoding='utf8')

