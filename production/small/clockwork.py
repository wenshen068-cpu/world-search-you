"""Match the tiny automata and the tossed mushroom to earlier closeups.
The two puppets and the masks for the moving pages are the approved VII R5."""
from wbase import *
HERE=ROOT
sys.path.insert(0,str(ROOT.parent/'WSY_VII_Miniature_R1'))
import world as w, duo5 as d,register5 as r
os.chdir(HERE)
from world import tr,draw,grad,rad,poly,crop,svg,oval,line,box,dot,arc,a,cream,green,teal,oak,wood,gradmetal,ellipse,N,B,K,W,V,H as lavender,U,D,G,L,R,A,F,T,C
RANGES=[(6242,6370),(6371,6498),(6636,6691)]
if os.environ.get('VII_PASS'):RANGES=[RANGES[int(os.environ['VII_PASS'])]]
deck0,window0,flower0,mush0,wall0,spoon0=w.deck,w.window,w.flower,w.mushroom,w.wall,d.spoon5
oval0=w.oval
def deck(x,y,width,depth=13,h=14):
 with tr(x,y):
  # Shadow, laminated end grain and a bevelled rim. Grain follows each board.
  u=width
  poly([(3,h),(u-6,h),(u+3,h+6),(12,h+6)],a(N,.36))
  poly([(0,0),(u,0),(u-6,h),(5,h)],grad(0,0,0,h,'#ffe7a0','#c26839','#713340','#44233a',N),N,2.2)
  p=poly([(0,0),(depth,-depth),(u-depth,-depth),(u,0)],grad(0,-depth,4,1,'#b5593a','#ffcb73','#e58e44','#ffdc85'),N,2.1)
  with tr():
   crop(w.polygon([(0,0),(depth,-depth),(u-depth,-depth),(u,0)]))
   for j in range(2,int(depth),2):
    s=sin(x*.17+j*.27)*1.3
    draw(f'M0 {-j} Q{u*.46} {-j+s} {u} {-j+s*.33}',None,a('#773951' if j%4 else cream,.61),.6)
   for k in range(12,int(u),39):
    line(k,0,k+depth*.55,-depth,'#57263a',1.15)
    line(k+1.2,0,k+1.2+depth*.55,-depth,cream,.72)
    dot(k+4,-2.5,1.08,N);dot(k+4.4,-2.8,.46,L)
   if width>85:
    with tr(width*.59,-depth*.51):
     for b in [2,5,8.5]:oval(0,0,b,b*.23,None,a(wood,.81),.56)
  line(1,1,u-1,1,cream,1.45)
  line(5,h-3,u-6,h-3,R,.86)
  for k in range(10,int(u-6),22):
   box(k-4,3.1,8,h-7.2,N,'#d98a52',.7,1)
   dot(k,(h-1)*.5,1.95,grad(k-2,4,k+1,7,W,L,R),N,.55)
   line(k-1,(h-1)*.5+.5,k+1,(h-1)*.5-.5,D,.6)
def bud(x,y,radius,an):
 with tr(x,y,an,radius/20):
  for i in range(5):
   with tr(0,0,i*72+sin(x+i)*4,1,1+.036*cos(i*4+y)):
    draw('M0 2 C-7 -2 -15 -15 -8 -21 Q-6 -23 -2 -22 L0 -20 Q6 -25 10 -19 C14 -9 5 -1 0 2 Z',grad(-8,-20,3,1,'#ffe2cf','#ca8eea','#844bb1','#402662'),N,1.32)
    draw('M-7 -19 Q-4 -12 -2 -4 Q-10 -14 -7 -19',lavender)
    draw('M7 -18 Q6 -7 1 -3 L5 -15 Z',a(D,.67))
    for j in (-3,0,3):draw(f'M0 -3 Q{j*.7} -10 {j} -15',None,a(cream,.61),.67)
  dot(0,0,4.8,'#7f3d42',N,.86)
  for j in range(7):dot(3.2*cos(j*.9),3.2*sin(j*.9),1.32,L if j%2 else G)
  dot(-.3,0,1.7,cream)
def window(f):
 window0(f)
 with tr(-9,340,0,1,.8):
  with tr(-69,-34):
   for side in (-1,1):
    with tr(0,0,0,side,1):
     draw('M0 0 Q5 -31 45 -23 Q39 -3 0 0',grad(-1,-4,34,-26,'#124052',teal,green,'#d9e795'),N,1.8)
     draw('M2 -1 Q18 -15 43 -22 Q28 -19 2 -1',L)
     for i in range(6):
      x=8+i*4.6; y=.007*x*x-.81*x
      draw(f'M{x} {y} Q{x} {y-4} {x+4} {y-8+i*.74}',None,a(cream,.68),.63)
      line(x,y,x+7,y+.4,green,.63)
   draw('M-29 1 L29 1 L20 30 Q-3 34 -20 30 Z',grad(-30,0,27,0,'#442640','#a74736','#ea874a','#ffc474','#b65939','#693048',D),N,1.8)
   draw('M-27 6 Q0 11 26 6 L24 12 Q0 16 -26 11 Z',a(N,.66))
   for j in (-17,-9,0,9,17):
    with tr(j,17-.008*j*j,14*j/17):
     draw('M0 -6 Q2 -1 4 0 Q1 2 0 6 Q-1 1 -4 0 Q-1 -2 0 -6',teal,N,1.1)
     dot(-.7,-.34,1.13,cream)
   draw('M-20 25 Q-2 29 20 25',None,L,1.4)
   box(-33,-6,66,11,grad(-32,0,32,0,N,teal,'#b2e7c6',teal,N),N,2,3)
   line(-30,-3,29,-3,cream,1.3)
def mushroom(x,y,ang,scale=1):
 with tr(x,y,ang,scale):
  # Lacquer cap with a rolled cream lip, curved gills and a tapered, fluted stem.
  cap='M-25 0 C-24 -12 -16 -23 -6 -24 Q3 -26 12 -21 C20 -17 24 -8 25 0 C17 8 -14 8 -25 0 Z'
  draw(cap,rad(-11,-18,38,'#ffd087','#d86039','#933137','#4c2033'),N,2.05)
  with tr():
   crop(svg(cap))
   for j in range(-20,22,2):
    draw(f'M{j*.57} -23 Q{j*.79} -16 {j+sin(j)*3} -2',None,a(cream,.13),.57)
   draw('M-20 -11 Q-12 -25 1 -23 Q-10 -21 -12 -18 L-10 -18 Q-16 -16 -20 -11',cream)
   draw('M18 -14 Q23 -8 22 -1 L18 -3 Z',a('#391739',.58))
   for u,v,rr,t in [(-13,-9,3,-24),(1.3,-16.5,3.8,7),(11,-9.6,2.33,20),(-4,-13,1,0),(12,-15,1.1,13),(-17,-12,.74,0)]:
    with tr(u,v,t):
     oval(0,.66,rr,rr*.78,'#843033')
     oval(0,0,rr,rr*.75,grad(0,-rr,0,rr,cream,'#ffe09c','#d88849'))
  draw('M-25 0 C-20 -9 20 -8 25 0 C23 8 -19 10 -25 0 Z','#fff0c1',N,1.1)
  draw('M-23 0 C-15 -6 15 -6 23 0 C17 6 -15 8 -23 0 Z','#56273a')
  for j in range(-11,12):
   u=j*1.88
   draw(f'M{j*.38} 0 Q{u*.7} .7 {u} {4.9-u*u*.0097}',None,'#edb272',.56)
   draw(f'M{j*.47} 0 L{u} {-3.93+u*u*.0083}',None,'#ffcf91',.44)
  draw('M-6 .8 Q-5 9 -9 16 C-13 22 9 24 10 17 Q6 6 6 1 Q0 -2 -6 .8 Z',grad(-9,0,11,0,'#804139','#ffd692',cream,'#e7af69','#78353b'),N,1.62)
  draw('M-5 .7 Q1 -.7 6 .6 L6 6 Q1 2 -5 5 Z',a('#71303b',.65))
  for i in [-4,-2,.5,3,5]:
   draw(f'M{i} 3 Q{i*.75} 7 {i*1.42} 16',None,a('#9b543a',.72),.51)
  oval(.48,18.2,8.62,2.74,'#d79152','#702e35',.78)
  oval(.48,18,7,1.74,cream)
  line(-2,18,2.8,18,'#bb703c',.53)
def silver(t):
 with tr():
  crop(ellipse(0,0,51.7,15.6))
  oval(0,0,53,17,grad(-39,8,48,-10,N,'#393061','#68487a',B,'#29445e','#7eb2c2',cream))
  draw('M-60 -9 Q-20 12 57 -16 L57 -5 Q3 17 -60 -3 Z',grad(-42,1,44,-8,'#f6e7d1','#7287bb','#d8e5da','#f6e7b9'))
  draw('M-52 0 C-29 21 37 14 54 -5 L51 10 Q-2 29 -52 4 Z',grad(-28,5,41,-6,N,lavender,W,teal))
  draw('M-45 4 Q-26 18 24 12',None,W,1.4)
  draw('M-49 2 C-33 -17 16 -20 32 -10 Q-10 -20 -39 -4 Z',W)
  draw('M33 -10 Q69 -1 30 9 L40 2 Z',a(cream,.73))
  for i in range(3):
   line(-34+i*4,-12,-21+i*4,13,a(W,.26),1.2)
  if t<1:
   with tr(3+55*t,-1+8*t,4,.52,-.29):
    draw('M-22 1 Q-21 -23 -2 -21 Q21 -20 23 1 Z','#b65840',N,1.8)
    oval(1,1,22,4,'#f8e4ac',N,2)
    draw('M-6 1 L-8 19 Q1 22 9 18 L6 1 Z',cream,N,2)
    oval(-6,-12,3,2,L)
  draw('M-49 2 Q-25 14 38 2',None,a(cream,.69),1.25)
def bowl(x,y,rx,ry,*a0,**k0):
 oval0(x,y,rx,ry,*a0,**k0)
 if x==242 and y==-3 and rx==35 and ry==13:
  with tr(242,-3,0,.65,.77):silver(1)
def spoon(t):
 spoon0(t)
 with tr(238,390-54*t,5-22*t,1.52),tr(-75,-41),tr(216,40,-2):
  silver(q(_frame,6650,6657))
  oval(0,0,56,18.3,None,'#efdcac',.9)
def crystal(rt,y,b,f,fore,op):
 wall0(rt,y,b,f,fore,op)
 if not fore or b-y<31:return
 intensity=op*q(b-y,32,176)
 with tr(0,y,0,1,(b-y)/350):
  with tr(5*sin(f*.017),0):
   draw('M-187 45 Q-154 121 -162 180 Q-172 110 -187 85 Z',grad(-185,50,-157,169,a(W,.08*intensity),a(W,.42*intensity),a(W,.07*intensity)))
   draw('M-173 49 Q-131 124 -148 215 Q-144 123 -173 65 Z',a(cream,.28*intensity))
   draw('M191 202 Q197 303 137 342 L116 347 Q188 266 191 202',a(W,.13*intensity))
def state(new):
 w.deck,w.window,w.flower,w.mushroom,w.wall,w.oval,d.mushroom,d.spoon5=(deck,window,bud,mushroom,crystal,bowl,mushroom,spoon) if new else (deck0,window0,flower0,mush0,wall0,oval0,mush0,spoon0)
@cache(2)
def frozen(new):
 global _frame
 _frame=6674
 state(new)
 return r.version5(6674)
def apply(f,rgb):
 global _frame
 _frame=f
 if f<6675:
  get=w.still if f<6500 else r.version5
  state(False);old=get(f)
  state(True);new=get(f)
 else:
  old,new=frozen(False),frozen(True)
 # Apply only the changes in the puppet, under the approved transition masks.
 diff=cv.bitwise_not(cv.inRange(cv.absdiff(new,old),(0,0,0),(1,1,1)))
 mask=cv.dilate(diff,np.ones((3,3),'uint8'))
 if f>=6675:
  mask[:58]=0;mask[626:]=0
  for j in range(8):
   for i in range(8):
    delay=(j%4+i%4)*.77+(i//4)*2
    half=round(80*q(f,6674+delay,6684+delay));x=160*i+80;y=58+71*j
    mask[y:y+71,x-half:x+half]=0
 # Keep the original printed lyrics and matte details in the final composite.
 protected=cv.bitwise_not(cv.inRange(cv.absdiff(old,rgb),(0,0,0),(45,45,45)))
 if f<6500:
  mask[:105]=0;mask[641:]=0
  if 6461<=f<=6488 or 6496<=f<=6498:
   plate=cv.imdecode(np.fromfile(OLD/'act67/plates'/f'{f}.png',np.uint8),cv.IMREAD_UNCHANGED)
   mask[424:424+len(plate)][plate[:,:,3]>0]=0
 else:mask[:80]=0;mask[618:]=0
 if __name__=='__main__':print(f,cv.countNonZero(mask),cv.countNonZero(cv.bitwise_and(mask,protected)),flush=True)
 cv.copyTo(new,mask,rgb)
 return rgb
if __name__=='__main__':
 import time
 st=time.time()
 for v in sys.argv[1:]:
  f=int(v)
  input0=list(decode(f,f))[0]
  pic=apply(f,input0)
  I.fromarray(pic).save(ROOT/'qa'/f'c{f}.jpg',quality=96,subsampling=0)
  print('sec',round(time.time()-st,2),flush=True)

