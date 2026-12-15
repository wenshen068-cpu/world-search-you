import sys,subprocess as sp
from pathlib import Path
import numpy as np,cv2 as cv
from PIL import Image,ImageDraw
D=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1/A21_memory'
sys.path.insert(0,str(D))
import early.scene as scene,disperse as d
old=d.memory
def flow(b,z,f,n,star,bun,height,angle=0,flip=False):
 if f<608:return old(b,z,f,n,star,bun,height,angle,flip)
 sx,sy=star;bx,by=bun
 if f<=626:
  a=np.array(z.resize((128,72),Image.Resampling.BOX))
  j,i=np.where(a[:,:,3]>10)
  x=i*10+5;y=j*10+5
  rng=np.random.default_rng(82)
  u,v,w=rng.random((3,len(i)))
  dist=np.hypot(x-sx,y-sy)
  face=((x-sx+95)/142)**2+((y-sy-76)/122)**2<1
  start=608+np.floor(4*(1-np.clip(dist/390,0,1))+2*u+2.5*face+1.2*np.sin(x/58+y/85))
  start=np.maximum(start,608)
  end=np.minimum(626,np.maximum(start+5.3+u,619+v*5+2*face))
  p=np.clip((f-start)/(end-start),0,1)
  mask=np.ones((72,128),np.uint8);mask[j[f>=start],i[f>=start]]=0
  raw=np.array(z);raw[:,:,3]*=cv.resize(mask,b.size,interpolation=cv.INTER_NEAREST)
  b.alpha_composite(Image.fromarray(raw))
  # Smooth lift into a converging sheet, then a short horizontal run behind the enamel.
  h=np.clip(p/.68,0,1);h=h*h*(3-2*h)
  t=np.clip((p-.68)/.32,0,1)
  bend=np.sin(h*np.pi)
  X=x+(sx-x)*h-(y-sy)*.16*bend+(bx-sx)*t
  Y=y+(sy-y)*h+(x-sx)*.13*bend+(w-.5)*(42*bend+12*h+18*t)+(by-sy)*t
  layer=Image.new('RGBA',b.size);pen=ImageDraw.Draw(layer)
  for k in np.argsort(p):
   if f<start[k] or p[k]>=1:continue
   r=5*(1-.83*p[k]**1.25)
   xx,yy=X[k],Y[k]
   pen.rectangle((round(xx-r),round(yy-r),round(xx+r)-1,round(yy+r)-1),tuple(a[j[k],i[k],:3])+(min(255,int(a[j[k],i[k],3])*2),))
  b.alpha_composite(layer)
  if f>=619:
   L=[13,16,18,20,22,22,18,11][f-619]
   ImageDraw.Draw(b).rectangle((bx-1,by-L,bx+1,by+L),'#9064bd')
 d.draw_pin(b,sx,sy,height,angle,1-.27*d.ease((f-630)/4),flip)
 return b
scene.memory=flow
src=str(D/'A21_I-IX_F0000-8856.mp4')
cap=cv.VideoCapture(src);cap.set(1,540)
frames=[]
for f in range(540,654):
 ok,fr=cap.read();assert ok
 if 608<=f<=634:fr=cv.cvtColor(np.array(scene.render(f,None)),cv.COLOR_RGB2BGR)
 frames.append(fr)
def save(name,seq,sound):
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720','-r','30','-i','-']
 if sound:cmd+=['-ss','18','-t','3.8','-i',src,'-map','0:v','-map','1:a:0','-c:a','aac','-b:a','192k']
 sp.run(cmd+['-vcodec','libx264','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],input=b''.join(f.tobytes() for f in seq),check=True)
cv.imwrite('sheet.jpg',np.vstack([np.hstack([cv.resize(frames[i-540],(384,216),interpolation=cv.INTER_AREA) for i in row]) for row in [[607,612,615],[618,620,622],[624,626,630]]]))
save('memory01',frames,True)
save('slow',[f for f in frames[62:95] for _ in range(5)],False)

