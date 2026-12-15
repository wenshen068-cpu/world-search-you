"""A continuous five-petal silhouette. Every side seam is a future finger web."""
from pen import *
import math
RANGES=[(3703,3762)]
Z=ROOT/'art'
def read(n):return np.array(I.open(Z/(n+'.png')).convert('RGB'))
empty=read('platen');hand=read('finalpalm')
star=read('glint3702');ink=read('glint3694')
# Counterclockwise cubics along the outside, from the left wrist to the right wrist.
# Left edge, left half-tip, right half-tip, right edge, one block per digit.
digits=np.array([
 [[144,356,140,313,120,289],[117,262,98,249,102,239],[105,230,119,233,131,243],[153,261,151,286,171,300]],
 [[189,287,175,201,174,145],[173,125,173,105,184,104],[195,102,196,111,197,134],[203,181,204,228,217,230]],
 [[229,228,222,156,223,114],[223,91,223,76,236,75],[249,74,249,87,249,113],[254,190,247,230,263,230]],
 [[278,230,281,183,302,137],[310,113,315,97,324,99],[334,100,331,111,325,135],[315,180,288,245,311,246]],
 [[319,246,333,213,349,185],[356,169,362,156,369,160],[377,164,369,179,365,191],[349,232,335,258,334,291]]
],np.float32).reshape(5,4,3,2)
# Base of each digit, tips and midline of palm termination.
ends=np.array([[173,389],[171,300],[217,230],[263,230],[311,246],[334,291]],'f')
tints=[('#3e746e','#8bbba7','#284959'),('#694086','#cb99e6','#3d245e'),('#734698','#dcb0ef','#492e68'),('#613678','#bf8ddd','#402458'),('#3e706b','#8ac5af','#274957')]
def mix(a,b,t):return (1-t)*np.asarray(a)+t*np.asarray(b)
def rgb(c):return np.array([int(c[i:i+2],16) for i in [1,3,5]])
def hue(c,d,t):return tuple(int(i) for i in mix(rgb(c),rgb(d),cl(t)))
def blade(i,f,origin,spread):
 full=q(f,3721+[3,1,0,2,4][i],3754+[2,1,0,1,2][i])
 # Under one common leaf at entry, then all five individual corollas turn toward the grid.
 order=[2,1,0,1,2][i]
 a=q(f,3710+order*1.65,3727+order)
 ang=math.radians(-25-(65-(i-2)*29)*a)
 length=66+q(f,3709+order,3726+order)*[151,202,243,211,164][i]
 r=11+q(f,3710+order,3725+order)*[25,33,43,35,23][i]
 d=np.array([cos(ang),sin(ang)])
 n=np.array([-sin(ang),cos(ang)])
 base=origin+np.array([(i-2)*4*spread,0])
 def pt(u,v):return base+u*length*d+r*v*n
 sections=np.array([
  [pt(.18,-.95),pt(.45,-1.25),pt(.74,-.76)],
  [pt(.85,-.57),pt(.95,-.24),pt(1,0)],
  [pt(.93,.38),pt(.81,.71),pt(.73,.77)],
  [pt(.34,1.4),pt(.11,.72),pt(.01,0)]])
 lift=spread*(1-full)
 sections[0,0]+=np.array([(i-2)*3*lift,-8*lift])
 section=mix(sections,digits[i],full)
 section[-1,-1]=mix(pt(.01,0),ends[i+1],q(f,3722,3755))
 v0=mix(pt(.01,0),ends[i],q(f,3722,3755))
 return v0,section,full
@cache(1)
def hand_detail():
 # The original embossed linework is restored at its registered position as the veins finish growing.
 h=hand.astype('float32');b=empty.astype('float32')
 m=np.amax(abs(h-b),axis=2)
 m=cv.morphologyEx((m>18).astype('uint8'),cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))
 _,lab,stat,_=cv.connectedComponentsWithStats(m)
 mask=(lab==1+np.argmax(stat[1:,4])).astype('uint8')*255
 contour=max(cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0],key=cv.contourArea)
 mask=cv.drawContours(np.zeros_like(mask),[contour],0,255,-1)
 return cv.dilate(mask,np.ones((7,7),'uint8')).astype('float32')/255
def flower(f):
 start=q(f,3708,3721);fan=q(f,3710,3727)
 origin=mix([146,435],[237,435],start)+[0,-21*sin(pi*start)]
 tipphase=q(f,3722,3755)
 L0=mix(origin,[193,464],tipphase);R0=mix(origin,[302,455],tipphase)
 top=mix(origin,[244,330],tipphase)
 root=mix(origin,[237,435],tipphase)
 items=[blade(i,f,origin,fan) for i in range(5)]
 p=Page(462,490,3)
 # Body connecting the five bases. The outline and finger contour are a single closed path.
 outer=[L0,tuple(mix(origin,[193,427],tipphase))+tuple(mix(origin,[190,408],tipphase))+tuple(items[0][0])]
 for i,(a,seg,t) in enumerate(items):
  if i:outer.append(tuple(a))
  outer.extend([tuple(u.ravel()) for u in seg])
 outer.extend([tuple(mix(origin,[328,382],tipphase))+tuple(mix(origin,[298,381],tipphase))+tuple(R0),
  tuple(mix(origin,[260,463],tipphase))+tuple(mix(origin,[230,464],tipphase))+tuple(L0)])
 if tipphase>.001:
  p.p(outer,grad(200,242,228,447,hue('#875697','#ffebd6',tipphase),hue('#432952','#ebbc9b',tipphase)))
 # Internal petal axes and incised parallel veins follow the same cubic trajectories.
 for i in [0,4,1,3,2]:
  a,seg,t=items[i]
  if f<3710 and i!=2:continue
  mid=seg[1,2];end=seg[3,2]
  u=cl((f-3727-i*.9)/29)
  dark,light,deep=tints[i]
  base=mix(origin+[(i-2)*4*fan,0],root+[7*(i-1)*tipphase,0],tipphase)
  left=mix((a+base)*.5,[194+20*i,396],tipphase)
  right=mix((end+base)*.5,[211+20*i,396],tipphase)
  bladePath=[tuple(a)]+[tuple(v.ravel()) for v in seg]+[tuple(right)+tuple(base),tuple(left)+tuple(a)]
  c1=hue(dark,'#f5cfb1',q(u,.02,.79))
  c2=hue(light,'#ffebd4',q(u,0,.74))
  c3=hue(deep,'#efc8a7',q(u,.1,.85))
  w=1-q(f,3730,3752)
  d=mid-base;n=np.array([-d[1],d[0]])/max(np.linalg.norm(d),1)
  cross=mix(base,mid,.61)
  spread=10+fan*(1-t)*31
  begin=cross-n*spread;finish=cross+n*spread
  panel=grad(*begin,*finish,c3,c1,c2,c1,c3)
  p.p(bladePath,panel)
  with p.clip(bladePath):
   for j in range(-6,7):
    v=j/7
    anchor=mix((a+end)*.5,mix(root,mid,.55),1-t)
    r=spread*(1-.25*t)*v
    c=mix(anchor,mid,.26)+n*r*1.4
    draw=hue(deep,'#a56a61',t) if j%2 else hue(light,'#e49c7a',t)
    p.l([tuple(base),tuple(mix(base,c,.76)+n*r*.66)+tuple(c+n*r*.45)+tuple(mid)],(draw,.78-.38*t),1 if abs(j)<5 else .75)
   for j in range(1,20):
    s=mix(base,mid,j/21)
    p.l([tuple(s-n*55),tuple(s+n*55+d*.05)],(deep,.115*(1-t)),.7)
  p.l([tuple(a)]+[tuple(v.ravel())for v in seg],K,1.9)
  p.l([tuple(end),tuple(right)+tuple(base),tuple(left)+tuple(a)],(K,w),1.7)
  # Center stem becomes the original hand channel, from the shared brass pin.
  ctrl=mix(mix(base,mid,.53),.5*(seg[0,2]+seg[2,2]),.57)
  center=[tuple(base),tuple(ctrl)+tuple(mid-3*d/max(1,np.linalg.norm(d)))]
  p.l(center,hue('#f2e9cb','#a0665d',t),2.1)
  if .02<t<.99:
   spot=(1-t)**2*base+2*(1-t)*t*ctrl+t*t*mid
   if t>.23 and t<.94:p.d(*spot,3.2*min(q(t,.22,.39),1-q(t,.82,.95)),G,K,.7)
 if tipphase>.01:
  p.p(outer,None,K,1.85*q(tipphase,.42,.88))
  if f>=3729:
   # Small thermal lock grows out of the shared receptacle.
   bolt(p,*root,10.4*q(f,3728,3746)+.15)
 z=p.done()
 a=empty.copy()
 composite(a,tinted(z,'#502343',.21,3),3,4,1-q(f,3744,3752));composite(a,z,0,0)
 # Bring back the exact press marks along the growth front. No whole-hand crossfade.
 y,x=np.indices((490,462),dtype=np.float32)
 gate=np.clip((y-483+q(f,3739,3761)*490+.26*(x-237)+12*np.sin(x/30))/26,0,1)
 gate*=q(f,3739,3746)
 inside=cv.distanceTransform((np.array(z.getchannel('A'))>150).astype('uint8'),cv.DIST_L2,5)
 gate*=np.maximum(np.clip((inside-6)/7,0,1),q(f,3754,3759))
 gate=np.maximum(gate,q(f,3756,3763))
 gate*=np.maximum(hand_detail(),np.asarray(z.getchannel('A'))/255)
 a[:]=np.clip(a*(1-gate[:,:,None])+hand*gate[:,:,None],0,255)
 return a
def apply(f,rgb):
 if f<=3708:
  # Hold enamel and last brightness together on the same aperture through the cut.
  sl=rgb[145:280,700:844]
  u=.80*q(f,3702,3706)
  a=cv.addWeighted(star,1-u,ink,u,0)
  y,x=np.indices(sl.shape[:2])
  m=np.clip((55-np.hypot(x-65,y-63))/10,0,1)[:,:,None]
  sl[:]=sl*(1-m)+a*m
 elif f<3763:
  dst=rgb[125:615,385:847]
  b=flower(f)
  # Undisturbed lyrics, stationary crosshairs and five independently animated meters are R1.
  dst[32:479,6:457]=b[32:479,6:457]
 return rgb

import math

