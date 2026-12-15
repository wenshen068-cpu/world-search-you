from build import *
import mini_pairs as cells,press
orig=cells.stage
out=ROOT/'Life_R2';out.mkdir(exist_ok=True)
def pan(t,j):
 a1=seq(t,0,0,4,6,8,-14,13,2,16,0)
 x=seq(t,0,278,6,259,14,237+j*6,20,237+j*6,28,278)
 y=seq(t,0,41,12,32,16,32,18,37,21,32,29,41)
 for k in [0,1,2]:
  with tr(74+23*k,62,0,.8,.85):
   draw('M-8 0 Q-12 -9 -2 -14 L0 -22 Q15 -3 7 0 Z',pink,N,1.4)
   draw('M-4 0 L1 -12 L4 0',L)
 box(40,60,110,9,inkblue,N,2,3);line(45,62,145,62,G,1.2)
 with tr(57,43,a1):
  for w,c in [(12,N),(8,wood),(2,oak)]:line(-49,-16,12,0,c,w)
  bolt(-44,-14,2.8)
  draw('M-4 -4 Q3 21 65 12 Q80 10 86 -5 Z',grad(0,0,86,0,B,A,D,N),N,2.4)
  oval(41,-5,45,9,N,G,2)
  for xx in [8,18]:bolt(xx,3,3)
 with tr(x,y,-11+5*j,.74):
  poly([(0,0),(-17,30),(-6,26),(-6,44),(6,44),(6,26),(17,30)],W,N,3)
 k=q(t,7,17)
 if t<27:
  angle=radians(a1)
  mx=mix(57+42*cos(angle),x,k);my=mix(max(24,31+29*sin(angle)),y-2,k)-1.6*sin(k*pi)
  if 8<=t<=15:
   for i in [0,1]:line(mx-45,my+i*6,mx-25,my+i*6-1,cream,1.4)
  with tr(mx,my,-12*sin(pi*k)+8*sin(2*pi*k),1-q(t,23,27)):
   draw('M-23 0 C-19 -25 16 -25 23 0 Z',grad(0,-18,0,0,pink,'#b03c32'),N,2)
   oval(0,0,23,5,cream,N,1.8)
   for u in range(-4,5):line(u*3,-2,u*4,2,wood,1)
   for xx,yy in [(-11,-7),(0,-13),(9,-7)]:dot(xx,yy,2.8,W)
 if 17<=t<=21:
  for s in [-1,1]:line(x+s*27,y-9,x+s*36,y-13,L,2)
def cup(x,y,mirror,tilt,s,kind):
 with tr(x,y,0,mirror*s,s):
  oval(0,0,27,4,a(N,.69))
  oval(22,-19,11,9,None,N,8);oval(22,-19,11,9,None,cream,4)
  draw('M-22 -32 L-17 -5 Q-15 2 12 0 Q18 -1 19 -9 L22 -32 Z',grad(-21,0,20,0,*([U,H,'#bc89da',D] if kind else [teal,W,green,teal])),N,2.1)
  oval(0,-32,22,6,cream,N,2)
  with tr(0,-32,tilt*mirror):oval(0,0,18,3.6,wood,N,.9);line(-10,-1,-5,-2,W,1)
  for u in [-12,0,12]:
   if kind:poly([(u-4,-14),(u,-19),(u+4,-14),(u,-9)],L,N,.85)
   else:arc(u,-18,6,0,180,N,1.5,5)
def table(t,j):
 rock=seq(t,0,0,6,6,10,-2,12,3,16,0,19,1,22,0)
 pad=q(t,7,16)-q(t,26,31)
 box(0,61,160,11,wood,N,1.5);line(0,63,159,63,oak,1.6)
 with tr(23,12,rock):
  deck(-31,1,143,8,8)
  for x,h in [(0,48),(82,39)]:
   box(x-10,9,20,h-8,grad(x-10,0,x+10,0,wood,oak,wood),N,2)
   box(x-14,h-13,28,14,gradmetal(x,14),N,2,2)
   bolt(x,h-6,4.4)
   line(x-6,14,x-6,h-16,cream,1.1)
 with tr(194-88*pad,59):
  clip(-194+88*pad,-59,159,72)
  poly([(-26,1),(-14,-8),(25,-5),(22,1)],cream,N,1.6)
  ln([(-21,-1),(15,-3),(24,-5)],wood,1)
 with tr(242,53,rock*.54):
  deck(-90,1,176,7,12)
  for n,x in enumerate([-27,26]):
   k=t-n*2
   angle=seq(k,0,0,6,-8,10,7,14,-7,18,5,22,-2,26,0)
   cup(x,0,-1 if n==0 else 1,angle,1.11 if n else .88,n)
   for i in range(2):
    u=(k+10*i+2*j)%20
    with tr(x+i*8-3,(-38 if n else -31)-u*.57):
     draw('M0 0 Q-4 -4 0 -8 Q4 -11 2 -14',None,a(W,.84*sin(u*pi/20)),1.5)
@cache(540)
def revised(g,j,t):
 if g not in (1,3):return orig(g,j,t)
 surf=sk.Surface(1280,288);old=getattr(press,'b',None);press.b=surf.getCanvas();press.b.scale(4,4)
 press.b.clear(rgb('#325b60' if g==1 else '#514163'))
 for x in range(-72,320,9):line(x,0,x+72,72,a(H,.16),1)
 (pan if g==1 else table)(t,j)
 for x in (0,160):
  for i in (x+7,x+153):
   for y in (6,66):bolt(i,y,2.3)
  box(x+1,1,158,70,None,W,2)
 press.b=old
 return I.fromarray(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)[:,:,:3]).resize((320,72),I.Resampling.LANCZOS)
def proof():
 cells.stage=revised
 I.fromarray(grid(6719)).save(out/'6719.png')
 z=I.new('RGB',(1280,576))
 for j,t in enumerate([2,9,17,22]):
  for i,g in enumerate([1,3]):z.paste(revised(g,j,t).resize((640,144),I.Resampling.LANCZOS),(i*640,j*144))
 z.save(out/'life.png')
if __name__=='__main__':proof()
