"""Act VIII-e. From the live conservatory into hand.golden's original palm."""
from pen import *
import math
WIND=Path('./inputs/WSY_VIII_Wind_R1')
sys.path.insert(0,str(WIND))
import hand as h
RANGES=[(7421,7482)]
# Local coordinates are registered to the unheated Wind hand plate.
palm=h.asset(ROOT/'art/palm.png')
digits=np.array([
 [[108,305,118,287,98,244],[92,220,66,196,89,192],[102,189,130,212,137,235],[141,245,144,258,153,264]],
 [[168,245,163,192,158,144],[154,106,150,52,169,50],[185,47,184,81,190,120],[196,159,197,188,205,187]],
 [[211,186,205,110,208,64],[208,31,211,18,225,18],[239,17,240,32,241,72],[243,139,238,188,252,188]],
 [[266,188,275,134,295,76],[303,52,308,43,318,45],[331,47,322,82,314,118],[308,140,285,204,301,205]],
 [[312,204,329,151,349,120],[355,111,361,107,366,110],[376,113,367,135,361,151],[350,182,331,217,329,260]]
],float).reshape(5,4,3,2)
ends=np.array([[153,364],[153,264],[205,187],[252,188],[301,205],[329,260]],float)
def mix(a,b,t):return (1-t)*np.asarray(a)+t*np.asarray(b)
def rgb(c):return np.array([int(c[i:i+2],16) for i in [1,3,5]])
def hue(c,d,t):return tuple(int(i) for i in mix(rgb(c),rgb(d),cl(t)))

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
def blossom(f,i,pivot):
 tilt=1
 move=1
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
 return pivot+flat
def graphic(p,f,i,pivot,hub,points,grow):
 a,b=points[i:i+2];t=q(f,3729+5*i,3743+5*i)
 seg=blossom(f,i,pivot)
 fr=(f-3722)/1.08+7440
 if fr<7440:
  U,D=physical(MAIN[i],fr)
  earlier=pivot+native[:,:,0:1]*D+native[:,:,1:]*U
  seg=mix(earlier,seg,q(fr,7434,7440))
 joint=(a+b)/2
 seg+=joint-pivot
 seg[0,0]+=.69*(a-joint);seg[0,1]+=.23*(a-joint)
 seg[-1,1]+=.69*(b-joint);seg[-1,0]+=.23*(b-joint)
 seg=mix(seg,digits[i],t)
 seg[-1,2]=b
 mid=seg[1,2]
 # Each rib is constrained to the changing edges. The center and both crests
 # follow the turning face of the flower, then lengthen into tendons.
 base=mix(hub,[222+i*10,407],grow)
 start=mix(a,base,.54)+[0,18*grow];stop=mix(b,base,.54)+[0,18*grow]
 if i==0:start+=[21*sin(pi*grow),-14*sin(pi*grow)]
 boundary=[tuple(a)]+curve(seg)
 inner=[tuple(b),tuple(stop)+tuple(base),tuple(start)+tuple(a)]
 patch=boundary+inner[1:]
 shaft=mid-base
 d=shaft/(np.linalg.norm(shaft)+.00001);n=normal(d)
 left=seg[0,2];right=seg[2,2];width=max(11.,np.linalg.norm(left-right)/2)
 stem=mix((left+right)/2,mid,.08)
 tint=q(f,3730+5*i,3743+5*i)
 dark,purple,lilac=palette[i]
 face=1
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
  if t>.77:h.pic(palm,0,0,460,460,q(t,.77,1)*q(f,3741,3751))
 p.l(inner,('#331d4d',(1-q(f,3732,3750))*.91),1.42)
 p.l(boundary,('#2a204a',1-.77*q(t,.88,1)*q(f,3741,3752)),1.75+.33*face)

MAIN=[0,11,9,12,10]
startX=12*sin((7420-7041)*.082)+8
# The original garden relief expressed as four cubic arcs.
native=np.array([[[.16,-.09],[.40,-.50],[.8,-.34]],[[.98,-.28],[1.043,-.167],[.99,0]],[[1.07,.1467],[1.,.26],[.78,.34]],[[.46,.49],[.18,.11],[0,0]]])
def physical(j,fr):
 # The stalk nods under the weight, then swings into frontal view.
 # The two axes are actual projections of the radial and tangent directions.
 bow=q(fr,7420,7429)*(1-q(fr,7429,7441))
 roll=math.radians(-15*bow+7*sin(pi*q(fr,7429,7441)))
 pitch=math.radians(56*bow)
 ang=(j*137.508+31)%360-180+2.2*sin(7420/9+j)+startX*.36
 ang+=6*bow*sin(j*2.8)
 if j in MAIN:
  target=-144+MAIN.index(j)*72
  ang+=((target-ang+180)%360-180)*q(fr,7429,7440)
 d=tangent(ang-90);n=normal(d)
 # Projection of the slightly raised rim of a cupped petal.
 tilt=np.array([[cos(roll),-sin(roll)],[sin(roll),cos(roll)]])
 length=112-(j%3)*7-27*(j>8)
 wide=.85*(1-.16*(j>8))
 dep=1+bow*(d[1]*.096+.04)
 x=tilt@V(n[0],n[1]*cos(pitch))
 y=tilt@V(d[0],d[1]*cos(pitch)-(.22+.04*cos(j))*sin(pitch))
 if j in MAIN:
  length=length+(143-length)*q(fr,7429,7440)
  wide+=.25*q(fr,7429,7440)
 else:
  length*=1-q(fr,7427+j%3,7437+j%3)
 return x*length*wide*dep,y*length*dep
def oldpetal(p,centre,j,u,v):
 with p.tr(*centre):
  p.c.concat(sk.Matrix.MakeAll(u[0]/100,-v[0]/100,0,u[1]/100,-v[1]/100,0,0,0,1))
  h.petal(0,0,100,0,[0,3,0,1][j%4],1.)
def pose(f):
 t=3722+1.08*(f-7440)
 follow=q(f,7427,7441)
 bow=q(f,7420,7429)*(1-q(f,7429,7441))
 pos=mix([20+startX,120],[234,205],follow)+[-22*bow,9*bow-18*sin(pi*follow)+85*q(t,3727,3750)]
 root=q(f,7430,7450)
 foot=mix([20,265],[238,407],root)+[-17*sin(pi*root),-61*sin(pi*root)]
 return t,pos,foot,bow
def room_and_stalk(p,f,t,pos,foot):
 dr=startX
 if f<7450:
  with h.group(1-h.q(f,7422,7450)):
   with h.tr(-440,-170):
    h.room(7420)
    h.petal(567,553,44,63,0,.48)
    h.petalFlight(7420,7385,525,293,656,553,33,65,1)
    h.oval(439,539,127,10,h.a(h.dark,.24));h.oval(457,539,86,6,h.brown)
 if f<7453:
  with h.group(h.q(f,7422,7453)):
   with h.tr(-440,-170):net(f)
 else:
  with h.tr(-440,-170):net(f)
 if t<3744:
  turn=q(f,7425,7443);wr=q(f,7431,7456)
  c1=foot+mix([-43,-39],[-8,-47],turn)
  c2=pos+mix([40-dr,55],[29,56],turn)
  pts=[tuple(foot),tuple(c1)+tuple(c2)+tuple(pos)]
  for col,w in [(h.dark,11),(h.leaf,7),(h.mint,2)]:
   p.l(pts,col,w+4*wr)
  for i,(org,angle,r,s) in enumerate([((10,231),-72+dr*.4,102,.73),((25,196),49+dr*.22,91,.77),((32,159),-55+dr*.26,64,.72)]):
   pt=bezier(foot,c1,c2,pos,[.25,.51,.76][i])
   pt=mix(org,pt,turn)
   k=q(f,7438-i*2,7455-i*2)
   if k<1:h.petal(*pt,r*(1-k),angle*(1-.7*k)-18*sin(pi*turn),2,s)
 if f<7450:
  with h.group(1-h.q(f,7422,7450)):h.pic(h.pot(),-104,232,250,160)
def net(f):
 h.pic(h.brassdial(),0,0,1280,720)
 for j in range(3):
  h.arc(674,382,234,f*.57+j*120,63,h.gold,1.2)
  h.star(*h.pol(674,382,234,f*.57+j*120),7)
 h.lightnet(f)
def eye(p,f,t,centre,bow):
 # The original corolla glides down the seam; its pollen turns into the warm travelling signal.
 leave=q(t,3731,3755)
 scale=1+.12*q(f,7428,7440)-1.12*leave
 if scale<.002:return
 with h.tr(*centre,1.45-15*bow-37*leave,scale,scale*cos(math.radians(56*bow))):
  h.dot(0,0,26,h.plum,h.N,1.5)
  for j in range(23):
   pt=h.pol(0,0,23+4*sin(j+f*.14),j*360/23)
   h.line(0,0,*pt,h.foil,1.2);h.dot(*pt,3.3,h.cream,h.wood,1.2)
  h.dot(0,0,15,h.grad(0,-16,0,17,h.cream,h.foil,'#d86525'),h.brown,1.6)
  for j in range(16):h.dot(*h.pol(0,0,sqrt(j)*3,j*137.5),1.25,h.brown)

def unfold(p,f,t,pivot,base,bow):
 grow=q(t,3730,3752)
 hub=mix(pivot,base,q(t,3733,3753))
 points=mix(pivot,ends,grow)
 points[0]+=[-21*sin(grow*pi),0]
 if grow>0:
  wrist1=mix(base,[177,445],grow);wrist2=mix(base,[295,436],grow)
  lside=[tuple(wrist1),tuple(mix(base,[178,401],grow))+tuple(mix(pivot,[171,386],grow)+[-24*sin(pi*grow),18*sin(pi*grow)])+tuple(points[0])]
  rside=[tuple(points[-1]),tuple(mix(pivot,[325,384],grow))+tuple(mix(base,[290,359],grow))+tuple(wrist2),tuple(mix(base,[262,444],grow))+tuple(mix(base,[225,446],grow))+tuple(wrist1)]
  heel=lside+[tuple(v) for v in points[1:-1]]+rside
  p.p(heel,grad(*pivot,*base,hue('#783869','#ffe8d2',grow),hue('#34736b','#fcd7af',q(t,3731,3746))))
  with p.clip(heel):
   for j in range(40):
    u=j/39
    p.l([tuple(mix(wrist1,wrist2,u)),tuple(mix(points[0],points[-1],u))],('#965451',.31*grow),.65)
   for dx in (-12,0,12):
    a=base+[dx*grow,0]
    p.l([tuple(a),tuple(mix(a,hub,.7)+[dx*.6*grow,0])+tuple(hub)],('#744639',.68*(1-q(t,3746,3753))),.96)
   if t>3746:h.pic(palm,0,0,460,460,q(t,3746,3756))
  p.l(rside,(h.dark,1-.78*q(t,3749,3756)),2.05)
 if f<7443:
  for j in range(14):
   x,y=physical(j,f)
   if j not in MAIN:
    if np.linalg.norm(y)>2:oldpetal(p,pivot,j,x,y)
   else:
    # The first five shaded faces coincide with the native whorl.
    # Only then do the continuous contours change curvature and aspect.
    op=q(f,7428,7434)
    if op>.001:graphic(p,t,MAIN.index(j),pivot,hub,points,grow)
    if op<1:
     with h.group(1-op):oldpetal(p,pivot,j,x,y)
 else:
  for j in (9,11,12,0,10):
   graphic(p,t,MAIN.index(j),pivot,hub,points,grow)
 if grow>0:p.l(lside,(h.dark,1-.78*q(t,3749,3756)),2.05)
 eye(p,f,t,hub,bow)
def draw(f):
 h.pic(h.stock8(),0,0,1280,720);h.daylight(f,.77)
 t,pos,foot,bow=pose(f)
 p=Page.__new__(Page);p.c=h.ps.b
 with h.tr(440,170):
  room_and_stalk(p,f,t,pos,foot)
  settle=q(t,3763,3767)
  if settle>0:h.pic(palm,0,0,460,460)
  if settle<1:
   with h.group(1-settle):unfold(p,f,t,pos,foot,bow)
 finish(f)
 h.mote(f,14);h.corners(f);h.frameskin(f,'E','WARMTH');h.lyric(f)
def apply(f,rgb):
 if not 7421<=f<=7482:return rgb
 a=h.printFrame(f,draw,1.5)
 # Paint only the action region, keeping decoded captions and frames intact.
 # The lock and moving pointer are printed in their original native pass.
 rgb[165:621,317:895]=a[165:621,317:895]
 return rgb


from hand import group,N,brass,cream,brown,arc,line,pol,wood,bolt,star,lock,cursor
def finish(f):
 with group(q(f,7442,7476)):
  for rr,co,w in [(241,N,30),(241,brass(518,529,246,90),26),(233,cream,2),(248,brown,2)]:arc(683,384,rr,59,62,co,w)
  for j in range(61,120):line(*pol(683,384,245,j),*pol(683,384,235 if j%5==0 else 240,j),wood,1)
  for j in [60,76,104,120]:bolt(*pol(683,384,241,j),6)
  star(683,626,10)
 if 7472<f<7545:
  with group(q(f,7472,7490)*(1-q(f,7535,7545))):lock(f)
 xx=seq(f,7421,654,7447,431,7488,379,7517,261,7531,263,7575,577,7587,609,7592,620)
 yy=seq(f,7421,550,7448,471,7492,332,7517,189,7531,196,7574,164,7587,211,7592,220)
 angle=seq(f,7421,-52,7518,-33,7536,-60,7574,-139,7592,-142)
 cursor(xx,yy,angle,1.12,7529<=f<=7532)
