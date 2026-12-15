"""Match the existing table tracks in II and IX, including the reverse angle."""
from vi.scene import brace
from pin import draw_pin
from PIL import Image
from math import pi, tan, radians,cos
import numpy as np
from functools import lru_cache
def ease(f,a,b):
 t=np.clip((f-a)/(b-a),0,1);return t*t*(3-2*t)
def socket(f):
 if f<2000:
  g=ease(f,1227,1238)
  if g<=.75:return None
  reveal=1 if f<1324 or f>=1424 else ease(f,1403,1424)
  if not reveal:return None
  a=4.5
  if f<1247:
   for left,right,lo,hi in [(1237,1240,0,5.05),(1240,1242,5.05,4.1),(1242,1244,4.1,4.65),(1244,1246,4.65,4.5)]:
    if f<=right:
     a=lo+(hi-lo)*ease(f,left,right);break
  if f>=1431:
   t=1431+((f-1431)*2//5)*2.5
   a=2.25*(1+cos((t-1431)*pi*6/44)) if f<1475 else (4.5-3.95*ease(t,1475,1494) if f<1495 else 4.5*ease(f,1583,1589))
  return 970,round(480+29*g+710*tan(radians(a))-18),float(reveal)
 fold=round(np.interp(f,[8459,8460,8463,8467,8470],[0,7,35,23,27]))
 y=round(318+(710*tan(radians(4.5)) if f>=8460 else 0)+ease(f,8499,8566)*146)
 return 309+fold,y+173,1.
@lru_cache(None)
def mount():
 b=Image.new('RGB',(264,256));brace(b,128,230,128,216)
 a=b.crop((59,118,197,230)).resize((36,28),Image.Resampling.LANCZOS)
 draw_pin(a,18,12,22)
 return a
def render(f,base):
 hit=socket(f)
 if not hit:return base
 x,y,weight=hit
 p=(x-18,y-14);old=base.crop((*p,x+18,y+14)).convert('RGB')
 a=np.array(old);r,g,b=a.astype('int16').transpose(2,0,1)
 # Keep the mouse, circular alignment gauge, dog tail and lower title strip over the socket.
 mask=np.full((28,36),weight)
 if 8460<=f<=8499:
  mask[(r>172)&(g>149)&(b>128)&(np.indices(mask.shape)[1]>18)&(np.indices(mask.shape)[0]<12)]=0
 if f>=8500 and y>=620:
  # The lower UI bar hides the mount once the table has moved behind it.
  mask[np.arange(28)+p[1]>=674]=0
 if 1556<=f<=1582:
  yy,xx=np.indices(mask.shape);rad=np.hypot(xx-18,yy+p[1]-543)
  if 1565<=f<=1572:mask[(abs(rad-51)<2.5)|(abs(rad-57)<2.5)|(abs(xx-18)<1.5)]=0
  mask[(g>155)&(r>142)&(b>128)&(np.indices(mask.shape)[0]>17)]=0
 if f<2000 and weight==1:
  yy,xx=np.indices(mask.shape)
  mask[(r>194)&(g>194)&(b>172)&(xx>26)&(yy>14)]=0
 base.paste(mount(),p,Image.fromarray(np.uint8(mask*255)))
 return base
