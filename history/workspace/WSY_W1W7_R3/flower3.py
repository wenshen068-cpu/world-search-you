"""Profile-to-frontal corolla turn, then five articulated petals printing into the registered palm."""
from pen import *
import math
RANGES=[(3703,3767)]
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
def mix(a,b,t):return (1-t)*np.asarray(a)+t*np.asarray(b)
def rgb(c):return np.array([int(c[i:i+2],16) for i in [1,3,5]])
def hue(c,d,t):return tuple(int(i) for i in mix(rgb(c),rgb(d),cl(t)))

# The five petals are described in two views, from the sepal attachment point.
# Cubics wind the same way as the thumb-to-pinky contour in the final etching.
profile=np.array([
 [[-25,1,-42,-10,-43,-33],[-44,-37,-44,-39,-42,-40],[-36,-42,-28,-43,-19,-39],[-6,-28,-4,-10,0,0]],
 [[-25,-4,-38,-24,-36,-45],[-35,-51,-35,-55,-34,-56],[-25,-56,-15,-56,-10,-53],[-2,-31,-6,-14,0,0]],
 [[-21,-14,-19,-42,-14,-57],[-9,-65,-3,-77,0,-77],[4,-76,15,-65,22,-59],[21,-30,2,-14,0,0]],
 [[-6,-25,-3,-43,6,-54],[12,-62,16,-66,20,-68],[24,-64,30,-58,32,-52],[34,-28,17,-10,0,0]],
 [[-3,-32,15,-41,30,-41],[35,-42,41,-41,43,-40],[48,-21,46,-9,39,0],[32,10,8,1,0,0]]
],float).reshape(5,4,3,2)
# u dimension goes up the petal and v measures its curled width.
petal=np.array([
 [[.11,-.245],[.49,-.605],[.81,-.408]],
 [[.935,-.338],[1.081,-.173],[1.,0]],
 [[1.082,.182],[.95,.32],[.833,.39]],
 [[.527,.562],[.103,.243],[0,0]] ])
palette=[('#562b76','#a66bc3','#dbafeb'),('#472161','#8444aa','#daa3f1'),('#4e2463','#9c60c0','#f8c6f6'),('#49226c','#925bb7','#e5b2ef'),('#492561','#754291','#cf97dc')]
def V(x,y):return np.array([x,y],float)
def curve(c):return [tuple(i.flat) for i in c]
def tangent(u):
 a=u*math.pi/180
 return V(cos(a),sin(a))
def normal(d):return V(-d[1],d[0])
def bezier(a,b,c,d,t):return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def leaf(p,spot,length,angle):
 v=tangent(angle)*length;n=normal(v)
 def at(x,y):return tuple(spot+x*v+y*n)
 path=[at(0,0),at(.4,-.26)+at(.77,-.21)+at(1,0),at(.83,.22)+at(.34,.23)+at(0,0)]
 p.p(path,grad(*at(0,0),*at(1,0),'#2c555b','#547f77'),K,1.45)
 p.l([at(.01,0),at(.43,-.015)+at(.81,0)],'#fdecd7',.85)
 for j in range(7):
  r=j*.064+.17
  p.l([at(r,0),at(r+.072,-.049)+at(r+.147,-.119)],('#b8d1ad',.42),.72)
def stalk(p,f,base,pivot):
 push=q(f,3709,3722)
 bow=sin(pi*push)
 c1=mix(base,pivot,.39)+[7-24*bow,-6]
 c2=mix(base,pivot,.79)+[6-19*bow,0]
 pts=[tuple(base),tuple(c1)+tuple(c2)+tuple(pivot)]
 thick=7+push*4.5
 for w,col in [(thick+3,K),(thick,'#456f70'),(1.3,'#ffedcb')]:
  p.l(pts,col,w)
 # The leaf joints ride with the stem, close in and become heel creases.
 for i,(frac,sz,ang) in enumerate([(.035,102,-146),(.291,88,-45),(.604,71,-139)]):
  close=q(f,3724+i,3739+i)
  pos=bezier(base,c1,c2,pivot,frac+.12*close)
  scale=(1-close)*(1+.11*push)
  if scale>.02:
   leaf(p,pos,sz*scale,ang+(-91-ang)*close+[9,-12,8][i]*bow)
def blossom(f,i,pivot):
 tilt=q(f,3709,3722)
 move=q(f,3709,3723)
 # Soft unfolding of the individual rims around a rotating flower axis.
 spin=-21*sin(pi*move)
 turn=tilt*pi/2
 angle=-234+i*72
 sweep=q(f,[3726,3727,3732,3731,3730][i],[3739,3742,3745,3749,3756][i])
 angle+=[97,47,0,-49,-108][i]*sweep+spin+2.3*sin(pi*sweep)*(i-2)
 d=tangent(angle);n=normal(d)
 radius=[147,153,157,152,145][i]*(.56+.44*move)+5.2*sin(pi*move)
 r=radius+[7,22,28,9,0][i]*sin(pi*sweep)-[15,7,0,9,28][i]*q(f,3731,3749)
 narrow=1-.495*sweep
 flat=r*(petal[:,:,0:1]*d+narrow*petal[:,:,1:]*n)
 prof=profile[i]*(1+.28*move)
 plane=flat.copy()
 plane[:,:,0]=mix(prof[:,:,0],flat[:,:,0],move)
 plane[:,:,1]=prof[:,:,1]*cos(turn)+flat[:,:,1]*sin(turn)*(.37+.63*move)
 # A small twist in the free edge gives each petal its own plane.
 plane[1,:,0]+=sin(pi*move)*[1,4,12,12,8][i]
 plane[2,:,0]+=sin(pi*move)*[1,3,10,8,7][i]
 return pivot+plane

def graphic(p,f,i,pivot,hub,points,grow):
 a,b=points[i:i+2];t=q(f,3729+5*i,3743+5*i)
 seg=blossom(f,i,pivot)
 joint=(a+b)/2
 seg+=joint-pivot
 seg[0,0]+=.69*(a-joint);seg[0,1]+=.23*(a-joint)
 seg[-1,1]+=.69*(b-joint);seg[-1,0]+=.23*(b-joint)
 seg=mix(seg,digits[i],t)
 seg[-1,2]=b
 mid=seg[1,2]
 # Each rib is constrained to the changing edges. The center and both crests
 # follow the turning face of the flower, then lengthen into tendons.
 base=mix(hub,[225+i*10,434],grow)
 start=mix(a,base,.54)+[0,18*grow];stop=mix(b,base,.54)+[0,18*grow]
 if i==0:start+=[21*sin(pi*grow),-14*sin(pi*grow)]
 boundary=[tuple(a)]+curve(seg)
 inner=[tuple(b),tuple(stop)+tuple(base),tuple(start)+tuple(a)]
 patch=boundary+inner[1:]
 shaft=mid-base
 d=shaft/(np.linalg.norm(shaft)+.00001);n=normal(d)
 left=seg[0,2];right=seg[2,2];width=max(11.,np.linalg.norm(left-right)/2)
 stem=mix((left+right)/2,mid,.08)
 tint=q(f,3731+5*i,3744+5*i)
 dark,purple,lilac=palette[i]
 face=q(f,3710,3722)
 c1=hue(dark,'#d89d81',tint)
 c2=hue(purple,'#f6d2b4',tint)
 c3=hue(lilac,'#fff1d8',tint)
 c4=hue('#644384','#f7debf',tint)
 side=n*width
 field=grad(*(stem-side),*(stem+side),c1,c2,c3,c2,c4)
 p.p(patch,field)
 # Inset engraved lamellae, then the highlight along the rolled rim.
 with p.clip(patch):
  for j in range(-9,10):
   if not j:continue
   u=abs(j)/10
   sidepts=np.array([a,*seg.reshape(-1,2)])
   if j>0:sidepts=sidepts[::-1]
   spine=np.array([base,mix(base,stem,.36),mix(base,stem,.69),stem,mix(stem,mid,.61),mix(stem,mid,.86),mid])
   etch=mix(spine,sidepts[:7],u**1.12)
   etch[4:6]+=n*(1-u)*sin(pi*u)*width*.085
   tone=hue('#4a1d65','#a56966',t) if j%2 else hue('#fff3d0','#ebae8c',t)
   p.l([tuple(etch[0])]+curve(etch[1:].reshape(2,3,2)),(tone,(.69-.21*abs(u))*(.61+.39*face)*(.99-.69*t)),1.05 if j%2 else .83)
  # A foil edge follows the crest, then withdraws toward the fingertip.
  hi=[tuple(mix(left,base,.045)),tuple(mix(seg[1],base,.036).flat),tuple(mix(seg[2],base,.035).flat)]
  p.l(hi,('#fff0cf',.82*face*(1-t)),1.5)
  p.l([tuple(base),tuple(mix(base,stem,.89))+tuple(mid-d*3.5)],hue('#ffebc1','#935e55',t),1.36)
  if .03<t<.995:
   v=q(t,.05,.98)
   at=bezier(base,mix(base,stem,.59),stem,mid,v)
   r=sin(pi*v)**.5
   p.d(*at,15*r,radial(*at,max(.2,15*r),('#ffeab8',.89),('#ffeab8',0)))
   p.d(*at,4*r,'#fff6d5',G,.95)
 p.l(inner,('#331d4d',(1-q(f,3732,3750))*.91),1.42)
 p.l(boundary,'#2a204a',1.7+.37*face)
def heart(p,f,hub):
 open=q(f,3712,3722)
 move=q(f,3733,3752)
 # The metal pin is concentric with the flower eye.
 r=23*open-12*move
 if r<.1:return
 with p.tr(*hub,28*sin(pi*open)-42*move,1,.29+.71*open):
  p.d(0,0,r,radial(-3,-5,r*1.25,'#fcda80','#a76533','#492442'),K,1.7)
  for j in range(15):
   pt=tangent(24*j)
   v=pt*r*.788
   p.l([tuple(v*.4),tuple(v)],'#4b2540',1.2)
   p.d(*v,r*.148,'#ffdd82','#4b2341',.89)
  bolt(p,0,0,r*(.42+.5*move))

def animation(f):
 p=Page(560,490,3,72,0)
 pan=q(f,3708.6,3722)
 pivot=mix([-5,165],[237,244],pan)+[19*sin(pi*pan),-19*sin(pi*pan)+86*q(f,3726,3749)]
 base=mix([2,314],[237,435],pan)+[-6*sin(pi*pan),21*sin(pi*pan)]
 grow=q(f,3730,3753)
 hub=mix(pivot,base,q(f,3733,3753))
 points=mix(pivot,ends,grow)
 points[0]+=[-21*sin(grow*pi),0]
 if f<3742:stalk(p,f,base,pivot)
 if grow>0:
  wrist1=mix(base,[193,464],grow);wrist2=mix(base,[302,455],grow)
  lside=[tuple(wrist1),tuple(mix(base,[193,427],grow))+tuple(mix(pivot,[181,397],grow)+[-24*sin(pi*grow),18*sin(pi*grow)])+tuple(points[0])]
  rside=[tuple(points[-1]),tuple(mix(pivot,[337,355],grow))+tuple(mix(base,[298,381],grow))+tuple(wrist2),
    tuple(mix(base,[260,463],grow))+tuple(mix(base,[230,464],grow))+tuple(wrist1)]
  p.p(lside+[tuple(v) for v in points[1:-1]]+rside,grad(*pivot,*base,hue('#7a426e','#ffe4c8',grow),hue('#42706c','#faceab',q(f,3731,3746))))
  p.l(rside,K,2.03)
  # Cylinder hatching sweeps from the stalk into the warm palm heel.
  with p.clip(lside+[tuple(v) for v in points[1:-1]]+rside):
   for j in range(40):
    t=j/39
    a=mix(wrist1,wrist2,t)
    p.l([tuple(a),tuple(mix(points[0],points[-1],t))],('#9b5556',.25*grow),.67)
   for dx in (-14,0,14):
    a=base+[dx*grow,0]
    p.l([tuple(a),tuple(mix(a,hub,.7)+[dx*.6*grow,0])+tuple(hub)],('#7d5449',.65*(1-q(f,3746,3752))),.86)
 for i in (2,1,3,0,4):graphic(p,f,i,pivot,hub,points,grow)
 if grow>0:p.l(lside,K,2.03)
 heart(p,f,hub)
 return p.done()
def print_detail(dst,f,z):
 # Transfer the registered drawing from wrist towards tips, only within
 # the live silhouette until that particular finger has finished moving.
 y,x=np.indices((490,462),dtype='f')
 inside=cv.distanceTransform((np.asarray(z.getchannel('A'))[:,72:534]>144).astype('uint8'),cv.DIST_L2,5)
 full=q(f,3762,3767)
 body=np.clip((y-493+q(f,3744,3762)*510+.31*(237-x)+7*np.sin(x/21))/32,0,1)
 body*=np.clip((inside-2)/6,0,1)
 # Keep the later finger off the plate until the pinky opens.
 gate=np.minimum(body,np.clip((f-3742-(x-85)*.067)/4,0,1))
 gate=np.maximum(gate,full)[:,:,None]
 gate[:32]=0;gate[:,0:6]=0;gate[:,457:]=0;gate[479:]=0
 dst[:]=np.clip(dst*(1-gate)+hand*gate+.5,0,255)
def apply(f,rgb):
 if f<=3708:
  sl=rgb[145:280,700:844]
  u=.80*q(f,3702,3706)
  a=cv.addWeighted(star,1-u,ink,u,0)
  y,x=np.indices(sl.shape[:2])
  m=np.clip((55-np.hypot(x-65,y-63))/10,0,1)[:,:,None]
  sl[:]=sl*(1-m)+a*m
 elif f<3768:
  dst=rgb[125:615,385:847]
  dst[32:479,6:457]=empty[32:479,6:457]
  z=animation(f)
  page=rgb[:,334:]
  shadow=.24*q(f,3709,3719)*(1-q(f,3752,3760))
  if shadow>0:composite(page,tinted(z,'#452347',shadow,3),-17,130)
  composite(page,z,-21,125)
  if f>3744:print_detail(dst,f,z)
 return rgb


