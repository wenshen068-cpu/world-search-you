from assemble import *
from PIL import Image,ImageDraw
import cv2
def show(path,lo,frames,dst,crop=None,w=384,n=3):
 c=cv2.VideoCapture(str(path));j=0
 for f in frames:
  c.set(cv2.CAP_PROP_POS_FRAMES,f-lo)
  ok,im=c.read();assert ok,f
  p=Image.fromarray(im[:,:,::-1])
  if crop:p=p.crop(crop)
  h=round(p.height*w/p.width)
  if j==0:s=Image.new('RGB',(n*w,((len(frames)+n-1)//n)*(h+16)))
  x=j%n*w;y=j//n*(h+16);s.paste(p.resize((w,h)),(x,y));ImageDraw.Draw(s).text((x,y+h),f'F{f}');j+=1
 c.release();s.save(D/(dst+'.png'))
