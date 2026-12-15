"""Local YUV title strip repair. Layout changes follow the original scene cuts, inclusive."""
from wbase import *
from math import ceil
def planes(raw,w=1280,h=720):
 n=w*h
 flat=np.frombuffer(raw,'uint8')
 return flat[:n].reshape(h,w),flat[n:n+n//4].reshape(h//2,w//2),flat[n+n//4:].reshape(h//2,w//2)
def kind(f):
 if 0<=f<=208 or 213<=f<=554 or 635<=f<=1226:return 1
 if 1227<=f<=1855 or 1940<=f<=2486:return 2
 if 2487<=f<=3020 or 3113<=f<=3291:return 3
 if 3292<=f<=3598 or 3703<=f<=4520 or 4555<=f<=5366:return 4
 if 7013<=f<=7753 or 7832<=f<=8196:return 8
 return 0
@cache(1)
def tape():return np.frombuffer((ROOT/'work/ticket.y420').read_bytes(),'uint8').reshape(6,-1)
@cache(1)
def window():return [planes(b) for b in decode(7012,7021,BASE,False)]
@cache(256)
def feather(ww,hh,sz=4,vert=2):
 ys,xs=np.indices((hh,ww),dtype='f')
 m=np.minimum(np.minimum(xs,ww-1-xs)/sz,np.minimum(ys,hh-1-ys)/vert)
 return np.clip(m,0,1)
def put(dst,b,sz=4,vert=2):
 h,w=dst.shape
 m=feather(w,h,sz,vert)
 dst[:]=np.clip(dst+(b.astype('f')-dst)*m+.5,0,255)
def background(a,s,x,X,y,Y,left,right,offset=None):
 v=a[y//s:Y//s,x//s:X//s]
 if offset:
  return a[y//s:Y//s,(x-offset)//s:(X-offset)//s].copy()
 k=a[y//s:Y//s,left//s:right//s]
 return np.pad(k,((0,0),(0,max(0,v.shape[1]-k.shape[1]))),'symmetric')[:,:v.shape[1]]
def restore(f,raw,labels=True):
 k=kind(f)
 if not k:return raw
 raw=bytearray(raw)
 yt=planes(raw)
 if k==4 and 4356<=f<=4430:
  r=q(f,4356,4429)
  m=np.zeros((32,320),'uint8')
  for i in [1,2]:
   pts=cv.boxPoints(((906+i*47-960,47-37*r+10*sin(i+f*.39)),(25,24),r*(i-1)*34))
   cv.fillConvexPoly(m,np.round(pts*16).astype('i'),255,cv.LINE_AA,4)
  orig=[u[:32//(1 if j==0 else 2),960//(1 if j==0 else 2):].copy() for j,u in enumerate(yt)]
 for j,a in enumerate(yt):
  s=1 if not j else 2
  def block(x,X,y,Y):return a[y//s:Y//s,x//s:X//s]
  def paper(x,X,y,Y,offset,left=0,right=0):
   v=block(x,X,y,Y)
   b=background(a,s,x,X,y,Y,left,right,offset)
   if y==0:v[:]=b
   else:put(v,b,max(1,4//s),max(1,3//s))
  def shift(x,X,y,Y,dx):
   v=block(x,X,y,Y)
   put(v,block(x+dx,X+dx,y,Y).copy(),max(1,3//s),max(1,3//s))
  if k==1:
   paper(1040,1240,4,28,240)
   if labels:
    # Pull just the application title to its old left bearing; keep the register cross.
    shift(28,322 if f<431 else 238,4,28,56)
  if k==2:
   paper(988,1248,4,30,None,968,986)
   if labels and f>=2045:
    shift(28,176,4,30,90)
    paper(165,259,4,30,None,270,302)
  if k==3:
   if 2792<=f<=2797:
    v=planes(tape()[f-2792],320,38)[j]
    block(982,1238,0,34)[:]=v[:34//s,22//s:278//s]
   elif 3113<=f<=3115:paper(982,1248,0,34,320)
   else:paper(984,1238,4,30,320)
   if labels:
    shift(34,199,4,30,54)
    paper(186,226,4,30, -400)
  if k==4:
   dy={5363:2,5364:6,5365:14,5366:16}.get(f,0)
   lo,hi=(0,30-dy) if dy else (4,30)
   period=400 if f<4555 else 360
   paper(960,1274,lo,hi,period)
   if 4356<=f<=4430:
    u=block(960,1280,0,32);w=m if s==1 else cv.resize(m,(160,16),interpolation=cv.INTER_AREA)
    v=orig[j]
    u[:]=np.uint8(np.rint((v.astype('f')*w+u.astype('f')*(255-w))/255))
   if labels:
    # Keep the original ink rendering for the application name. The numeric prefix
    # is an edit marker. Find its slash by the two word gaps.
    if j==0:
     st=yt[0][0:25-dy,36:243]
     fg=(st>110) if 4430<=f<5113 else (st<110)
     cols=np.flatnonzero(fg.sum(axis=0)>1)+36
     groups=[i for i in np.split(cols,np.where(np.diff(cols)>6)[0]+1) if len(i)]
     cut=115 if dy else (int(groups[1][-1])+int(groups[2][0]))//2 if len(groups)>2 else 110
     cut=2*(cut//2)
    art=block(cut,236,lo,hi).copy()
    paper(36,242,lo,hi,-600)
    x=cut-28
    block(x,x+236-cut,lo,hi)[:]=art
  if k==8:
   if f<=7020:
    arr=window()
    for x,X in [(952,1260)]+([] if not labels else [(0,160)]):
     a0=arr[0][j][:40//s,x//s:X//s]
     a1=arr[-1][j][:40//s,x//s:X//s]
     
     blank=arr[-1][j][:40//s,930//s:952//s]
     b=np.pad(blank,((0,0),(0,((X-x)-22)//s)),'symmetric')
     v=block(x,X,0,40)
     if j==0:
      ref1=arr[-1][0][:40,930:952].mean()
      ref0=arr[0][0][:40,930:952].mean()
      u=cl((ref0-yt[0][:40,930:952].mean())/(ref0-ref1))
     v[:]=np.rint(a0*(1-u)+b*u)
   else:
    paper(950,1254,6,36,None,930,950)
    if labels:paper(10,154,2,40,None,930,950)
 return raw
def inspect(fs,out):
 cap=cv.VideoCapture(str(BASE));rows=[]
 for f in fs:
  cap.set(cv.CAP_PROP_POS_FRAMES,f);ok,img=cap.read()
  yuv=cv.cvtColor(img,cv.COLOR_BGR2YUV_I420)
  a=restore(f,yuv)
  b=cv.cvtColor(np.frombuffer(a,np.uint8).reshape(1080,1280),cv.COLOR_YUV2BGR_I420)
  test=np.hstack((b[:40,:372],b[:40,921:]))
  v=np.full((44,790,3),23,np.uint8);v[:40,53:53+test.shape[1]]=test
  cv.putText(v,str(f),(1,22),0,.51,(235,223,224),1,cv.LINE_AA);rows.append(v)
 I.fromarray(np.vstack(rows)[:,:,::-1]).save(ROOT/'qa'/f'{out}.png')
if __name__=='__main__':
 inspect([0,48,229,502,650,1143,1242,1841,2045,2266,2500,2711,2794,2795,2844,2911,3114,3271,3329,4128,4360,4418,4429,4430,4532,4791,5110,5273,5365,5366,7015,7017,7042,7448,7901,8180],'strip1')

