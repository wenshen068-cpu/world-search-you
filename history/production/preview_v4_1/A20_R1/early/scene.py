from motif import relic
"""A20 / memories 1–5. Integer global frames. R1."""
from pathlib import Path
from functools import lru_cache
from math import *
from PIL import Image as I,ImageDraw as D,ImageFont as F,ImageFilter as IF
import cv2 as cv,numpy as np
from motif import line,star
P=Path(__file__).resolve().parent
V=P.parents[1]
N='#232236';W='#fff8e6';S='#8c8190';U='#724295';T='#dcd1c6';G='#bc8f49';C='#b04b49'
A=I.Resampling.LANCZOS
ranges=[(555,644),(1856,1980),(3021,3115),(3599,3712),(5198,5275)]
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
def finish(b,z,f,n,pt,r):
 a,e,last=[(622,625,626),(1925,1930,1931),(3097,3103,3105),(3686,3693,3695),(5258,5266,5269)][n-1]
 if n!=5:
  D.Draw(z).rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
  text(z,90,64,'REC',23,'#9e433b');ell(z,78,64,6,6,'#9e433b',None)
 if f<e:
  if f>=a:
   u=(f-a)/(e-a);s=[10,20,40][int(u*3)]
   z=z.resize((1280//s,720//s),I.Resampling.BOX).resize((1280,720),I.Resampling.NEAREST)
   z.putalpha(z.getchannel('A').point(lambda x:x*(1-.53*u)))
  put(b,z)
 relic(b,n,f)
 star(b,*pt,r,1-.32*t(f,e+5,e+9))
 optics(b)
 return b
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
 if f>=635:
  b=base.convert('RGBA');u=t(f,635,644)
  pointer(b,919-36*u,223+55*u,.9)
  return b
 z=blank();u=t(f,577,608);v=t(f,555,576);l=t(f,609,624)
 x=553-36*v;y=38+8*v+23*u
 img=cast(P/'565a.png',(486,8,1549,932),708).copy()
 warp(img,260,234,91,85,0,5*v)
 warp(img,264,212,47,21,0,-4*t(f,591,602))
 warp(img,44,478,125,141,0,15*u)
 by=y+516
 D.Draw(b).rectangle((0,by,1279,719),'#d6c8bb')
 for i in (0,4,17,21,61,63,70):ln(b,[(0,by+i),(1279,by+i)],N if i in (0,61) else W,2)
 for i in range(108):ln(b,[(i*12,by+6),(i*12+8,by+14)],S,1)
 ell(z,873,by+17,256,12,'#a69488',None)
 put(z,img,x,y)
 put(b,card().rotate(-5.2*u,resample=I.Resampling.BICUBIC),(x-495),475-3*v+34*u)
 for r,col,w in [(111,N,3),(105,U,2),(99,S,1)]:
  rr=round(r*(1+.16*u));ell(b,x-231,491-rr+22*u,rr,r,None,col,w)
 D.Draw(b).arc((x-311,304,x-165,470),211,262,W,7)
 if l:
  for i in range(3):D.Draw(z).arc((x-357-i*6,268-i*6,x+31+i*6,653+i*6),270,270+90*l,G,1+i%2)
 sx=x+322;sy=y+177
 return finish(b,z,f,1,(sx+(x+34-sx)*l,sy+(527-sy)*l),29)
def two(b,f,base):
 if f>=1940:
  z=np.array(base.convert("RGB"))
  if f<=1955:
   a=z[528:550,450:470].copy();m=(a[:,:,0]>90)&(a[:,:,1]>90)&(a[:,:,2]>83)&(a[:,:,0]>a[:,:,2]*.87)

   wid=round(20*t(f,1951,1955));m[:,:wid]=False
   m[:,max(0,round(np.interp(f,[1940,1948,1955],[20,20,6]))):]=False
   z[528:550,450:470][m]=[43,29,63]
  return I.fromarray(z).convert('RGBA')
 b=paper(1).copy();z=blank();v=t(f,1856,1881);u=t(f,1885,1896);roll=t(f,1899,1914)
 for y0 in (421,428,595,601):ln(b,[(0,y0),(1279,y0+12)],'#946c62',2)
 for i in range(21):ln(b,[(30,431+i*8),(737-13*i,441+i*8)],'#dfbf9f',1)
 poly(b,[(0,355),(110,347),(172,385),(106,455),(0,431)],'#b6b4ac')
 for k in range(9):ln(b,[(k*15,365),(k*15-30,442)],W,3)
 leaf(b,249,418,3.77,89,14,'#598273');leaf(b,249,418,4.7,51,8,'#507464')
 ell(b,336,591,211,12,'#4a3a4b',None)
 ex=43*roll;ey=13*roll
 put(b,cast('74/cache/egg.png',(0,0,1672,941),1200),ex,-20)
 for j in (1,2):put(b,cast(f'74/cache/scratch{j}.png',(0,0,1672,941),1200),ex,-20+ey)
 xx=375+46*v+ex;yy=549-64*v+ey
 ln(b,[(375+ex,549+ey),(xx,yy)],W,4)
 a=pi+u*3.7
 if u:D.Draw(b).arc((xx,yy-8,xx+16,yy+8),180,degrees(a),W,3)
 dx=xx+8+8*cos(a)-426;dy=11+9*v
 # Local deformation fixes the wrist to the nail mark without displacing the crown.
 arm=cast('74/cache/actor0.png',(0,0,1672,941),1200).copy()
 travel=yy+8*sin(a)-550-25*roll-dy
 crop=arm.crop((320,288,698,640))
 Y,X=np.indices((352,378),dtype='f')
 weight=np.clip((Y-15)/100,0,1)*np.clip((361-X)/120,0,1)*np.clip((348-Y)/65,0,1)
 arm.paste(I.fromarray(cv.remap(np.asarray(crop),X,Y-weight*travel,cv.INTER_CUBIC)),(320,288))
 put(z,arm,dx,dy)
 sx=dx+733;sy=dy+236
 k=t(f,1911,1927)
 if k:
  for j in range(round(36*k)):
   ln(z,[(390+1080*k+j*3,594),(747+1080*k+j*3,96)],'#3a2151',5)
 ref=z.crop((round(sx-100),round(sy-50),round(sx+23),round(sy+150))).resize((60,39),A).transpose(I.Transpose.FLIP_TOP_BOTTOM)
 mask=I.new('L',ref.size);D.Draw(mask).ellipse((0,0,59,38),124)
 ref.putalpha(I.fromarray(cv.min(np.asarray(mask.filter(IF.BoxBlur(4))),np.asarray(ref.getchannel('A')))))
 put(z,ref,388+ex,540)
 D.Draw(b).arc((216+ex,469,515+ex,578),230,281,'#9575ab',3)
 zoom=1+.035*v
 b=pushed(b,zoom,(476,460));z=pushed(z,zoom,(476,460))
 sx=(sx-476)*zoom+476;sy=(sy-460)*zoom+460
 finish(b,z,f,2,(sx+(496-sx)*k,sy+(481-sy)*k),27)
 verse(b,f,'Scratchy nail marks on your body',[1837,1861,1875,1900,1911,1920])
 return b
@lru_cache(8)
def hand(w,flipped):
 a=get('74/cache/actor0.png').crop((570,594,889,778)).copy()
 mask=I.new('L',a.size)
 D.Draw(mask).polygon([(1,0),(270,0),(307,21),(296,77),(271,78),(211,113),(112,181),(0,181)],255)
 a.putalpha(I.fromarray(cv.bitwise_and(np.asarray(a.getchannel('A')),np.asarray(mask))))
 a=a.resize((w,round(w*184/319)),A)
 return a.transpose(I.Transpose.FLIP_LEFT_RIGHT) if flipped else a
def reach(b,x,y,tx,ty,w=156,flip=False):
 s=-1 if flip else 1
 h=hand(w,flip);xx=x-.07*w*s; yy=y-.53*w
 q=xx+.8*w*s;r=yy+.11*w
 a=atan2(ty-r,tx-q);vx=-sin(a);vy=cos(a)
 def side(u,width):
  return (q+(tx-q)*u+vx*width,r+(ty-r)*u+vy*width)
 def stripe(u,v,c,h1,h2):
  poly(b,[side(u,-h1),side(v,-h2),side(v,h2),side(u,h1)],c,'#140e20',2)
 ell(b,tx,ty,w*.224,w*.224,'#1d1231','#150f28')
 ell(b,q,r+4,w*.125,w*.103,'#f9d7b3',N)
 stripe(.04,1,'#1d1231',w*.17,w*.222)
 poly(b,[side(.05,-w*.17),side(.95,-w*.22),side(.66,-w*.09),side(.39,-w*.14)],'#36234d',None)
 poly(b,[side(.77,w*.20),side(.94,w*.21),side(.9,w*.16),side(.65,w*.02)],'#4b2f67',None)
 for k in (.67,.73):ln(b,[side(k,-w*.18),side(k+.13,-w*.06)],'#8f71a8',1)
 for k,c in [(.11,'#d19a42'),(.19,'#4c2e64')]:stripe(k,k+.03,c,w*.18,w*.187)
 ln(b,[side(.21,w*.15),side(.79,w*.23)],'#9b6baf',2)
 put(b,h,xx-w if flip else xx,yy)
def three(b,f,base):
 if f>=3113:
  b=base.convert("RGB");b.paste(get(P/'3116.png').crop((300,158,550,334)),(300,158))
  b.paste(get(P/'3116.png').crop((581,0,1244,233)),(581,0))
  D.Draw(b).rectangle((1040,3,1242,32),'#e9e3da')
  text(b,1047,18,f'00:01:43.{(f%30)*100//30:02} // F{f}',17,N)
  return b.convert('RGBA')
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
 ax=665-22*v;ay=53+15*v
 person=cast(P/'host.png',(0,0,724,724),551).copy()
 warp(person,259,222,98,62,-4,3*v)
 put(z,person,ax,ay)
 poly(z,[(ax+245,ay+390),(ax+306,ay+390),(ax+300,ay+408),(ax+276,ay+424),(ax+252,ay+411)],'#1b102b',None)
 poly(z,[(ax+251,ay+421),(ax+276,ay+409),(ax+298,ay+421),(ax+276,ay+445)],'#ac76e5',None)
 ln(z,[(ax+276,ay+387),(ax+276,ay+442)],G,2)
 star(z,ax+276,ay+405,12)
 ell(z,ax+276,ay+500,119,9,'#aaa5b1','#47394c',2)
 D.Draw(z).arc((ax+158,ay+493,ax+393,ay+511),185,248,W,1)
 reach(z,ax+292,ay+321,ax+390,ay+450,128)
 x=628-208*q-32*sin(pi*q);y=398-170*q-68*sin(pi*q)
 reach(z,x-23+u*178,y-12-64*u,ax+140,ay+451,150)
 # Cloud of surface steam, behind today's pointer
 steam=blank((1280,720))
 for j in range(8):
  pp=[(95+119*j+24*sin(i*.061+j+f*.095),481-i) for i in range(0,385,5)]
  ln(steam,pp,(255,251,228,round(68+u*145)),19+round(u*43))
 put(z,steam.filter(IF.BoxBlur(20)))
 finish(b,z,f,3,(ax+343,ay+156),35)
 pointer(b,273+147*v,380-120*v,1.03)
 cap=get('76/flight.png').resize((76,76),A).rotate(30*(1-q),resample=I.Resampling.BICUBIC)
 put(b,cap,x-38,y-38)
 verse(b,f,'A fillet mignon covered in mushroom sauce',[2992,2998,3011,3043,3058,3070,3100])
 return b
def four(b,f,base):
 if f>=3703:
  b=base.convert('RGBA')
  u=t(f,3703,3712)
  if f<3712:
   dst=get(P/'3703.png').crop((570,389,692,483));a=np.array(dst)
   mask=I.fromarray(((a[:,:,0]<167)&(a[:,:,1]<138)).astype('uint8')*255)
   b.paste(b.crop((571,231,693,325)),(570,389),mask)
   leaf(b,530+50*u,526-126*u,-.3+.92*u,61+62*u,11+5*u,'#754589')
  return b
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
 ax=746-153*s-185*u+231*v+cam;ay=58+14*u-21*v+sin(.13*f)*2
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
 if f<3651:
  reach(z,x+49+214*(1-s)+v*209,454-101*v,ax+322,ay+402,124)
  reach(z,x-99+253*(1-s)+v*386,454-40*v,ax+143,ay+407,115,False)
 if 3651<=f<=3674:
  w=sin(pi*t(f,3651,3674))
  # Move up from the actual crossed wrist; no resting duplicate under the new sleeve.
  # Fold over the inactive cuff during the tuck.
  ell(z,ax+296,ay+451,66,22,'#17092e','#140822',2)
  for r in (25,30):D.Draw(z).arc((ax+250-r,ay+427,ax+250+r,ay+484),192,335,G,2)
  reach(z,ax+246+81*w,ay+447-267*w,ax+209,ay+385,111)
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
 for j in range(90,1180,14):ln(old,[(j,509),(j+45,559)],T)
 ln(old,[(90,557),(1190,557)],N,4);ln(old,[(90,568),(1190,568)],S,2)
 z=blank()
 p=t(f,5205,5227)
 person=cast('83/cache/LIPS_closed.png',(20,39,705,684),round(498+38*p))
 x=554-round(61*p);y=558-person.height
 put(z,person,x,y)
 reach(z,x+219,y+291,x+170,516,109,True)
 sx=x+person.width*.566;sy=y+person.height*.265
 cx=445-45*p-37*v;cy=510+39*v
 w=188+22*v;h=154*(1-u)+44*u
 ell(old,cx+8,cy+19,w*.68,19,'#a99e9c',None)
 poly(old,[(cx-w/2,cy-h),(cx+w/2,cy-h-21*(1-u)),(cx+w/2+17,cy+4),(cx-w/2+9,cy+20)],'#e8c180')
 ln(old,[(cx-w/2+3,cy-h+7),(cx+w/2-5,cy-h-15*(1-u)+6)],W,3)
 poly(old,[(cx-w/2+9,cy+20),(cx-w/2+34,cy+17),(cx-w/2+8,cy-1)],'#fff0b7',N,1)
 reach(z,cx-23+101*(1-p),cy-h+24+17*v,x+314,510,144)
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

