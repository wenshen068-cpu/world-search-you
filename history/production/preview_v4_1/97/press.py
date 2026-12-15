from plate import *
from typecase import cry
steel='#a2aec1';blue='#413654';plum='#4d385f';chalk='#d6d1c8'
def riv(b,x,y,r=6):
 for dr,c in [(1,K),(0,S),(-1,steel),(-2,J),(-3,W)]:dot(b,x,y,r+dr,c)
 ln(b,[x-r*.45,y+r*.45,x+r*.45,y-r*.45],N,2)
def dialring(b,x,y,r,phase=0,c=steel):
 for i in range(72):
  a=phase+i*5
  ln(b,[polar(x,y,r,a),polar(x,y,r-(10 if i%6==0 else 5 if i%2==0 else 3),a)],c,2 if i%6==0 else 1)
def machined(b,x,y,w,h,vertical=False):
 box(b,x+4,y+5,w,h,'#100f21')
 z=silver(h,w).transpose(I.Transpose.ROTATE_90) if vertical else silver(w,h)
 put(b,z,x,y)
 box(b,x,y,w,h,None,K,2);box(b,x+2,y+2,w-4,h-4,None,'#dfd8ce')
 box(b,x+5,y+5,w-10,h-10,None,J)
def race(b,y):
 machined(b,37,y,1206,49)
 box(b,46,y+8,1188,29,K)
 for x in range(48,1231,12):
  poly(b,[(x,y+9),(x+1,y+18),(x+8,y+18),(x+9,y+9)],steel)
  ln(b,[x+1,y+10,x+1,y+17],W)
  poly(b,[(x,y+35),(x+1,y+27),(x+8,y+27),(x+9,y+35)],J)
  ln(b,[x+1,y+27,x+7,y+27],F)
 ln(b,[48,y+22,1231,y+22],F)
 for x in range(61,1220,72):riv(b,x,y+43,4)
def knurl(b,x,y,w,h):
 box(b,x,y,w,h,K,F,1)
 for j in range(4,h-3,5):
  ln(b,[x+3,y+j,x+w-4,y+j],J)
  ln(b,[x+3,y+j+1,x+w-4,y+j+1],S)
@lru_cache(None)
def back():
 b=I.new('RGBA',(1280,720))
 for y in (22,646):
  race(b,y)
  box(b,486,y-3,308,54,K,B,3)
  box(b,497,y+2,286,44,None,F)
  for j in (506,773):riv(b,j,y+24)
 for x in (21,1220):
  machined(b,x,93,38,536,True)
  knurl(b,x+8,109,22,504)
  for yy in range(120,620,72):riv(b,x+19,yy)
 for x in (98,1182):
  for y in (134,578):
   for r,c in [(59,K),(54,F),(51,N),(45,blue),(41,K),(24,J),(19,N),(9,W)]:dot(b,x,y,r,c)
   dialring(b,x,y,49,0)
   for a in range(0,360,60):riv(b,*polar(x,y,32,a),4)
   riv(b,x,y,8)
 for x in range(185,1110,22):
  ln(b,[x,74,x,82 if x%2 else 80],F)
  ln(b,[x,633,x,641],F)
 for i in [128,1152]:
  for y in [216,488]:machined(b,i-84,y,168,21)
 return b
@lru_cache(20)
def deck(t):
 yy,xx=np.ogrid[:720,:1280]
 # Two engraved line screens; the second is pitched 5.2 degrees.
 k=(xx%9<4).astype(float)+((xx+yy*tan(radians(5.2))-t*2)%9<4)
 a=np.uint8([23,27,45]+k[...,None]*[8,9,14])
 if 5<=t<=12:
  d=np.abs(xx-576)+np.abs(yy-360)*.14
  a+=np.uint8((np.abs(d-(t-4)*86)<57)[:,:,None]*[17,28,36])
 b=I.fromarray(a)
 put(b,back(),0,0)
 return b
@lru_cache(None)
def jaw(right):
 a=I.open('claw.png').convert('RGBA').resize((151,252),L)
 return a.transpose(I.Transpose.FLIP_LEFT_RIGHT) if right else a
@lru_cache(None)
def sheet():
 z=flat()
 for i,c in [(0,N),(2,T),(4,N),(11,S)]:box(z,i,i,920-2*i,520-2*i,None,c,2 if i==0 else 1)
 for x in (25,894):
  for y in (27,492):
   dot(z,x,y,10,None,J);ln(z,[x-14,y,x+14,y],J);ln(z,[x,y-14,x,y+14],J)
  for y in range(60,461,5):ln(z,[x-4,y,x+(7 if y%25==0 else 0),y],F)
 for x in range(51,872,9):
  for y,d in [(15,1),(504,-1)]:ln(z,[x,y,x,y+d*(7 if x%45==6 else 3)],J)
 return z
def cable(b,x,y,u,v,release):
 # Cord on glass is initially taut. The released end recoils into the drum.
 q=1-release
 points=[]
 for t in np.linspace(0,q,54):
  points.append((round(x+(u-x)*t),round(y+(v-y)*t+sin(t*pi)*release*170+release*8*sin(t*24))))
 for c,w in [(N,7),('#803e28',5),('#f9b742',3),('#ffeabd',1)]:ln(b,points,c,w)
 for j in range(4,len(points)-2,6):
  tx,ty=points[j];ln(b,[tx-2,ty-2,tx+1,ty+2],A,1)
 if q<1:dot(b,*points[-1],5,Q,N,2)
def press(f):
 x,y,z,ax,ay=camera(f)
 t=tick(min(f,5981),5968)-5968
 b=deck(t).copy()
 u=prog(f,5972,5979)
 for xx in (90,1190):
  for j in range(0,25):
   k=(j*15+round(u*42))%377
   ln(b,[xx-13,153+k,xx+12,153+k],F,2)
 for k,c in [(15,K),(11,B),(7,K),(4,'#a69487')]:box(b,x-460+k,100+k,920,520,c)
 put(b,sheet(),x-460,100)
 for j in (0,1):
  d=1-2*j
  edge=577-460*d
  travel=round((75 if j==0 else 147)*u)
  pivot=edge-d*(52+travel)
  # Flywheel mounted on the lateral slide.
  for v in (246,448):
   box(b,pivot-50,v,100,25,N,F,2)
   for q in range(-42,50,9):ln(b,[pivot+q,v+4,pivot+q-6,v+19],steel,2)
  a=jaw(j)
  px=pivot-(43 if not j else 108);py=354-126
  sh=I.new('RGBA',a.size,N);sh.putalpha(a.getchannel('A').point(lambda v:v*.72))
  put(b,sh,px+7,py+9);put(b,a,px,py)
  for n in range(24):
   aa=15*n+round(u*132*d)
   ln(b,[polar(pivot,354,26,aa),polar(pivot,354,30,aa)],W if n%3==0 else T)
  if f<5979:cable(b,pivot,354,ax,ay+54,prog(f,5972,5979))
  riv(b,pivot,354,9)
 if f<=5974:dot(b,572,434,7,Q,N,2)
 if f>=5981:
  for a in (0,90,180,270):ln(b,[polar(640,380,8,a),polar(640,380,16,a)],U,2)
 arrow(b,572,380)
 cry(b,f)
 return b
