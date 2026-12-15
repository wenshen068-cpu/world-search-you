"""A21 R2, memories 4 and 5. Joint space is in 720p screen pixels."""
from pathlib import Path
import importlib.util, sys, os, math
import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageColor
from functools import lru_cache
from math import sin,cos,pi,sqrt,radians
DIR=Path(__file__).resolve().parent
V=DIR.parents[1]
ART=V.parent/'art_fill_v4_1'
spec=importlib.util.spec_from_file_location('archive_paper',V/'A21_memory/early/scene.py')
old=importlib.util.module_from_spec(spec)
prev=sys.dont_write_bytecode
try:
 sys.dont_write_bytecode=True
 spec.loader.exec_module(old)
finally:
 sys.dont_write_bytecode=prev
from disperse import memory
t,blank,put,ln,ell,text,poly=old.t,old.blank,old.put,old.ln,old.ell,old.text,old.poly
N,W,U,S,T=old.N,old.W,old.U,old.S,old.T
L=Image.Resampling.LANCZOS
def vec(*p):return np.asarray(p,float)
def spin(a):
 c,s=cos(radians(a)),sin(radians(a))
 return np.array([[c,-s],[s,c]])
def blend(a,b,u):return (1-u)*np.asarray(a,float)+u*np.asarray(b,float)

def place(z,src,pivot,point,angle=0,scale=1,hscale=1):
 mat=spin(angle)@np.diag([scale*hscale,scale])
 xy=lambda p:point+mat@(p-np.array(pivot))
 x,y,r,b=src.getbbox()
 corners=np.array([xy(vec(i,j)) for i in (x,r) for j in (y,b)])
 dest=np.floor(corners.min(0)-2).astype(int)
 size=np.ceil(corners.max(0)+2-dest).astype(int)
 m=np.column_stack([mat,xy(vec(x,y))-dest])
 roi=np.asarray(src.crop((x,y,r,b)).convert('RGBa'))
 a=cv.warpAffine(roi,m,tuple(size),flags=cv.INTER_CUBIC)
 put(z,Image.fromarray(a,'RGBa').convert('RGBA'),*dest)
 return xy

# Variable-width, hand-authored Bezier outlines, in a frame moving with each joint.
@lru_cache(None)
def basis(n):
 u=np.linspace(0,1,15)
 return np.stack([math.comb(n,i)*(1-u)**(n-i)*u**i for i in range(n+1)],axis=1)
class Ink:
 def __init__(self,b,center=(0,0),rot=0,k=1,ss=3):
  self.d=ImageDraw.Draw(b)
  self.center=np.asarray(center)*ss
  self.m=spin(rot).T*k*ss
  self.k=k*ss
 def __call__(self,color,edge,w,*paths):
  p=[np.array(paths[0],float)]
  for a in paths[1:]:
   cp=np.array(a,float).reshape(-1,2)
   if len(cp)==1:p.append(cp[0])
   else:p.extend((basis(len(cp))@np.vstack([p[-1],cp]))[1:])
  pts=list(map(tuple,np.rint(self.center+np.asarray(p)@self.m).astype(int)))
  if color:self.d.polygon(pts,fill=color);pts.append(pts[0])
  if edge:self.d.line(pts,fill=edge,width=max(1,round(w*self.k)),joint='curve')
def ink_layer(method,region,ss=3):
 x,y,r,b=map(round,region)
 q=blank(((r-x)*ss,(b-y)*ss))
 method(q,vec(x,y),ss)
 return q.resize((r-x,b-y),L),(x,y)
def over(z,lay):
 im,xy=lay; put(z,im,*xy)
def cut(a,points):return old.cut(a,points)
def region(center,l,r,t,b):
 x,y=center
 return x-l,y-t,x+r,y+b

@lru_cache(None)
def plates():
 # 19_DIFF contains the intact skin, cuffs, collar and the full hair shadows.
 src=Image.open(ART/'19_DIFF/keys/0005_closed.png').convert('RGBA')
 v=np.array(src)
 rgb=v[:,:,:3].astype('f')
 yy,xx=np.indices(v.shape[:2])
 # Exterior paper and the small islands inside the curls are the same flat navy.
 dist=np.linalg.norm(rgb-[22,2,69],axis=2)
 nc,idx,st,_=cv.connectedComponentsWithStats((dist<16).astype('uint8'))
 matte=(st[idx,4]>110)&(idx!=0)
 matte[(yy>155)&(yy<356)&(xx>214)&(xx<435)]=False
 matte[(yy>407)&(xx>275)&(xx<512)]=False
 matte[(yy<108)&(xx>310)&(xx<350)&(yy>73)]=True
 m=np.uint8(255*(~matte))
 m=cv.medianBlur(m,3)
 m=cv.morphologyEx(m,cv.MORPH_OPEN,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
 v[:,:,3]=cv.GaussianBlur(m,(5,5),.73)
 a=Image.fromarray(v)
 # Hair-only plate. Recover fine hatching through the previous star footprint.
 old.strand(a,409,207,[[(-54,12),(-16,-16),(-12,-60),(-5,-60),(17,-20),
              (51,-8),(44,6),(25,23),(17,68),(9,66),(-13,28)]],.15,-61,48)
 head=cut(a,[(90,0),(550,0),(550,263),(460,258),(436,276),(435,319),(416,334),(393,345),(386,353),
    (370,367),(330,396),(276,368),(265,354),(246,350),(218,334),(210,324),(200,316),(125,280)])
 back=cut(a,[(14,444),(159,363),(168,261),(221,248),(240,284),(235,367),(224,474),(218,650),(229,701),(560,707),(570,560),(498,458),(483,397),(436,387),(404,355),(423,223),(492,228),(561,264),(654,343),(717,440),(718,713),(10,715)])
 # Chest retains its native collar and jewellery. Bare shoulders have separate pivots.
 torso=cut(a,[(263,381),(406,364),(443,397),(411,428),(420,528),
   (404,568),(387,650),(343,650),(315,572),(286,528),(282,471),(267,435)])
 left=cut(a,[(231,397),(262,382),(277,423),(289,495),(292,534),(306,563),
   (270,569),(246,545),(253,506),(229,458)])
 right=cut(a,[(447,392),(509,411),(489,505),(491,548),(477,579),(445,594),
    (403,575),(407,529),(416,512),(420,470),(417,427)])
 left=cut(left,[(242,515),(283,515),(296,527),(297,555),(242,553)])
 right=cut(right,[(407,524),(435,540),(465,542),(482,521),(493,534),(490,579),(401,580)])
 return head,back,torso,left,right
@lru_cache(None)
def locks():
 a=Image.open(ART/'19_DIFF/keys/0005_closed.png').convert('RGBA')
 return cut(a,[(225,327),(254,352),(264,378),(270,433),(266,465),(257,490),(243,513),(238,561),
   (250,577),(265,582),(241,580),(225,556),(226,520),(240,486),(250,448),(239,384)]),cut(a,[(391,346),(404,335),(425,322),(424,372),(409,414),(392,460),(391,491),(398,514),(383,502),(379,481),(381,432),(391,382)])

def portrait(gaze,lid):
 h=plates()[0].copy()
 # Scroll each iris behind the original lash line. Narrow sclera masks protect the fringe.
 for x,y,polyline,dx in [(276,308,[(253,300),(265,296),(280,299),(291,311),(288,322),(273,325),(261,319)],5),
    (369,300,[(349,298),(357,292),(372,289),(387,292),(385,306),(379,316),(358,316)],7)]:
  m=Image.new('L',h.size)
  ImageDraw.Draw(m).polygon(polyline,255)
  rect=(x-30,y-23,x+25,y+23)
  q=h.crop(rect)
  v=cv.warpAffine(np.array(q),np.array([[1.,0.,-dx*gaze],[0.,1.,2.8*gaze]]),q.size,flags=cv.INTER_CUBIC)
  h.paste(Image.fromarray(v),rect,m.crop(rect))
 if lid>0:
  for x,y,s in [(268,305,1),(368,299,-1)]:
   def cover(a,offset,ss):
    p=Ink(a,vec(x,y)-offset,16*s,1,ss)
    d=-15+27*lid
    c='#ffe3d1'
    p(c,None,0,(-24,-6),(-15,-25,20,-20,25,-8),(21,d),(0,d+8*lid,-21,d),(-24,-6))
    p('#180a22',None,0,(-27,d-4),(-14,d-3+9*lid,12,d-4+10*lid,24,d),(14,d+3+10*lid,-15,d+5+8*lid,-24,d),(-30,d-7))
   over(h,ink_layer(cover,region((x,y),35,35,26,29)))
 return h
SKIN='#ffe2ca';SHADE='#e7ae99';BORDER='#2b1129';DARK='#130629';PLUM='#27103f';MID='#52276b';LIT='#af82d6';TRIM='#fbd599'
def palm(z,at,angle,k,released):
 # Dorsal outlines from the grip and a bent resting hand. The index settles
 # last, followed by the three flexed finger segments, each with its own nail.
 def paint(a,o,ss):
  q=Ink(a,at-o,angle,k,ss)
  s=released
  def h(p,r):return tuple(blend(p,r,s))
  q(SKIN,BORDER,1.55,(9,-13),h((-7,-13,-15,-27,-30,-29),(-8,-14,-20,-22,-34,-21)),
   h((-41,-30,-50,-32,-56,-43),(-41,-20,-47,-19,-53,-16)),
   h((-60,-48,-65,-44,-61,-35),(-57,-14,-63,-11,-64,-9)),
   h((-59,-29,-51,-23,-48,-17),(-66,-6,-67,-4,-66,-2)),
   h((-56,-13,-55,9,-49,17),(-66,6,-53,18,-45,23)),
   h((-49,22,-42,28,-32,25),(-41,26,-35,30,-23,31)),
   (-16,22,0,11,11,12))
  q(SHADE,None,0,h((-41,25),(-26,30)),h((-40,21,-31,25,-23,18),(-22,28,-24,26,-21,22)),
    (-14,13,1,9,8,7),(8,11),h((-5,11,-19,20,-30,24),(-6,16,-17,25,-25,30)))
  # Proximal and distal sections meet at a distinct knuckle. Individual arc lengths
  # are projected into depth as the palm turns edge-on and the fingers curl down.
  neutral=[((-45,-10),(-69,-9),(-82,-8)),((-45,1),(-68,3),(-88,6)),
           ((-42,12),(-64,15),(-79,19)),((-34,21),(-51,25),(-65,30))]
  curled=[((-58,-3),(-75,9),(-84,26)),((-48,4),(-59,17),(-65,31)),
          ((-38,10),(-45,20),(-50,34)),((-29,15),(-33,26),(-35,32))]
  for i in [3,2,1,0]:
   start,knuckle,end=blend(neutral[i],curled[i],s)
   bend=sin(pi*s)
   knuckle+=vec(-2*bend,-4*bend)
   end+=vec(-2*bend,(i-2)*2*bend)
   width=[5.8,6.,5.5,4.7][i]
   unit=lambda x:x/max(.001,np.linalg.norm(x))
   v1=unit(knuckle-start);v2=unit(end-knuckle)
   n1=vec(-v1[1],v1[0])*width
   n2=vec(-v2[1],v2[0])*width*.79
   n3=(n1+n2)*.5
   top=start+n1;tip=end+n2
   path=[top,(*(.5*(start+knuckle)+n1),*(knuckle+n3)),(*(.5*(knuckle+end)+n2),*tip),
      (*(end+n2+v2*width),*(end-n2+v2*width),*(end-n2)),
      (*(.5*(knuckle+end)-n2),*(knuckle-n3)),(*(.5*(start+knuckle)-n1),*(start-n1))]
   q(SKIN,None,0,*path)
   q(None,BORDER,1.38,*path)
   q(None,'#ca8d84',.74,knuckle+n3*.72,(*(knuckle-v1*1.5),*(knuckle+n3*.16)))
   q('#fff4e5','#da9a93',.55,end-n2*.67,(*(end+v2*width),*(end+n2*.67)),(*(end-v2*6),*(end-n2*.67)))
  q(SKIN,None,0,h((-48,-14),(-61,-7)),h((-50,-6,-48,13,-36,23),(-55,3,-38,20,-27,23)),
      (-24,15),(-19,-8))
  q(None,'#b46263',.9,h((-47,-17),(-66,-2)),h((-40,-18,-37,-18,-35,-20),(-60,-8,-53,-8,-47,-10)))
 over(z,ink_layer(paint,region(at,115,105,103,104)))
def sleeve(z,elbow,wrist,near,hang):
 # Local origin is cuff centre. Depth shortens the projected sleeve, never the hand.
 gap=elbow-wrist
 length=np.linalg.norm(gap)
 theta=math.degrees(math.atan2(gap[1],gap[0]))
 bounds=(*np.minimum(elbow,wrist)-106,*np.maximum(elbow,wrist)+106)
 def paint(a,o,ss):
  p=Ink(a,wrist-o,theta,1,ss)
  h=hang
  e=length
  top='#200d39' if near else '#180b32'
  p(top,'#100820',1.8,(-7,-18),(16,-30,.38*e,-24,.66*e,-30),(e-18,-35,e+32,-35,e+31,9),
    (e+32,34,e+10,35,e-18,36),(.65*e,40,.22*e,41+h,8,46+h),
    (-8,30+h*.58,-15,4,-7,-18))
  p(DARK,None,0,(1,5),(.58*e,31,.74*e,18,e+21,7),(e+31,27,e+6,32,e-13,34),
     (.53*e,35,16,43+h,9,44+h))
  p('#412058',None,0,(e+8,24),(.66*e,32,.33*e,0,19,-21),(.32*e,-2,.79*e,22,e+8,24))
  p(None,LIT,1.2,(8,-19),(.25*e,-29,.39*e,-20,.52*e,-26),(.72*e,-7,e-28,-6,e+8,-15))
  p(None,MID,2,(29,-6),(.35*e,11,.65*e,20,.90*e,16))
  p('#351949',None,0,(e-31,-26),(e+4,-34,e+33,-29,e+26,2),(e+1,-12,e-17,-16,e-31,-26))
  p('#41245d',None,0,(e-35,-21),(e+17,-6,e+18,13),(e+8,6,e-11,4,e-35,-21))
  p(None,'#9970c2',1,(e-28,-26),(e-2,-29,e+10,-21,e+15,-16))
  p(None,'#885aab',.85,(e-17,32),(e+6,33,e+20,31,e+24,17))
  for i in range(6):
   p(None,'#693179',.7,(e+11+i*1.7,12-i),(e+9+i*1.4,18-i*.52))
  p(None,'#e4af89',1.0,(e-8,-25),(e+7,-22,e+11,-20))
  p(None,LIT,1,(18,13),(.45*e,36,.56*e,30,e-11,22))
  p(None,'#71538d',1,(22,37+h),(.45*e,35+h*.3,.68*e,28))
  p('#19082f','#0e0621',1.7,(-6,-18),(3,-24,15,-27,20,-25),(16,0,21,24,32,41+h*.92),
    (22,42+h,8,47+h),(-4,29+h,-17,1,-6,-18))
  p(None,TRIM,1.35,(12,-22),(9,-2,13,25,24,42+h*.76))
  p(None,'#9663bb',1.1,(-4,-15),(-10,1,-3,24+h,10,44+h))
 over(z,ink_layer(paint,bounds))
 return elbow


def arm(z,shoulder,wrist,near,hang):
 d=shoulder[0]-wrist[0]
 # Humerus swings across the chest. Clavicle and elbow are independent of the hand.
 reach=max(0,min(1,(d-108)/(190 if near else 208)))
 theta=(3 if near else 0)+58*reach
 radius=154 if near else 149
 E=shoulder+spin(theta)@vec(0,radius)
 p=plates()[4 if near else 3]
 pivot,end=((456,428),(434,577)) if near else ((258,422),(280,554))
 a0=math.degrees(math.atan2(pivot[0]-end[0],end[1]-pivot[1]))
 def top(a,o,ss):
  q=Ink(a,shoulder-o,theta,1,ss)
  c=SKIN if near else '#f5ccb9'
  q(c,BORDER,1.65,(-25,16),(-30,-7,-26,-30,-7,-35),(11,-40,31,-27,33,-5),
     (36,23,28,51,27,70),(26,91,28,108,24,130),(-23,135),(-29,108,-23,93,-27,67),(-30,44,-25,30,-25,16))
  q('#f5c2ac' if near else '#dc9d8f',None,0,(-25,6),(-19,21,-20,34,-16,44),(-13,58,-19,67,-15,81),(-13,91,-17,107,-5,119),(-22,125),(-23,102,-23,89,-26,65),(-28,43,-22,26,-25,6))
  q(None,'#a76157',.75,(-24,19),(-19,13,-16,7,-14,2))
  q(None,'#ffeede',2.5,(5,-29),(13,-30,23,-20,25,-14))
  for j in range(6):
   q(None,'#c5867b',.52,(-21+j*1.4,88),(-20+j*1.4,93+(j%3)))
  q(None,'#b77d79',.9,(20,59),(16,80,20,85,17,93))
  q(PLUM,DARK,2,(-28,105),(-8,112,14,110,28,102),(31,125,40,154,24,172),
   (2,201,-29,181,-30,161),(-33,144,-31,123,-28,105))
  q(None,TRIM,1.4,(-28,111),(-12,117,14,116,28,108))
  q(None,MID,2,(17,119),(13,136,-8,144,-19,146))
 over(z,ink_layer(top,region(shoulder,204,94,56,205)))
 # The two shoulder plates turn independently around the actual glenohumeral joint.
 place(z,p,pivot,shoulder,theta-a0,(.815 if near else .855))
 return sleeve(z,E,wrist,near,hang)

def lyric(b,f,words,keys,x=90,y=653,sz=29,memo=False):
 # Per-word print stops. A continuous rail keeps the phrase together.
 running=[]
 for w,k in zip(words.split(),keys):
  if f<k:break
  running.append((w,k,round(old.font(sz).getlength(w))+19))
 if not running:return
 h=sz//2+7
 end=x+sum(p[-1]+1 for p in running)-1
 ln(b,[(x-8,y+h+4),(end+5,y+h+4)],N,2)
 if memo:
  for j in range(3):ln(b,[(x-10,y-14+j*13),(x-6,y-14+j*13)],U,3)
 else:
  for i in range(x,end,9):
   ln(b,[(i,y+h+6),(i,y+h+(11 if (i-x)%36==0 else 8))],S,1)
 for w,k,wid in running:
  y1=y-round(3*(1-t(f,k,k+3)))
  hit=f-k<5
  c=U if hit else N
  a=7 if w==running[-1][0] else 0
  poly(b,[(x,y1-h),(x+wid-a,y1-h),(x+wid,y1-h+a),(x+wid,y1+h),(x,y1+h)],c,None)
  text(b,x+9,y1,w,sz,W)
  ln(b,[(x+3,y1+h-3),(x+wid-5,y1+h-3)],'#b489e0' if hit else '#796a89',2)
  x+=wid+1

def shift(f):
 f=min(3679,f)
 push=t(f,3611,3642)
 x=640-255*push+22*sin(pi*push)
 rock=sin(pi*push*6)
 s=t(f,3601,3611)
 lean=t(f,3610,3641)
 turn=t(f,3640,3664)
 pause=t(f,3658,3678)
 breath=sin(.12*(f-3600))
 cx=805+9*(1-s)-107*lean+91*turn-5*pause
 cy=354+10*lean-13*turn+3*pause+1.25*breath
 return x,rock,vec(cx,cy),lean,turn,pause,breath

def bloom(f):
 b=old.wall().copy()
 x,rock,root,u,v,w,air=shift(f)
 target=vec(round(x),round(rock))
 a=t(f,3601,3611)
 # Two noncoincident release arcs. Four fingertips curl over the lip, the near thumb
 # braces the front flange until the pot stops sliding.
 rf=t(f,3642,3663);rn=t(f,3643,3660)
 Fw=blend(target+vec(-44,402),vec(708,489),rf)+vec(21*(1-a),-18*(1-a)-61*sin(pi*rf))
 Nw=blend(target+vec(131,447),vec(792,501),rn)+vec(23*(1-a),-19*(1-a)-39*sin(pi*rn))
 Fangle=-10*sin(pi*rf)-5*rf
 Nangle=-4-5*rn-12*sin(pi*rn)+5*(1-a)
 near_s=root+vec(84-19*u+25*v,6-9*u+15*v)
 far_s=root+vec(-65-6*u+2*v,-9+2*u-5*v)
 angle=-2-7*u+13*v-2*w
 roll=t(f,3643,3656)
 headangle=-5-2*u+10*roll-1.8*w
 headroot=root+vec(-8+5*u+9*roll,-30+4*u-6*roll+3*w)
 gaze=1-t(f,3641,3652)
 lid=t(f,3643,3646)*(1-t(f,3646,3649))
 h=portrait(gaze,lid)
 _,back,shirt,_,_=plates()
 z=blank()
 # Long rear curls trail the neck a few frames and stop against the sill.
 trail=shift(f-3)[2]-root
 
 def neck(q,o,ss):
  p=Ink(q,root-o,angle,.76,ss)
  p(DARK,DARK,1,(-118,-79),(-100,-149,51,-118,105,-66),(148,-8,126,65,165,106),(196,166,162,208,144,278),(-123,309),(-143,186,-134,51,-118,-79))
  p('#291341',None,0,(87,-82),(141,122,153,72,165,204),(100,242))
  p(None,'#8451ad',2,(100,-91),(87,-7,151,123,161,167))
  p(None,'#522e84',4,(103,-79),(99,69,143,94,157,228))
  p(SKIN,BORDER,2,(-97,-12),(-80,-50,50,-34,105,-31),(85,85),(0,104),(-70,85))
  p('#120722',BORDER,2,(-55,-43),(55,-53),(85,158),(-49,130))
  p(SHADE,BORDER,2,(-47,-69),(28,-78),(47,-48),(17,-6),(0,23),(-31,-21))
 over(z,ink_layer(neck,region(root,159,180,104,265)))
 place(z,back,(332,376),headroot,headangle,.759,1-.047*gaze)
 
 place(z,shirt,(345,416),root,angle,.76)
 # Keep the waist behind the window. Arms are still in front of the sill.
 z.paste((0,0,0,0),(0,485,1280,720))
 far=blank()
 Fe=arm(far,far_s,Fw,False,8+9*sin(pi*rf))
 head=blank()
 xy=place(head,h,(332,376),headroot,headangle,.759,1-.047*gaze)
 sx,sy=xy(vec(409,206));bun=xy(vec(481,209))
 # Pot itself stays on the background; clip only the rear plate under it.
 px,py=target[0]-185,160+target[1]
 p=old.pot()
 put(b,p,px,py)
 if x<684:
  # The fallen petal was under the base; it is uncovered by the translating ceramic.
  q=blank();old.leaf(q,545,526,-.3,61,11,'#9b6ac2')
  put(b,q);put(b,p,px,py)
 z.paste((0,0,0,0),(round(px),round(py)),p.getchannel('A'))
 far.paste((0,0,0,0),(round(px),round(py)+264),p.crop((0,264,370,390)).getchannel('A'))
 put(z,far)
 put(z,head)
 over(z,farhand(Fw,Fangle,t(f,3642,3658)))
 Ne=arm(z,near_s,Nw,True,10+10*sin(pi*rn))
 place(z,locks()[0],(236,340),xy(vec(236,340)),headangle*.62-6*u+7*v+trail[0]*.14,.74)
 place(z,locks()[1],(401,337),xy(vec(401,337)),headangle*.72+6*u-6*v+trail[0]*.1,.745)
 palm(z,Nw,Nangle,.90,t(f,3643,3663))
 shadow(b,z,f,[(Ne,1),(Fe,.8),(Nw,rn),(Fw,rf)])
 if f>=3677:
  j=round(2200*t(f,3677,3692))-600
  q=blank();poly(q,[(j,0),(j+392,0),(j+57,585),(j-335,585)],(64,48,95,45),None)
  put(b,q.filter(ImageFilter.BoxBlur(33)))
 memory(b,z,f,4,(sx,sy),bun,85,-headangle+6)
 if f<=3692:
  ImageDraw.Draw(b).rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
  text(b,90,64,'REC',23,'#9e433b');ell(b,78,64,6,6,'#9e433b',None)
 old.optics(b)
 if f<=3698:lyric(b,f,"You're the only perfect flower for me",[3608,3614,3620,3631,3657,3677,3689])
 return b


@lru_cache(None)
def paper_parts():
 body,arm=old.memo()
 source=old.src('05A')
 # Use the adjacent sleeve on the same drawing as the shaded underside of
 # the upper arm. Pivot at the stitched corner on the elbow, hidden by the cuff.
 upper=cut(source,[(371,397),(402,376),(449,360),(461,358),(451,431),(432,471),
                   (425,508),(417,546),(395,548),(380,531),(373,452)])
 # Discard the stock and the two distal segments up to their joint seams.
 arm=arm.copy()
 v=np.array(arm)
 y,x=np.indices(v.shape[:2])
 erase=((x<204)&(x>=163)&(y>=378)&(y<=428))|((x<237)&(x>=200)&(y>=387)&(y<=428))
 v[erase]=0
 return body,Image.fromarray(v),upper

def pinch(grip,r):
 def distal(a,o,ss):
  # The two distal joints separate about the bends while the palm stays intact.
  p=Ink(a,-o,0,1,ss)
  ink='#31121c'
  p(SKIN,None,0,(178.3,378),(191.7,366),(199,370),(193,386),(190-5*r,402),
       (187-6*r,414),(181-8*r,416),(180-6*r,396))
  p(None,ink,1.15,(183.2,372.5),(179,376,178,378,178,380),(178,390,181-9*r,405,180.5-8*r,415.6),
    (185-7*r,418,188-6*r,412,189-5*r,406),(191-4*r,399,190,385,192,382),(193,379,198,377,201,373))
  p(SKIN,None,0,(215,382),(239,380),(240,399),(221,402),(189+7*r,419),(186+7*r,417),(190+4*r,405),(213,391))
  p(None,ink,1.05,(203,375),(213,380,216,384,217,385),(220,379),(217,385),(213,395,195+4*r,398,190+5*r,405),
     (187+7*r,410,185+7*r,416,186+7*r,419.5),(192+7*r,420,203+5*r,403,239,399),(243,398,247,397,249,396))
  p(None,'#dcaca0',.65,(180,388),(181,390,183,390,184,390))
 over(grip,ink_layer(distal,(157,347,253,435),4))
def fold(oldpaper,z,f):
 p=t(f,5205,5227);u=t(f,5226,5241);v=t(f,5240,5249)
 release=t(f,5247,5252)
 body,arm,upper=paper_parts()
 at=vec(438,86)
 elbow=at+vec(349-11*p-36*v,527)
 m=-30*u-1.5*v
 tip=elbow+spin(m)@vec(-165,-108)
 x,y=tip
 end=y+109*(1-u)+19*u
 # A pressed edge rolls into a double thickness rather than simply shrinking in Y.
 ellipse=blank();ell(ellipse,x-23,end,74,8,'#ac9e91',None)
 put(oldpaper,ellipse.filter(ImageFilter.GaussianBlur(2)))
 def ticket(a,o,ss):
  q=Ink(a,tip-o,0,1,ss)
  d=end-y
  r=30+14*u
  l=-44-34*u
  q('#dda034','#392034',1.55,(-62,7),(11,-2),(r,d-4),(l,d+5),(l-8,d-6))
  q('#efb13c','#392034',1.35,(-62,7),(11,-2),(r,d-4),(l+6,d+1),(l-8,d-6))
  q('#f8d581',None,0,(-62,8),(9,-1),(10,2),(-61,11))
  q(None,'#b67a35',.8,(-58,13),(-18,8),(8,5))
  if u>.02:
   q('#cf8527','#8b4c24',.85,(l+6,d+1),(l-8,d-6),(-62,7),(-49+7*u,8))
   q(None,'#f8db9c',1,(l+7,d),(-47+6*u,8))
 over(oldpaper,ink_layer(ticket,region(tip,96,63,10,130)))
 # Small gaze tilt into the note, and settle after release.
 lean=-.56*p-.66*u+.26*release
 hinge=elbow+vec(6*release,0)
 shoulder=at+vec(430,360)
 theta=math.degrees(math.atan2(*(shoulder-hinge)))-180
 theta=(theta+180)%360-180
 place(z,upper,(404,542),hinge+vec(3,-9),-theta-2,1.0,1.18)
 grip=arm.copy()
 # The opposing distal joints pivot away from one another only after the fold is flat.
 pinch(grip,release)
 place(z,grip,(349,527),hinge,m+7*release)
 xy=place(z,body,(405,539),at+vec(405,539),lean,1)
 star=xy(vec(549,165))
 old.strand(z,*star,[[(-41,0),(-11,-13),(0,-55),(17,-19),(35,-7),(16,9),(8,47),(-8,14)], [(-32,30),(-17,14),(-4,24),(-13,44)]],.12,-53,48)
 contact=Image.new('L',oldpaper.size)
 c=ImageDraw.Draw(contact)
 c.ellipse((hinge[0]-97,hinge[1]-4,hinge[0]+85,hinge[1]+9),round(93*t(f,5200,5212)*(1-t(f,5254,5259))))
 oldpaper.paste('#614457',(0,0,1280,720),contact.filter(ImageFilter.GaussianBlur(5)))
 memory(oldpaper,z,f,5,star,xy(vec(637,161)),88,-lean)
 old.optics(oldpaper)

def query(f):
 s=t(f,5198,5211)
 b=old.get(old.P/'5197.png').copy()
 draw=ImageDraw.Draw(b)
 draw.rectangle((924,0,1250,35),'#eeeae2')
 text(b,1047,18,f'00:02:{f//30-120:02}.{(f%30)*100//30:02} // F{f}',17,N)
 b.paste(b.crop((1196,271,1251,391)),(1196,394))
 draw.rectangle((146,207,1160,565),'#eae3d9')
 x0=191-round(111*s);y0=341-round(298*s);x1=949+round(251*s);y1=464+round(175*s)
 desk=old.paper().copy()
 for j in range(90,1180,14):ln(desk,[(j,568),(j+45,618)],T)
 ln(desk,[(90,616),(1190,616)],N,4);ln(desk,[(90,627),(1190,627)],S,2)
 fold(desk,blank(),f)
 b.paste(desk.crop((x0,y0,x1,y1)),(x0,y0))
 draw.rectangle((x0,y0,x1,y1),None,N,4)
 draw.rectangle((x0-7,y0-7,x1+7,y1+7),None,S,2)
 if f<=5246:
  lyric(b,f,'Oh, what?',[5172,5180],148,184,36,True)
  lyric(b,f,"What's it called?",[5219,5225,5231],148,242,33,True)
 if f>=5270:lyric(b,f,"What's",[5270],219,211,38,True)
 return b

def render(f,base):
 if 3599<=f<=3702:b=bloom(f)
 elif 5198<=f<=5275:b=query(f)
 else:raise ValueError(f'F{f} outside sill')
 rgb=np.array(b.convert('RGB'))
 np.maximum(rgb,np.array([15,12,27],dtype='uint8'),out=rgb)
 rgb[np.all(rgb==[225,68,92],axis=-1)]=[213,78,102]
 return Image.fromarray(rgb)


def farhand(at,angle,u):
 # Visible outer knuckle to shorter little finger. Thumb wraps behind the rim.
 def digit(a,o,ss):
  q=Ink(a,at-o,angle,.91,ss)
  def tween(p,r):return tuple(blend(p,r,u))
  # separate bent thumb appears when the wrist comes off the back lip
  q('#eab59e',BORDER,1.4,(-18,2),tween((-29,6,-28,21,-28,24),(-39,4,-47,11,-49,20)),
     tween((-26,27,-17,26,-13,21),(-52,26,-39,24,-35,21)),(0,8))
  q('#f8d4ba',BORDER,1.48,(9,-13),
    tween((-3,-11,-19,-9,-28,-4),(-3,-12,-27,-7,-42,-8)),
    tween((-37,-2,-45,5,-47,14),(-53,-6,-69,-1,-72,6)),
    tween((-50,19,-50,29,-48,36),(-76,9,-84,18,-87,24)),
    tween((-46,41,-42,40,-40,36),(-88,29,-82,31,-77,28)),
    tween((-39,25),(-62,15)),
    tween((-40,35,-42,43,-39,50),(-68,20,-71,23,-75,28)),
    tween((-38,56,-31,56,-30,50),(-78,35,-72,37,-66,34)),
    tween((-27,30),(-51,22)),
    tween((-27,44,-29,49,-26,54),(-54,25,-59,27,-62,32)),
    tween((-24,58,-17,58,-16,53),(-65,38,-59,40,-53,38)),
    tween((-15,31),(-40,27)),
    tween((-14,35,-15,44,-12,47),(-43,30,-48,33,-50,35)),
    tween((-10,52,-5,51,-4,47),(-55,39,-47,43,-40,39)),
    tween((-3,42,-3,29,0,23),(-28,34,-27,29,-16,27)),
    tween((2,17,3,13,11,11),(-9,24,-1,16,10,13)))
  q('#d99a8c',None,0,(8,5),tween((-3,6,-2,12,-8,20),(-11,9,-17,20,-30,19)),
      tween((-11,27,-5,30,-7,44),(-37,21,-36,30,-44,35)),
      tween((-4,37,-6,31,1,19),(-31,31,-28,27,-17,25)),(9,11))
  for j,(x,y,l,r) in enumerate([(-45,35,-83,25),(-35,50,-71,32),(-22,52,-58,35),(-10,46,-45,37)]):
   k,m=blend((x,y),(l,r),u)
   q('#ffe6de','#c78c84',.68,(k-2,m-2),(k-.5,m-6,k+3,m-4,k+3,m-1),(k+2,m+2,k-2,m+2,k-2,m-2))
   q(None,'#bb7462',.74,(k-2+8*u,m-10+2*u),(k+1+8*u,m-12+2*u,k+3+8*u,m-10+2*u))
  for x,y in [(-35,12),(-24,9),(-12,11)]:
   q(None,'#d0907c',.72,(x-15*u,y),(x-15*u+4,y-1,x-15*u+6,y+1))
 return ink_layer(digit,region(at,105,45,49,78))

def shadow(b,z,f,joints):
 # Cast ink stays on the ledge and pot. It does not enter the pin's flight path.
 shade=Image.new('L',b.size)
 q=ImageDraw.Draw(shade)
 for i,((x,y),a) in enumerate(joints):
  if not a:continue
  if i<2:x0,y0=x-43,max(495,y+36)
  else:x0,y0=x-51,y+40
  q.ellipse((x0-74,y0-7,x0+75,y0+6),round(109*a))
 opacity=t(f,3600,3610)*(1-t(f,3680,3686))
 mask=shade.filter(ImageFilter.GaussianBlur(4))
 mask.paste(0,(0,0,1280,489))
 # Pot is opaque to the projected light, except local fingertip occlusion.
 x,rock,*_=shift(f)
 mask.paste(0,(round(x)-185,160+round(rock)),old.pot().getchannel('A'))
 high=z.getchannel('A').filter(ImageFilter.GaussianBlur(4))
 high.paste(0,(0,0,1280,415))
 out=Image.new('L',b.size)
 out.paste(high,(3,6))
 oc=np.maximum(.19*np.array(out),.65*np.array(mask))*opacity
 b.paste('#3c243a',(0,0,1280,720),Image.fromarray(oc.astype('uint8')))

