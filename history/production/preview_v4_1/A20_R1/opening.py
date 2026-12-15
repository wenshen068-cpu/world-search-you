import numpy as np,cv2 as cv
from PIL import Image
from motif import star,line
ranges=[(0,97),(1431,1527)]
def render(f,base):
 if f<98:
  if f>=7:
   a=np.array(base)
   r,g,b=a[298:386].astype('int16').transpose(2,0,1)
   x=np.where(((b-g>48)&(r-g>8)).sum(axis=0)>35)[0]
   assert 3<=len(x)<=12 and x[-1]-x[0]<15,(f,x)
   l=x[0]-3;h=x[-1]+4
   if f>=85:
    a[296:388,l:h]=cv.cvtColor(cv.cvtColor(a[296:388,l:h],cv.COLOR_RGB2GRAY),cv.COLOR_GRAY2RGB)
   else:
    patch=a[286:398,l-12:h+12].copy()
    mask=np.zeros(patch.shape[:2],np.uint8);mask[8:104,12:-12]=255
    a[286:398,l-12:h+12]=cv.inpaint(patch,mask,3,cv.INPAINT_TELEA)
   base=Image.fromarray(a)
   if f>=85:
    from PIL import ImageDraw
    ImageDraw.Draw(base).rectangle((1129,298,1133,385),fill=(34,35,45))
  if f<77:line(base)
  elif 80<=f<85:line(base,(34,35,45))
 else:
  r,g,b=np.asarray(base)[461:570,950:990].astype('int16').transpose(2,0,1)
  y,x=np.where((r>215)&(g>145)&(b<148)&(r-b>85))
  assert len(x)>5 and np.ptp(x)<13,(f,x)
  star(base,950+np.median(x),461+np.median(y),8)
 return base
