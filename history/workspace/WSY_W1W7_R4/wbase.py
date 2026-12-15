from pathlib import Path
import numpy as np, cv2 as cv, subprocess as sp, json, os, sys, functools
from PIL import Image as I, ImageDraw as ID, ImageFont, ImageFilter
from math import sin, cos, pi, tan, hypot, atan2, sqrt
from functools import lru_cache as cache
cv.setNumThreads(1)
ROOT=Path(__file__).resolve().parent
PR=Path.home()/'Documents/MV/world. search (you);/production'
PRE=PR/'preview_v4_1'
OLD=ROOT.parent/'WSY_W1W7_R1'
BASE=OLD/'media/WSY_W1W7_R1_I-IX.mp4'
KEY=ROOT.parent/'WSY_V_Shortcut_R1/media/V_Shortcut_R1_F4644-4909.mp4'
FONTS=PR/'fonts'
W,H=1280,720
def ff(args):
 return ['ffmpeg','-hide_banner','-v','error','-nostdin','-y']+[str(v) for v in args]
def decode(a,b,src=BASE,rgb=True):
 cmd=ff(['-ss',f'{a/30:.8f}','-threads',2,'-i',src,'-map','0:v:0','-an','-frames:v',b-a+1,'-threads',1]+(['-vf','scale=in_color_matrix=bt709:out_range=full:flags=accurate_rnd+full_chroma_int+bicubic','-pix_fmt','rgb24'] if rgb else ['-pix_fmt','yuv420p'])+['-f','rawvideo','-'])
 proc=sp.Popen(cmd,stdout=sp.PIPE)
 try:
  for n in range(a,b+1):
   raw=proc.stdout.read(W*H*3//(1 if rgb else 2))
   if not rgb:yield raw
   else:yield np.frombuffer(raw,dtype='uint8').reshape(H,W,3).copy()
  assert proc.wait()==0
 finally:
  proc.stdout.close()
  if proc.poll()==None:proc.terminate();proc.wait()
def cl(t):return max(0,min(1,t))
def q(f,a=0,b=1):
 t=cl((f-a)/(b-a));return t*t*(3-2*t)
def seq(f,*args):
 if f<args[0]:return args[1]
 for i in range(2,len(args),2):
  if f<=args[i]:
   k=q(f,args[i-2],args[i]);return (1-k)*args[i-1]+k*args[i+1]
 return args[-1]
def composite(rgb,im,x,y,fade=1):
 x=round(x);y=round(y);h,w=rgb.shape[:2]
 l=max(x,0);r=min(x+im.width,w);t=max(y,0);b=min(y+im.height,h)
 if l>=r or t>=b or fade<=0:return
 a=np.asarray(im.crop((l-x,t-y,r-x,b-y)))
 m=a[:,:,3:4].astype('float32')*(fade/255)
 cut=rgb[t:b,l:r]
 cut[:]=cut*(1-m)+a[:,:,:3]*m+.5
@cache(95)
def font(fn,px):
 return ImageFont.truetype(str(FONTS/fn if ':' not in str(fn) else fn),px)
class Pen:
 def __init__(self,w,h,s=3,x=0,y=0):
  self.s=s;self.im=I.new('RGBA',(w*s,h*s));self.d=ID.Draw(self.im);self.o=(x,y);self.size=(w,h)
 def pt(self,x,y):
  return (round((x+self.o[0])*self.s),round((y+self.o[1])*self.s))
 def l(self,pts,c,t=1):
  self.d.line([self.pt(*p) for p in pts],c,max(1,round(t*self.s)),joint='curve')
 def r(self,x,y,w,h,c=None,ink=None,t=1,rad=0):
  p=(*self.pt(x,y),*self.pt(x+w,y+h))
  if rad:self.d.rounded_rectangle(p,rad*self.s,c,ink,max(1,round(t*self.s)))
  else:self.d.rectangle(p,c,ink,max(1,round(t*self.s)))
 def dot(self,x,y,r,c=None,ink=None,t=1):
  self.d.ellipse((*self.pt(x-r,y-r),*self.pt(x+r,y+r)),c,ink,max(1,round(t*self.s)))
 def arc(self,x,y,r,a,b,c,t=1):
  self.d.arc((*self.pt(x-r,y-r),*self.pt(x+r,y+r)),a,b,c,max(1,round(t*self.s)))
 def poly(self,pts,c,ink=None,t=1):
  self.d.polygon([self.pt(*p) for p in pts],c,ink,max(1,round(t*self.s)))
 def text(self,x,y,txt,c,px=18,fn='NotoSansMono-Bold.ttf',anchor='mm'):
  self.d.text(self.pt(x,y),txt,fill=c,font=font(fn,round(px*self.s)),anchor=anchor)
 def done(self):return self.im.resize(self.size,I.Resampling.LANCZOS)
def sheet(module,frames,w=640,cols=2,name='trial',crop=None,src=BASE):
 import importlib
 sys.path[:0]=[str(ROOT/x) for x in ['act4','act5','act67']]
 fun=importlib.import_module(module).apply if module else None
 arr=[]
 for f in frames:
  img=list(decode(f,f,src))[0]
  if fun:img=fun(f,img)
  if crop:
   l,t,r,b=crop;img=img[t:b,l:r]
  h=round(img.shape[0]*w/img.shape[1])
  z=cv.resize(img,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(z,str(f),(3,16),cv.FONT_HERSHEY_SIMPLEX,.5,(200,135,73),1,cv.LINE_AA)
  arr.append(z)
 while len(arr)%cols:arr.append(z*0)
 I.fromarray(np.vstack([np.hstack(arr[i:i+cols]) for i in range(0,len(arr),cols)])).save(ROOT/'qa'/f'{name}.jpg',quality=96,subsampling=0)


