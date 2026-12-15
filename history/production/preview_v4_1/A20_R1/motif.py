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

# n: last exposed bun centre after the shot transform, entry, full height, final exposure
BUN={
 1:(922,258,620,624,626),2:(893,219,1923,1929,1931),
 3:(1023,215,3095,3102,3105),4:(970,166,3684,3692,3695),
 5:(847,186,5256,5265,5269),6:(670,355,5471,5476,5479),
 7:(428,378,6603,6618,6622),8:(929,310,7801,7809,7814),
 9:(995,342,8358,8379,8426)}
def relic(im,n,f):
 x,y,a,e,h=BUN[n]
 if not a<=f<=h:return
 # The last part of the old ink to clear is the narrow strip at the bun.
 # Reveal the original 5px caret in place, never translated from the gold pin.
 half=round(11+33*min(1,(f-a)/min(6,e-a)))
 ImageDraw.Draw(im).rectangle((x-2,y-half,x+2,y+half-1),fill=PURPLE)
