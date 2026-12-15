from base import *

beats=(4369,4382,4395,4401,4414,4427)
def impulse(f,k):
 return float(np.interp(f-k,[-1,0,2,6],[0,1,.72,0]))

def ribbon(f):
 # Fixed junctions measured upstream from the nip. Round arch is creased in place.
 f=min(f,4427)
 steps=[prog(f,k-1,min(4427,k+2)) for k in beats]
 load=sum(steps)
 hit=[impulse(f,k) for k in beats]
 def fold(x,span,high,start,sign,recoil):
  rise=prog(f,start,start+12)
  crease=prog(f,start+6,start+15)
  h=rise*high
  def at(u):
   wave=(1-crease)*sin(pi*u)+crease*(1-abs(2*u-1))
   return (x-span*u-recoil*wave,394+sign*h*wave)
  return [at(i/12) for i in range(13)]
 front=fold(954,51,31+2*load+6*hit[0],4332,-1,7*hit[0]+1.8*load)
 back=fold(903,54,24+2*load+6*impulse(f,4371)+7*hit[1],4350,1,10*impulse(f,4371)+1.4*load)
 third=fold(849,58,34+7*hit[3],4381,-1,7*hit[2])
 last=fold(791,62,36+7*hit[4]+9*hit[5],4400,1,8*hit[4])
 return np.array([(980.,394.)]+front+back[1:]+third[1:]+last[1:]),load

def runlength(p):
 return np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]

def phase(f):
 if f<4329:return 10*(f-4329)
 p,load=ribbon(f)
 return runlength(p)[-1]-251

def recoil(f,k,j):
 # Delayed kick travels one column every two frames, then latches.
 return sum(impulse(f,b+min(4,max(0,4427-b))+2*(7-k)+abs(j-2)) for b in beats)

def outlet(b,f,n):
 if n<8:return
 f=min(f,4427)
 p,load=ribbon(f)
 feed=phase(f)
 # Lower contrast supply paths are laid below the near strip.
 for j in (0,1,3,4,2):
  if n<8*(j+1):continue
  y=220+j*87
  path=[(892,y),(907,y),(934,394),(975,394)]
  for c,w in [(B,16),(T,13),('#ded9d6',11)]:ln(b,path,c,w)
  u=prog(f,[4301,4320,4337,4350,4366][j],[4314,4332,4347,4363,4378][j])
  for i in range(17):
   t=(i+(feed%12)/12)/17
   x=907+27*t;v=y+(394-y)*t
   if abs(v-394)>17:ln(b,[x-4,v,x+4,v],'#958d9c',2)
  if j==0 and 4315<=f<=4325:
   # The leading edge and its punched margin follow the same turn into the gate.
   v=394-(4325-f)*10
   x=round(907+27*(v-220)/174)
   ln(b,[(907,220),(x,v)],N,20)
   ln(b,[(907,220),(x,v)],W,16)
   for g in range(v-6,220,-11):dot(b,round(907+27*(g-220)/174),g,2,B)
  if 0<u<1 and j!=2:
   x=round(907+27*u);v=round(y+(394-y)*u)
   if j==0:
    box(b,x-11,v-15,23,30,C,N,2);tx(b,x,v,'A',24,W)
   else:box(b,x-7,v-5,15,11,H,B,2)
  if j!=2:
   dot(b,907,y,10,B,N,2)
   for k in range(4):ln(b,[(907,y),polar(907,y,8,degrees(feed/10)+90*k)],W,2)
   fx.rivet(b,907,y,3)
 put(b,silver(57,148),956,320);box(b,956,320,57,148,None,K,2)
 for y in (331,456):
  for x in (965,1003):fx.rivet(b,x,y,5)
 box(b,962,365,45,59,K,W,2)
 if 4314<=f<=4326:
  x=seq(f,4314,934,4319,984,4323,984,4327,1034)
  box(b,x-14,375,29,38,W,N,2);tx(b,x,394,'A',31,K)
 if f>=4321:
  ok=f<=4326
  dot(b,984,299,15,C if ok else N,W,2)
  if ok:ln(b,[976,299,982,305,993,292],W,3)
  else:ln(b,[978,299,990,299],H,3)
 # A second front rounds the guide before A exits. Its registration stays put after biting.
 if 4315<=f<4325:
  u=(4325-f)*10/176
  x=round(907+27*(1-u));v=394-round(174*u)
  box(b,x-9,v-7,19,15,W,N,2);dot(b,x,v,3,U)
 if f>=4325:
  head=980+min(0,feed)
  if f<4329:
   p=np.array([(float(head),394.),(903.,394.)])
  else:
   # Uncreased stock joins the cabin belt at its upstream edge.
   cutoff=903-54*prog(f,4336,4350)-58*prog(f,4370,4382)-62*prog(f,4395,4401)

   p=p[p[:,0]>=cutoff]
   if p[-1,0]>cutoff:p=np.vstack([p,[cutoff,394.]])
  distance=runlength(p)
  def points(a):return list(map(tuple,np.rint(a).astype(int)))
  # Wide faces, continuous at every hinge, plus a cast contact shadow.
  h=13
  def sheet(a):return points(np.vstack((a-[0,h],a[::-1]+[0,h])))
  poly(b,sheet(p+[2,4]),B)
  poly(b,sheet(p),W,N,2)
  for i in range(1,len(p)-1,6):
   face=p[i:i+7]
   amount=min(1,abs(face[0,1]-face[-1,1])/20)
   if amount<.01:continue
   tint=np.array([154,142,179] if (i//6)%2 else [255,252,243])
   col=tuple(map(int,np.array([246,242,234])*(1-amount)+tint*amount))
   poly(b,sheet(face),col)
   if amount>.35:
    x,y=face[0];ln(b,[x,y-h,x,y+h],B,2)
    ln(b,[x-2,y-h+2,x-2,y+h-2],H if (i//6)%2 else W,2)
  for dy in [-h,h]:ln(b,points(p+[0,dy]),N,2)
  ln(b,points(p+[0,7]),U,1)
  for i,d in enumerate(np.arange(8,distance[-1]-1,11)):
   x,y=[round(np.interp(d,distance,c)) for c in p.T]
   dot(b,x,y-5,3 if i%5==1 else 2,U if i%5==1 else B)
   if i%5==1:dot(b,x,y-5,1,W)
  ln(b,[head,381,head,407],N,3)
  ln(b,[head-4,384,head-4,404],U,2)
  if f>=4336:
   # Exposed lower rim of the drive roller recoils after the upstream hinge.
   x=903-round(6*impulse(f,4373)+4*impulse(f,4384))
   y=419
   dot(b,x,y,11,B,N,2)
   for k in range(5):ln(b,[(x,y),polar(x,y,9,degrees(feed/11)+72*k)],W,2)
   fx.rivet(b,x,y,4)
 # Jaw travel is linked to the leading edge, then to excess stock.
 gap=seq(f,4326,27,4329,12)-round(8*min(1,max(0,feed)/155))
 for sign in [-1,1]:
  y=394+gap if sign==1 else 365
  h=29-gap
  put(b,silver(41,h),964,y);box(b,964,y,41,h,None,N)
  if h>8:
   for i in range(967,998,6):ln(b,[i,y+2,i+4,y+h-2],B)
  y=394+sign*46
  dot(b,984,y,15,N);dot(b,984,y,12,T)
  for k in range(6):ln(b,[polar(984,y,4,k*60-sign*degrees(feed/12)),polar(984,y,11,k*60-sign*degrees(feed/12))],K,2)
  fx.rivet(b,984,y,4)

C='#366c68';K='#141928'

