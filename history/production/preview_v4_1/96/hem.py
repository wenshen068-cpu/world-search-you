"""Stationary paper knockout on the clothing plate, before the cursor and labels."""
from base import *
ROI=(515,470,724,541)
def bounds(y):
 # Inclusive x. Follow garment piping rather than using a rectangular feather.
 # Preserve the small return curl immediately behind the right skirt seam.
 left=np.ceil(np.interp(y,[470,480,484,490,493,494],[536,534,532,531,531,515]))
 right=np.floor(np.interp(y,[470,478,486,492,499,504,510,518,522,525,526,528,529,530,531],
                         [674,679,684,688,692,695,698,703,705,707,707,708,709,709,723]))
 return left,right
@lru_cache(1)
def knockout():
 # 6x coverage sampling. Clustered dots leave tapered rims at fixed paper coordinates.
 l,t,r,h=ROI;scale=6
 y,x=np.indices(((h-t)*scale,(r-l)*scale),dtype=np.float32)
 x=l+(x+.5)/scale;y=t+(y+.5)/scale
 a=radians(23);p=4.55
 u=(x*cos(a)+y*sin(a))/p;v=(y*cos(a)-x*sin(a))/p
 screen=.5+.25*(np.cos(2*pi*u)+np.cos(2*pi*v))
 # Bend the transition gently across the waist. Last row carries no ink.
 d=((x-613)/99)**2
 q=np.clip((y-477+7*d)/(61-2*d),0,1)
 q=q*q*(3-2*q)
 a=cv.resize(np.uint8(screen<q)*255,(r-l,h-t),interpolation=cv.INTER_AREA)
 yy,xx=np.ogrid[t:h,l:r];left,right=bounds(yy)
 a[(xx<left)|(xx>right)]=0
 return I.fromarray(a)
def release(b,under):
 b.paste(under,ROI,knockout())
def fade(f):
 return {7763:.72,7764:.28,7765:0}.get(f,1)

