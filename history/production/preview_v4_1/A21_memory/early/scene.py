"""A21 early memories. A20 archive sets, R2 motion, dual-pose mushroom, A pin."""
from pathlib import Path
from functools import lru_cache
from math import *
from PIL import Image as I,ImageDraw as D,ImageFont as F,ImageFilter as IF
import cv2 as cv,numpy as np
from disperse import memory
from pin import draw_pin
P=Path(__file__).resolve().parents[2]/'A20_R1/early'
V=P.parents[1]
R=V.parent/'art_fill_v4_1/A20_hands_NAI_R2'
DUAL=R.parent/'A20_hands_NAI_R1/DUAL_REVIEW'
L=I.Resampling.LANCZOS
N='#232236';W='#fff8e6';S='#8c8190';U='#724295';T='#dcd1c6';G='#bc8f49';C='#b04b49'
A=I.Resampling.LANCZOS
ranges=[(555,634),(1856,1939),(3021,3112),(3599,3702),(5198,5275)]
def t(f,a,b):
 x=min(1,max(0,(f-a)/(b-a)));return x*x*(3-2*x)
def blank(sz=(1280,720)):return I.new('RGBA',sz)
def put(b,i,x=0,y=0):b.alpha_composite(i,(round(x),round(y)))
@lru_cache(40)
def get(n):return I.open(V/n).convert('RGBA')
@lru_cache(40)
def font(h):return F.truetype('./inputs/Windows/Fonts/consolab.ttf',h)
def text(b,x,y,words,size=24,c=N,anchor='lm'):D.Draw(b).text((x,y),words,font=font(size),anchor=anchor,fill=c)
def ln(b,p,c=N,w=2):D.Draw(b).line(p,c,w,joint='curve')
def poly(b,p,c,edge=N,w=2):
 D.Draw(b).polygon(p,c)
 if edge:ln(b,p+[p[0]],edge,w)
def ell(b,x,y,r,h,c=None,e=N,w=2):D.Draw(b).ellipse((x-r,y-h,x+r,y+h),c,e,w)
def leaf(b,x,y,a,r,h,col):
 u=np.linspace(0,1,26);xx=np.r_[u,u[::-1]]*r;yy=np.r_[np.sin(pi*u)**.8,-np.sin(pi*u[::-1])**.8]*h+np.sin(xx/r*pi)*h*.26
 pts=list(zip(x+xx*cos(a)-yy*sin(a),y+xx*sin(a)+yy*cos(a)))
 poly(b,pts,col);ln(b,[(x,y),(x+.77*r*cos(a),y+.77*r*sin(a))],W,1)
@lru_cache(3)
def paper(warm=0):
 rng=np.random.default_rng(530)
 n=rng.normal(0,2.25,(720,1280)).astype('f')
 n+=cv.GaussianBlur(n,(3,15),3)*3+cv.GaussianBlur(n,(31,3),4)*2
 y,x=np.indices(n.shape)
 n-=((x%80==0)|(y%80==0))*8+((x%20==0)|(y%20==0))*3
 return I.fromarray(np.clip(np.array([[241,235,223],[251,234,213],[28,29,48]][warm])+n[:,:,None],0,255).astype('uint8')).convert('RGBA')
@lru_cache(1)
def wall():
 b=paper().copy();q=D.Draw(b,'RGBA')
 for x in (142,996):
  q.rectangle((x-22,0,x+22,485),'#e4d8c7',N,2)
  for u,c,w in [(-14,W,5),(10,S,3),(16,N,1),(0,S,2)]:ln(b,[(x+u,0),(x+u,485)],c,w)
  for j in range(0,484,8):ln(b,[(x+12,j),(x+20,j-6)],S,1)
 for x in (30,250,1050):
  for u in range(8):ln(b,[(x+u*9,0),(x+u*9-161,484)],W,2)
 for r,col in [(25,N),(21,S),(16,W),(10,N),(4,W)]:ell(b,143,245,r,r,col)
 for c,w in [(N,20),(S,16),(W,6)]:ln(b,[(148,245),(217,245)],c,w)
 for y,col,w in [(485,N,3),(488,W,4),(581,S,1),(584,W,4),(588,N,3),(604,S,2),(610,N,2),(616,W,3)]:ln(b,[(0,y),(1280,y)],col,w)
 for j in range(0,1280,6):ln(b,[(j,591),(j+10,601)],S,1)
 for r in range(3):ell(b,640,554,86-r*3,18-r,None,['#b5a89a',W,T][r],2)
 D.Draw(b).arc((553,536,727,572),24,129,'#a99d90',3)
 for x,y in [(709,542),(596,569),(731,551),(540,559)]:ell(b,x,y,4,2,W,S,1)
 return b
@lru_cache(2)
def pot(bud=True):
 b=blank((370,440));x=185
 ell(b,x,396,130,10,'#a8978b',None)
 for i in range(22):ln(b,[(x-150+i*5,391),(x-119+i*5,401)],N,1)
 for c,w in [(N,12),('#3a7873',7),(W,1)]:ln(b,[(x,295),(x+7,210),(x-4,84)],c,w)
 for j,(y,a) in enumerate([(261,3.77),(220,5.51),(168,3.85)]):leaf(b,x+2,y,a,97-j*11,20,'#457875')
 if bud:
  for j in range(7):leaf(b,x-4,112,-pi/2+(j-3)*.28,76-abs(j-3)*6,21,['#734996','#af82da','#9455ba'][j%3])
 poly(b,[(82,280),(288,280),(263,393),(107,393)],'#be785c',N,4)
 poly(b,[(83,282),(288,282),(282,308),(148,311),(166,392),(107,392)],'#643c48',None)
 for j in range(16):ln(b,[(151+j*2,313),(161+j*2,387)],'#804656',1)
 for j in range(6):ln(b,[(260+j*4,310),(246+j*4,383)],'#f7bf86',2)
 for y in (324,363,374):ln(b,[(105,y),(266,y)],N,2)
 for i in range(6):
  k=121+i*25;poly(b,[(k,332),(k+7,344),(k,354),(k-7,344)],'#416764',N,2);ell(b,k,342,2,2,W,None)
 D.Draw(b).rectangle((74,264,296,296),'#c48166',N,4)
 ln(b,[(77,271),(291,271)],'#f6cd9d',4);ln(b,[(76,289),(146,289)],'#5b3d42',7)
 return b
def sill(x=385,bud=True):
 b=wall().copy();put(b,pot(bud),x-185,160);leaf(b,530,526,-.3,61,11,'#9b6ac2');return b
def verse(b,f,words,keys,x=90,y=653,sz=29):
 for wd,k in zip(words.split(),keys):
  if f<k:break
  w=round(font(sz).getlength(wd))+19
  h=sz//2+7
  y1=y-round(4*(1-t(f,k,k+3)))
  c=U if f-k<5 else N
  D.Draw(b).rectangle((x,y1-h,x+w,y1+h),c);text(b,x+9,y1,wd,sz,W)
  x+=w+4
def pointer(b,x,y,s=1):
 p=[(x+i*s,y+j*s) for i,j in [(0,0),(-17,32),(-6,29),(-6,51),(6,51),(6,29),(17,32)]]
 poly(b,[(u+3,v+3) for u,v in p],S,S);poly(b,p,W,N,3)
def optics(b):
 for x in (35,1245):
  for y in (27,693):
   h=1 if x<640 else -1;v=1 if y<360 else -1
   ln(b,[(x+h*49,y),(x,y),(x,y+v*45)],N,3)
   for i in range(12):ln(b,[(x+h*3,y+v*(52+i*8)),(x+h*(15 if i%5==0 else 8),y+v*(52+i*8))],S,1)
 for y in (19,701):
  for x in range(112,1180,24):
   if y<300 or not 60<x<624:D.Draw(b).rectangle((x,y-3,x+11,y+3),'#938891')
@lru_cache(None)
def src(k):
 assert k in {'04A','04B','05A','07A','07B','07D','09B'}
 p=R/'raw'/k/'raw.png'
 im=I.open(p).convert('RGBA')
 w={'04':768,'05':768,'07':462,'09':640}[k[:2]]
 return im.resize((w,round(w*im.height/im.width)),L)
def cut(im,pts):
 a=im.copy()
 m=I.new('L',a.size);D.Draw(m).polygon(pts,255)
 a.putalpha(I.fromarray(np.minimum(np.array(m),np.array(im.getchannel('A')))))
 return a
def remove(im,threshold=195,inner=False):
 a=np.array(im);test=(a[:,:,0]>222)&(a[:,:,1]>threshold)&(a[:,:,2]>152)
 n,ids,stats,c=cv.connectedComponentsWithStats(test.astype('uint8'),connectivity=4)
 allow=np.unique(np.concatenate([ids[0],ids[-1],ids[:,0],ids[:,-1]]));allow=allow[allow>0]
 if inner:allow=np.flatnonzero(stats[:,4]>90);allow=allow[allow!=0]
 mask=(~np.isin(ids,allow)).astype('uint8')*255
 a[:,:,3]=np.minimum(a[:,:,3],cv.GaussianBlur(mask,(3,3),.5))
 return I.fromarray(a)
def stamp(b,a,p,q,s=1,ang=0,sx=1):
 x,y=p;u,v=q;co=cos(radians(ang))*s;si=sin(radians(ang))*s
 mat=np.array([[co*sx,si,u-co*sx*x-si*y],[-si*sx,co,v+si*sx*x-co*y]])
 arr=cv.warpAffine(np.array(a.convert('RGBa')),mat,b.size,flags=cv.INTER_CUBIC)
 b.alpha_composite(I.fromarray(arr,'RGBa').convert('RGBA'))
@lru_cache(None)
def memo():
 a=remove(src('05A'),245,True)
 b=cut(a,[(334,0),(767,0),(767,554),(452,554),(390,549),(370,539),(361,487),(357,446),(353,436),(330,419),(325,370),(334,354)])
 arm=cut(a,[(110,291),(307,288),(308,390),(317,416),(328,425),(351,440),(361,473),(372,511),(351,533),(338,534),(296,510),(232,472),(223,421),(198,414),(189,419),(184,422),(178,416),(119,396)])
 return b,arm
def loosen(arm,open_factor):
 # Split the two distal phalanges along their drawn seam, then rotate
 # about the knuckles. Only the terminal joints move against the palm.
 x0,y0=152,375
 part=arm.crop((x0,y0,242,430))
 y,x=np.indices((55,90),dtype='f');x+=x0;y+=y0
 a=np.array(part.convert('RGBa'))
 line=np.interp(y,[375,385,401,409,417],[203,200,194,189,185])
 ix=x<line
 q=(x>160)&(x<212)&(y>401)
 a[q&(abs(x-line)<1.0),:3]=[45,18,37]
 a[(y>415)&(x<186)]=0
 a[(y>414)&(x<180)]=0
 # Trim the half-pixel of yellow stock attached in the generated layer.
 a[(y>=405)&(a[:,:,1]>124)&(a[:,:,2]<84)]=0
 stack=np.zeros_like(a)
 for keep,sign,kx,ky in [(ix,1,185,379),(~ix,-1,219,398)]:
  q=a.copy();q[~keep]=0
  theta=sign*open_factor*(.33 if sign==1 else .18)*np.clip((y-ky+4)/12,0,1)
  theta*=np.clip((242-x)/25,0,1)
  c=np.cos(theta);v=np.sin(theta)
  u=kx+(x-kx)*c+(y-ky)*v;w=ky-(x-kx)*v+(y-ky)*c
  add=cv.remap(q,u-x0,w-y0,cv.INTER_CUBIC)
  stack=np.minimum(255,stack.astype('uint16')+add).astype('uint8')
 arm=arm.copy()
 arm.paste(I.fromarray(stack,'RGBa').convert('RGBA'),(x0,y0))
 return arm
def note(old,z,f):
 p=t(f,5205,5227);u=t(f,5226,5241);v=t(f,5240,5249)
 b,arm=memo()
 x=438;y=86
 # Tilt around planted elbow, then slide.
 m=radians(30*u+1.5*v);cx=349-11*p-36*v;cy=527
 tipx=cx-165*cos(m)-108*sin(m);tipy=cy+165*sin(m)-108*cos(m)
 cx1=x+tipx;cy1=y+tipy
 end=cy1+109*(1-u)+19*u
 ell(old,cx1-27,end,70,9,'#ac9e91',None)
 poly(old,[(cx1-62,cy1+7),(cx1+11,cy1-2),(cx1+30+14*u,end-4),(cx1-44-34*u,end+5),(cx1-52-26*u,end-6)],'#efb13c','#392034',2)
 ln(old,[(cx1-60,cy1+10),(cx1+8,cy1+2)],'#ffe39d',2)
 # The upper arm remains behind the rotating forearm.
 j=x+cx;floor=y+cy
 pts=[(j-30,floor-61),(x+338,y+431),(x+368,y+428),(x+398,y+465),(x+389,y+539),(j-12,floor+5)]
 poly(z,pts,'#150226','#0c041d',2)
 ln(z,[(j-5,floor-60),(j+18,floor-31),(x+365,y+522)],'#8d58b4',2)
 release=t(f,5247,5252)
 if release:arm=loosen(arm,release)
 stamp(z,arm,(349,527),(x+cx+6*release,y+cy),1,30*u+1.5*v-7*release)
 put(z,b,x,y)
 return x+549,y+165
@lru_cache(None)
def grips():
 a=src('04A')
 hand=cut(a,[(165,293),(187,297),(206,307),(232,328),(250,328),(272,346),(262,392),(229,373),(198,378),(164,387),(141,378),(139,372),(164,373),(169,368),(148,369),(121,361),(118,356),(127,355),(164,354),(119,356),(114,353),(114,349),(122,345),(165,337),(164,335),(125,340),(121,338),(123,334),(147,323),(178,316),(165,301)])
 far=cut(a,[(28,335),(36,355),(42,367),(45,381),(38,381),(38,387),(31,387),(28,378),(26,373),(26,364),(22,360),(24,352),(21,344)])
 sleeve=cut(a,[(239,328),(347,327),(393,321),(435,338),(459,368),(458,413),(441,445),(403,468),(350,489),(284,507),(255,522),(231,496),(213,441),(210,390),(219,363),(254,373),(252,346)])
 tuck=cut(src('04B'),[(377,317),(390,277),(403,260),(403,239),(416,229),(437,226),(453,243),(445,225),(436,220),(436,210),(450,214),(467,235),(460,273),(424,303),(410,331)])
 bell=cut(src('04B'),[(334,338),(364,319),(382,314),(400,318),(413,327),(416,347),(388,424),(369,469),(351,482),(321,486),(299,467)])
 return hand,far,sleeve,tuck,bell
def hold(z,x,ax,ay,s,u,v,f):
 a,far,sl,tu,be=grips()
 if f<3650:
  # The far arm passes behind the opaque pot and under the hanging hair.
  if f<=3647:
   poly(z,[(ax+154,ay+347),(ax+199,ay+368),(ax+195,ay+438),(x-73,496),(x-91,453),(ax+146,ay+394)],'#211035','#120c21',2)
   piece=pot().crop((70,260,301,395))
   put(z,piece,x-115,420+round(sin(u*pi*6)))
  # Fingertips hook the far edge. The near shoulder takes up slack as the pot moves.
  gx=x+98+88*(1-s)+223*t(f,3642,3650);gy=463-31*(1-s)-52*t(f,3642,3650)
  ex=ax+290;ey=ay+428
  d=((gx-ex)**2+(gy-ey)**2)**.5;ang=-np.degrees(np.arctan2(ey-gy,ex-gx))
  stamp(z,sl,(244,360),(gx+14,gy),.66,ang,max(.9,d/130))
  stamp(z,a,(224,345),(gx,gy),.82,ang*.23)
  if f<=3644:stamp(z,far,(32,353),(x-98,466),.98)
 if f>=3650:
  # Complete the far hand where it meets the sill.
  poly(z,[(ax+343,ay+455),(ax+348,ay+473),(ax+350,ay+477),(ax+354,ay+477),(ax+357,ay+473),(ax+357,ay+478),(ax+360,ay+480),(ax+365,ay+475),(ax+368,ay+467)],'#ffdfc0','#3c1d30',1)
  poly(z,[(ax+345,ay+455),(ax+349,ay+470),(ax+355,ay+470),(ax+365,ay+464)],'#ffdfc0',None)
 if 3650<=f<=3675:
  w=sin(pi*t(f,3651,3674))
  # Cover the former resting wrist with the folded elbow.
  w=max(0,w)
  poly(z,[(ax+209,ay+449),(ax+243,ay+411),(ax+291,ay+408),(ax+320,ay+432),(ax+339,ay+451),(ax+332,ay+468),(ax+320,ay+474),(ax+283,ay+474),(ax+235,ay+471),(ax+212,ay+465)],'#18092e','#130921',2)
  ln(z,[(ax+235,ay+463),(ax+274,ay+456),(ax+310,ay+438)],'#aa77e3',2)
  ln(z,[(ax+263,ay+466),(ax+299,ay+456),(ax+320,ay+443)],'#553074',2)
  entry=1-t(f,3650,3662)
  hx=ax+302-16*w-198*entry;hy=ay+455-177*w-45*entry
  ex=ax+234;ey=ay+447
  ang=np.degrees(np.arctan2(hx-ex,ey-hy))-14
  d=np.hypot(hx-ex,hy-ey)
  stamp(z,be,(391,322),(hx,hy),max(.65,d/174),-ang)
  stamp(z,tu,(391,322),(hx,hy),.94,-ang*.5+41*entry)

# Hair strand field in head coordinates. Reconnect ink where the baked-in
# pins, their shadows and the older cutouts split the fringe.
def strand(z,x,y,shape,lean,top,bottom):
 # A continuous swept lock joins the native ink above and below the former pin.
 # Warp the sample space longitudinally. Never interpolate in from the old pin edge.
 r=78;x=round(x);y=round(y)
 part=z.crop((x-r,y-r,x+r,y+r))
 yy,xx=np.indices((2*r,2*r),dtype='f');yy-=r;xx-=r
 a=np.array(part)
 y0,y1=top-4,bottom+4
 t=np.clip((yy-y0)/(y1-y0),0,1)
 near_ear=bottom in (38,48)
 # In the wider three-quarter poses the bang curves away from the bun.
 def strand_x(h):
  curve={40:-.0021,44:-.0018,35:-.0028,36:-.0020,38:-.0017,48:-.0019}[bottom]
  return xx+(h-yy)*lean+(h*h-yy*yy)*curve
 def sample(h):
  return cv.remap(a,r+strand_x(h),r+h,cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT_101)
 def smooth(u):
  u=np.clip(u,0,1)
  return u*u*(3-2*u)
 up=sample(y0+.13*(yy-y0));lo=sample(y1+.13*(yy-y1))
 blend=smooth(t*1.5-.25)
 if near_ear:
  blend=np.maximum(blend,smooth((xx+11)/24)*smooth((yy-y0)/24))
 patch=np.clip(up+(lo.astype('f')-up)*blend[:,:,None],0,255).astype('uint8')
 patch[:,:,3]=a[:,:,3]
 # A pre-split pin can leave small interior holes in the original matte.
 closed=cv.morphologyEx(a[:,:,3],cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(17,17)))
 patch[:,:,3]=np.maximum(patch[:,:,3],closed)
 mask=I.new('L',part.size)
 for points in shape:
  D.Draw(mask).polygon([(r+i,r+j) for i,j in points],255)
 d=np.array(mask)
 dist=cv.distanceTransform(255-d,cv.DIST_L2,5)
 # Broad feathered margin bleeds into hair only.
 strength=smooth((13-dist)/10)
 if bottom==36:strength=smooth((7-dist)/5)
 if bottom in (35,36,38,48):
  # Vector hatching follows a gently swept lock across highlight, part and ear.
  # Do not pull in the skin tone of the brow or the far ear.
  if bottom in (35,36):strength=smooth((9-dist)/6)
  slant={35:.08,36:.39,38:.04,48:.13}[bottom]
  guides=xx-slant*yy+.0019*yy*yy
  rgb=patch[:,:,:3].astype('f')
  tint={35:[182,103,224],36:[184,114,232],38:[182,127,228],48:[175,106,225]}[bottom]
  base=np.array(tint)[None,None,:]
  streak=9*np.cos(guides*1.55)+4*np.sin(guides*.72)
  streak-=62*np.exp(-((np.mod(guides+1.0,4.1)-2.05)/.65)**2)
  streak+=13*np.cos(guides*.17)+10*np.cos(.054*yy-.9)
  bang=base+streak[:,:,None]
  bad=smooth((rgb[:,:,0]-rgb[:,:,2]+37)/25)
  weight=np.maximum(bad,.56 if bottom!=36 else .46)
  if bottom==36:weight=np.maximum(weight,smooth((rgb[:,:,1]-136)/26))
  rgb+=weight[:,:,None]*(bang-rgb)
  if near_ear:
   edge=(22 if bottom==48 else 17)+np.sin((yy+3)*.023)*2
   gap=guides-edge
   ink=np.exp(-(gap/.8)**2)
   rgb+=(np.array([40,14,61])[None,None,:]-rgb)*ink[:,:,None]
   if bottom==48:
    # Preserve the edge of the triangular ear above the wide pin.
    strength*=np.maximum(smooth((21-yy)/9),smooth((8-gap)/4))
   else:
    strength*=smooth((guides+25)/9)+smooth((-yy-4)/16)
    strength=np.minimum(strength,1)
  patch[:,:,:3]=np.uint8(np.clip(rgb,0,255))
 z.paste(I.fromarray(patch),(x-r,y-r),I.fromarray(np.uint8(strength*255)))
def finish(b,z,f,n,pt,r):
 sx,sy=pt
 if n==1:
  strand(z,sx,sy,[[(-34,-1),(-15,-7),(2,-35),(10,-9),(31,3),(10,12),(-4,40),(-11,11),(-33,7)]],.04,-36,40)
  bun=(sx+83,sy+11);h=68
 elif n==2:
  strand(z,sx,sy,[[(-39,1),(-14,-10),(-8,-43),(12,-16),(39,-15),(17,5),(14,43),(-7,15),(-35,12)]],.27,-43,44)
  bun=(sx+101,sy-30);h=70
 elif n==3:
  strand(z,sx,sy,[[(-35,2),(-11,-8),(1,-34),(8,-7),(25,1),(7,10),(1,34),(-10,10)]],.08,-35,35)
  bun=(sx+105,sy-15);h=72
 elif n==4:
  if f<3650:
   strand(z,sx,sy,[[(-38,-4),(-16,-13),(-1,-38),(10,-13),(29,3),(17,17),(3,44),(-22,31)]],.08,-38,38)
   bun=(sx+51,sy+3);h=53
  else:
   # Remove surviving tiny satellite near the parting.
   strand(z,sx,sy,[[(-13,21),(-5,8),(8,21),(0,36)],[(-15,-11),(-7,-17),(7,-12),(12,0),(-5,3)]],.32,-15,36)
   bun=(sx+38,sy);h=48
 else:
  strand(z,sx,sy,[[(-41,0),(-11,-13),(0,-55),(17,-19),(35,-7),(16,9),(8,47),(-8,14)], [(-32,30),(-17,14),(-4,24),(-13,44)]],.12,-53,48)
  bun=(sx+85,sy-5);h=88
 memory(b,z,f,n,(sx,sy),bun,h)
 if n!=5 and f<=(624,1929,3102,3692)[n-1]:
  D.Draw(b).rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
  text(b,90,64,'REC',23,'#9e433b');ell(b,78,64,6,6,'#9e433b',None)
 optics(b)
 return b

@lru_cache(None)
def chefparts():
 first=I.open(DUAL/'03_3049_layer.png').convert('RGBA')
 second=I.open(DUAL/'03_3084_layer.png').convert('RGBA')
 # Plate from the shared head, hair, chin support and upper arm.
 shape=[(568,0),(568,630),(527,679),(501,774),(542,840),(595,896),(1376,896),(1376,0)]
 body=cut(first,shape)
 arm0=cut(first,[(275,228),(583,228),(581,601),(519,609),(520,671),(514,831),(515,853),(337,888),(236,680)])
 arm1=cut(second,[(0,420),(497,420),(496,642),(522,756),(525,890),(0,890)])
 # Stem and cap live on a separate plane on release.
 for im,cx,cy in ((arm0,535,418),(arm1,120,594)):
  d=D.Draw(im)
  if im is arm0:
   d.polygon([(515,419),(521,409),(526,408),(530,413),(536,415),(543,411),(556,400),(561,438),(545,439),(542,423),(531,423),(520,429)],(0,0,0,0))
  else:
   d.polygon([(95,588),(114,587),(121,585),(135,594),(139,615),(130,638),(100,638)],(0,0,0,0))
 return body,arm0.crop((220,200,590,890)),arm1.crop((0,420,540,890))
def chef(b,f,v,q,u):
 body,arm0,arm1=chefparts()
 z=blank()
 sc=.71;ox=326-14*v;oy=12+6*v
 a=body.resize((round(body.width*sc),round(body.height*sc)),A)
 put(z,a,ox,oy)
 # The table occludes the cut lower edge of the old recording.
 D.Draw(z).rectangle((0,597,1279,719),(0,0,0,0))
 x0=ox+535*sc;y0=oy+418*sc
 x=x0+(420-x0)*q-46*sin(pi*q)
 y=y0+(228-y0)*q-101*sin(pi*q)
 first=f<3066
 # Pivot the sleeve at its planted end and redirect the wrist during the handoff.
 ex=ox+sc*(488-81*sin(pi*q)-37*q);ey=oy+sc*(737-98*q-48*sin(pi*q))
 p=(315,218) if first else (120,174)
 pivot=(268,534) if first else (453,323)
 a0=atan2(p[1]-pivot[1],p[0]-pivot[0]);a1=atan2(y-ey,x-ex)
 scale=hypot(y-ey,x-ex)/hypot(p[1]-pivot[1],p[0]-pivot[0])
 target=(x+40*u,y-29*u)
 # Sleeve bridge, fixed at the shoulder under the loose silk.
 jx,jy=ox+575*sc,oy+707*sc
 ln(z,[(ex,ey),(jx,jy)],'#120525',96)
 ln(z,[(ex-9,ey+25),(jx+18,jy+21)],'#3b135c',5)
 # Wrist rolls toward camera between the two poses. Project each
 # forearm in its own coordinate space, pivoting about the grip.
 angle=degrees(a0-a1)
 plate=arm0 if first else arm1
 twist=t(f,3058,3066) if first else 1-t(f,3065,3073)
 if twist:
  w,h=plate.size;gridy,gridx=np.indices((h,w),dtype='f')
  # The dark cuff lies further down the joint chain than the grip.
  dx=gridx-p[0];dy=gridy-p[1]
  d=np.hypot(dx,dy)
  roll=(.65 if first else -.60)*twist*np.clip((340-d)/200,0,1)
  c=np.cos(roll);sn=np.sin(roll)
  plate=I.fromarray(cv.remap(np.array(plate.convert('RGBa')),p[0]+dx*c-dy*sn,p[1]+dx*sn+dy*c,cv.INTER_CUBIC),'RGBa').convert('RGBA')
 if 3061<=f<=3070:
  # A narrow in-between at the apex projects the hand edge-on.
  rollin=t(f,3060,3065) if first else 1-t(f,3066,3071)
  temp=blank((560,560))
  stamp(temp,plate,p,(190,98),scale,angle)
  yy,xx=np.indices((560,560),dtype='f');xx-=190;yy-=98
  k=np.interp(yy,[-40,0,62,106,148,205,247],[.24,.27,.36,.22,.15,.05,0]).astype('f')*rollin
  corr=np.interp(yy,[-40,0,53,99,143,220,302],[0,0,-26,-21,0,22,0] if first else [0,0,34,22,0,-22,0]).astype('f')*rollin
  mapped=(xx-.28*np.maximum(0,yy-58))/(1-k)+.28*np.maximum(0,yy-58)+corr
  data=cv.remap(np.array(temp.convert('RGBa')),190+mapped,98+yy-(1 if first else -1)*rollin*27*np.exp(-((yy-216)/80)**2),cv.INTER_CUBIC)
  put(z,I.fromarray(data,'RGBa').convert('RGBA'),target[0]-190,target[1]-98)
 else:stamp(z,plate,p,target,scale,angle)
 # A raised table rim provides the occlusion, including both source crops.
 D.Draw(z).rectangle((0,595,1279,719),(0,0,0,0))
 # Steam comes up from the steak, behind the live pointer.
 steam=blank()
 for j in range(6):
  pp=[(116+90*j+24*sin(i*.04+j+f*.085),476-i) for i in range(0,320,4)]
  ln(steam,pp,(255,251,233,round(54+u*86)),17+round(u*32))
 put(b,steam.filter(IF.BoxBlur(15)))
 finish(b,z,f,3,(ox+924*sc,oy+304*sc),34)
 # A shallow counter edge in front of the sitter.
 poly(b,[(560,597),(591,592),(1279,592),(1279,617),(536,617)],'#cbaf92',N,2)
 for i in range(599,616,4):ln(b,[(612,i),(1279,i)],'#a78978' if i%8==7 else '#dac5af',1)
 ln(b,[(588,595),(1279,595)],W,2)
 for nail in range(596,1278,8):ln(b,[(nail,599),(nail-10,614)],'#987860',1)
 pointer(b,273+147*v,380-120*v,1.03)
 w=round(33+39*q)
 cap=get('76/flight.png').resize((w,w),A).rotate(17-43*q,resample=I.Resampling.BICUBIC)
 put(b,cap,x-w/2,y-w/2)


def pushed(b,scale,c=(640,360)):
 if scale==1:return b
 x,y=c
 return I.fromarray(cv.warpAffine(np.asarray(b),np.float32([[scale,0,x*(1-scale)],[0,scale,y*(1-scale)]]),(1280,720)))
@lru_cache(8)
def cast(path,box,w):
 h=round((box[3]-box[1])*w/(box[2]-box[0]))
 return get(path).crop(box).resize((w,h),A)
def warp(b,x,y,w,h,dx,dy):
 a=b.crop((x-w,y-h,x+w,y+h));j,i=np.indices((h*2,w*2),dtype='f')
 d=(np.sin(pi*i/(2*w))*np.sin(pi*j/(2*h)))**2
 b.paste(I.fromarray(cv.remap(np.asarray(a),i-d*dx,j-d*dy,cv.INTER_CUBIC)),(x-w,y-h))
@lru_cache(1)
def card():
 b=blank((580,405));d=D.Draw(b)
 d.rectangle((25,28,561,390),'#766f7a')
 d.rectangle((20,20,556,382),W,N,4);d.rectangle((20,20,556,54),N)
 d.rectangle((31,64,545,370),None,G,2)
 text(b,36,37,'MEMORY    //    01',24,W)
 for j,c in enumerate([W,U,'#e9ae55']):d.rectangle((482+22*j,31,494+22*j,43),c)
 for x in (58,514):
  for y in (90,335):ln(b,[(x-9,y),(x+9,y)],S,1);ln(b,[(x,y-9),(x,y+9)],S,1)
 for i in range(24):ln(b,[(50,118+8*i),(50+(12 if i%5==0 else 6),118+8*i)],S,1)
 for i in range(64):ln(b,[(78+2*i,320),(78+2*i,343)],N,1+(i*3)%5//3)
 text(b,82,118,'#01',77,N)
 text(b,251,100,'ARCHIVE_HIT',30,U)
 text(b,252,136,'EXEC_0001  /  06',20,S)
 ln(b,[(79,164),(488,164)],N,2)
 for x in range(82,482,7):ln(b,[(x,181),(x+3,175)],S,1)
 text(b,324,339,'EXEC_0001',20,S)
 return b
def one(b,f,base):
 z=blank();u=t(f,577,608);v=t(f,555,576)
 x=553-36*v;press=t(f,579,608)
 y=38+8*v+23*u
 img=cast(P/'565a.png',(486,8,1549,932),708).copy()
 warp(img,260,234,91,85,0,5*v)
 warp(img,264,212,47,21,0,-4*t(f,591,602))
 # One rigid contact patch inside a broader forearm falloff.
 theta=radians(5.2*press)
 mx=(cos(theta)-1)*231+145*sin(theta)
 my=34*press+231*sin(theta)+145*(1-cos(theta))-23*u+2*(u-press)
 yy,xx=np.indices((280,236),dtype='f')
 w=np.clip((215-xx)/139,0,1)*np.clip((yy-3)/91,0,1)*np.clip((279-yy)/48,0,1)
 w=w*w*(3-2*w)
 crop=np.asarray(img.crop((0,346,236,626)))
 img.paste(I.fromarray(cv.remap(crop,xx-w*mx,yy-w*my,cv.INTER_CUBIC)),(0,346))
 by=y+516
 D.Draw(b).rectangle((0,by,1279,719),'#d6c8bb')
 for i in (0,4,17,21,61,63,70):ln(b,[(0,by+i),(1279,by+i)],N if i in (0,61) else W,2)
 for i in range(108):ln(b,[(i*12,by+6),(i*12+8,by+14)],S,1)
 ell(z,873,by+17,256,12,'#a69488',None)
 put(z,img,x,y)
 put(b,card().rotate(-5.2*press,resample=I.Resampling.BICUBIC),(x-495),475-3*v+34*press)
 for r,col,w in [(111,N,3),(105,U,2),(99,S,1)]:
  rr=round(r*(1+.16*u));ell(b,x-231,491-rr+22*u,rr,r,None,col,w)
 D.Draw(b).arc((x-311,304,x-165,470),211,262,W,7)
 sx=x+322;sy=y+177
 return finish(b,z,f,1,(sx,sy),29)
def two(b,f,base):
 b=paper(1).copy();z=blank();v=t(f,1856,1881);u=t(f,1885,1896);roll=t(f,1899,1914)
 for y0 in (421,428,595,601):ln(b,[(0,y0),(1279,y0+12)],'#946c62',2)
 for i in range(21):ln(b,[(30,431+i*8),(737-13*i,441+i*8)],'#dfbf9f',1)
 poly(b,[(0,355),(110,347),(172,385),(106,455),(0,431)],'#b6b4ac')
 for k in range(9):ln(b,[(k*15,365),(k*15-30,442)],W,3)
 leaf(b,249,418,3.77,89,14,'#598273');leaf(b,249,418,4.7,51,8,'#507464')
 ell(b,336,591,211,12,'#4a3a4b',None)
 ex=43*roll;ey=13*roll
 put(b,cast('74/cache/egg.png',(0,0,1672,941),1200),ex,-20+ey)
 for j in (1,2):put(b,cast(f'74/cache/scratch{j}.png',(0,0,1672,941),1200),ex,-20+ey)
 xx=375+46*v+ex;yy=549-64*v+ey
 ln(b,[(375+ex,549+ey),(xx,yy)],W,4)
 a=pi+u*3.7
 if u:D.Draw(b).arc((xx,yy-8,xx+16,yy+8),180,degrees(a),W,3)
 dx=xx+8+8*cos(a)-426;dy=11+9*v
 # Local deformation fixes the wrist to the nail mark without displacing the crown.
 pose=int(f>=1884)+int(f>=1892)+int(f>=1901)
 tx,ty=[(426,550),(434,545),(441,535),(441,533)][pose]
 arm=cast(f'74/cache/actor{pose}.png',(0,0,1672,941),1200).copy()
 travel=yy+8*sin(a)-ty-25*roll-dy
 crop=arm.crop((320,288,698,640))
 Y,X=np.indices((352,378),dtype='f')
 weight=np.clip((Y-15)/100,0,1)*np.clip((361-X)/120,0,1)*np.clip((348-Y)/65,0,1)
 arm.paste(I.fromarray(cv.remap(np.asarray(crop),X+weight*(tx-426),Y-weight*travel,cv.INTER_CUBIC)),(320,288))
 put(z,arm,dx,dy)
 sx=dx+733;sy=dy+236
 # The enamel in the tiny eggplant reflection is rendered from the
 # same clean hair and pin, under the squash of the convex surface.
 echo=z.crop((round(sx-116),round(sy-62),round(sx+84),round(sy+138)))
 strand(echo,116,62,[[(-39,1),(-14,-10),(-8,-43),(12,-16),(39,-15),(17,5),(14,43),(-7,15),(-35,12)]],.27,-43,44)
 draw_pin(echo,116,62,67)
 ref=echo.resize((60,39),A).transpose(I.Transpose.FLIP_TOP_BOTTOM)
 mask=I.new('L',ref.size);D.Draw(mask).ellipse((0,0,59,38),124)
 ref.putalpha(I.fromarray(cv.min(np.asarray(mask.filter(IF.BoxBlur(4))),np.asarray(ref.getchannel('A')))))
 put(z,ref,388+ex,540)
 D.Draw(b).arc((216+ex,469,515+ex,578),230,281,'#9575ab',3)
 zoom=1+.035*v
 b=pushed(b,zoom,(476,460));z=pushed(z,zoom,(476,460))
 sx=(sx-476)*zoom+476;sy=(sy-460)*zoom+460
 finish(b,z,f,2,(sx,sy),27)
 verse(b,f,'Scratchy nail marks on your body',[1837,1861,1875,1900,1911,1920])
 return b
def three(b,f,base):
 z=blank(); v=t(f,3021,3046);q=t(f,3049,3084);u=t(f,3084,3097)
 for x in range(116,1240,68):ln(b,[(x,0),(x-106,470)],'#d6c7be',1)
 D.Draw(b).rectangle((0,461,1279,719),'#e8daca');ln(b,[(0,460),(1279,460)],N,4)
 for j in range(14):ln(b,[(0,475+15*j),(1279,488+j*15)],'#d4c3b4',1)
 ell(b,343,538,310,94,N);ell(b,343,527,310,90,W)
 for rr in (286,279,260):ell(b,343,527,rr,round(rr*.28),None,S)
 # Physical steak from adjacent sear monitor
 core=get(P/'3180.png').crop((666,205,1135,498)).copy()
 a=np.array(core);m=((a[:,:,0].astype('i')>a[:,:,1].astype('i')+8)&(a[:,:,1]<150))|(a[:,:,0]<100)
 contours,_=cv.findContours(m.astype('uint8'),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
 alpha=np.zeros(m.shape,'uint8');cv.drawContours(alpha,[max(contours,key=cv.contourArea)],-1,255,-1)
 core.putalpha(I.fromarray(alpha));core=core.resize((390+round(v*48),126+round(v*25)),A)
 put(b,core,126-24*v,440-10*v)
 chef(b,f,v,q,u)
 verse(b,f,'A fillet mignon covered in mushroom sauce',[2992,2998,3011,3043,3058,3070,3100])
 return b
def four(b,f,base):
 u=t(f,3611,3642);v=t(f,3642,3655);s=t(f,3599,3611)
 cam=22*sin(u*pi)
 x=640-round(255*u)+cam
 b=wall().copy()
 if f>=3677:
  j=round(2200*t(f,3677,3692))-600
  z=blank();poly(z,[(j,0),(j+392,0),(j+57,585),(j-335,585)],(64,48,95,45),None);put(b,z.filter(IF.BoxBlur(33)))
 put(b,pot(),x-185,160+round(sin(u*pi*6)))
 if u>.45:leaf(b,530,526,-.3,61,11,'#9b6ac2')
 z=blank()
 ax=746-153*s-185*u+231*v+cam;ay=58+14*u-21*v+sin(.13*min(f,3677))*2
 if f<3650:
  a=cast('83/cache/LIPS_closed.png',(20,39,705,684),486).copy()
  warp(a,212,193,84,57,-3-2*u,2+3*u)
  warp(a,330,272,100,148,-6*v,6*u)
  sx=ax+277;sy=ay+121
 else:
  a=cast('92/cache/SHIFT.png',(1143,111,1781,865),425)
  sx=ax+297;sy=ay+117
 if f>=3650:
  a=a.copy();warp(a,256,155,90,124,5*sin(pi*t(f,3650,3675)),-4*sin(pi*t(f,3650,3675)))
 put(z,a,ax,ay)
 if f<3650:ln(z,[(ax+127,ay+a.height),(ax+370,ay+a.height)],'#4c3344',4)
 hold(z,x,ax,ay,s,u,v,f)
 finish(b,z,f,4,(sx,sy),23)
 if f<=3698:verse(b,f,"You're the only perfect flower for me",[3608,3614,3620,3631,3657,3677,3689])
 return b
def five(b,f,base):
 s=t(f,5198,5211);u=t(f,5226,5240);v=t(f,5240,5254)
 b=get(P/'5197.png').copy()
 D.Draw(b).rectangle((924,0,1250,35),'#eeeae2')
 text(b,1047,18,f'00:02:{f//30-120:02}.{(f%30)*100//30:02} // F{f}',17,N)
 b.paste(b.crop((1196,271,1251,391)),(1196,394))
 D.Draw(b).rectangle((146,207,1160,565),'#eae3d9')
 x0=191-round(111*s);y0=341-round(298*s);x1=949+round(251*s);y1=464+round(175*s)
 old=paper().copy()
 for j in range(90,1180,14):ln(old,[(j,568),(j+45,618)],T)
 ln(old,[(90,616),(1190,616)],N,4);ln(old,[(90,627),(1190,627)],S,2)
 z=blank();sx,sy=note(old,z,f)
 finish(old,z,f,5,(sx,sy),30)
 b.paste(old.crop((x0,y0,x1,y1)),(x0,y0))
 D.Draw(b).rectangle((x0,y0,x1,y1),None,N,4);D.Draw(b).rectangle((x0-7,y0-7,x1+7,y1+7),None,S,2)
 if f<=5246:
  verse(b,f,'Oh, what?',[5172,5180],148,184,36)
  verse(b,f,"What's it called?",[5219,5225,5231],148,242,33)
 if f>=5270:verse(b,f,"What's",[5270],219,211,38)
 return b
def render(f,base):
 fn=next(fn for fn,(a,e) in zip((one,two,three,four,five),ranges) if a<=f<=e)
 im=fn(paper().copy(),f,base)
 return im.convert('RGB')


