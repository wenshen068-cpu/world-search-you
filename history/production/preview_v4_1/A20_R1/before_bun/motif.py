from PIL import Image, ImageDraw
from functools import lru_cache
PURPLE=(156,106,247)
def line(im, color=PURPLE):
 ImageDraw.Draw(im).rectangle((993,298,997,385),fill=color)
@lru_cache(None)
def shape(r,t):
 w=r+3
 im=Image.new('RGBA',(8*w,8*w))
 d=ImageDraw.Draw(im)
 for s,c in [(1,'#513543'),(.93,'#f8b641'),(.71,'#ffda75'),(.36,'#fff3c1')]:
  a=4*r*s; b=4*r*s*(.18+.10*(1-t))
  d.polygon([(4*w+x,4*w+y) for x,y in [(0,-a),(b,-b),(.83*a,0),(b,b),(0,a),(-b,b),(-.83*a,0),(-b,-b)]],fill=c)
 return im.resize((2*w,2*w),Image.Resampling.LANCZOS)
def star(im,x,y,r=25,k=1.0):
 if k<=0:return
 a=shape(max(1,round(r*k)),round(k,2))
 p=(round(x)-a.width//2,round(y)-a.height//2)
 if im.mode=='RGBA':im.alpha_composite(a,p)
 else:im.paste(a,p,a)
