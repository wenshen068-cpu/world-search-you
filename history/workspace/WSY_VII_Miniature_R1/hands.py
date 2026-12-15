"""R1 hand insert. Render at 5x cell size before filtering."""
from act import *
import press,mini_pairs as mp
orig=mp.stage
out=ROOT/'Hands_R2';out.mkdir(exist_ok=True)
edge='#22182e';shade='#b85d56';peach='#f5af82';pale='#ffedca';light='#fff5dd';wine='#904245'
def sleeve(x,y,r,night=False):
 with tr(x,y,r):
  main,mid,glint=('#20304a','#376485','#82d2cb') if night else ('#342055','#7545a3','#d6a3ff')
  draw('M-132 -21 L-38 -18 L-23 -15 L-19 -17 L-5 -15 L-1 16 L-28 19 L-33 16 L-132 23 Z',grad(0,-18,0,21,main,mid,main),edge,2)
  draw('M-61 -15 Q-28 -5 -22 4 L-34 1 L-21 11 Q-45 0 -61 -15',main)
  ln([(-55,-12),(-33,-5),(-24,1)],glint,1)
  draw('M-21 -17 Q-9 -1 -17 18 L-2 17 Q6 4 -3 -16 Z',main,edge,1.7)
  for i in (-19,-14,-5):
   with tr(i,0):draw('M0 -15 Q6 -1 2 15',None,G if i!=-14 else glint,1.35)
  dot(-7,3,3.4,G,edge,1);dot(-8,2,1.1,W)
  if not night:
   with tr(-33,2):
    draw('M-9 0 L-2 -2 L0 -10 L2 -2 L9 0 L2 2 L0 10 L-2 2 Z',L,edge,1.3)
    line(0,0,0,8,wood,1.5)
def form(s,fill=None,w=2):
 draw(s,fill or grad(0,-15,0,16,light,pale,'#fbc499'),edge,w)
def palm(t,j):
 u=q(t,0,13)-q(t,20,29)
 lift=q(t,3,12)-q(t,21,28)
 with tr(39+39*u,45-3*u, -9+6*u):
  # Fan the three far fingers from the metacarpals. Each tip has its own arc.
  for n in (2,1,0):
   k=q(t,3+n,12+n)-q(t,21-n,28-n)
   with tr(30-n*2,5+n*3, -1+7*n-(1-k)*(10+n*2),(1-n*.14)*(.71+.29*k),.88):
    bend=4*(1-k)
    s=f'M-8 -6 Q4 -6 14 -5 L26 -5 Q35 {-6-bend} 39 {-6-bend} C44 {-6-bend} 44 {0-bend} 40 {2-bend} L27 5 Q19 8 9 8 Q-6 9 -8 -6 Z'
    form(s,grad(0,-6,0,8,pale,peach,shade),1.85)
    draw('M13 -2 Q15 1 14 4 M27 -3 L28 0',None,shade,1)
  # Index and thenar pad share an uninterrupted contour.
  b=-13+5*lift
  form(f'M-24 -7 C0 -6 2 -13 17 -10 Q24 -10 34 -7 L50 -8 L64 {b} Q76 {b-3} 77 {b+1} C78 {b+5} 73 {b+7} 65 {b+8} L52 2 L37 7 Q31 16 21 17 Q14 19 4 12 L-24 13 Z')
  draw('M-11 7 Q2 5 11 12 Q22 18 34 8 Q24 19 12 15 L2 11 L-10 12 Z',peach)
  draw('M36 -4 Q41 -2 41 1 M54 -5 L55 -2 M63 -6 L64 -4 M11 6 Q18 4 24 -2 M19 8 Q25 4 29 5',None,shade,1.05)
  with tr(6,-3,18*(1-lift)):
   draw('M-6 -3 Q0 -6 7 -10 L14 -19 C21 -24 24 -18 20 -13 L16 -5 Q13 5 4 8',pale,edge,2)
   draw('M2 5 Q10 2 14 -5 Q11 4 4 7 Z',peach)
   draw('M14 -18 Q19 -21 20 -18 L17 -14 L13 -15 Z',light,shade,.85)
  sleeve(-5,1,-7)
def offered(t,j):
 u=q(t,3,16)-q(t,23,32)
 k=q(t,6,15)-q(t,23,31)
 with tr(278-39*u,25+5*u,10-7*u,-1,1):
  # Back of hand, recessed thumb and curled fingers.
  form('M1 7 Q19 9 24 17 L35 23 Q41 27 38 30 Q35 34 27 30 L5 19 Z',peach)
  for i in (2,1,0):
   with tr(27-i*4,2+i*2,32+i*10-k*(21-i*2)-j*1.2):
    form('M-8 -8 L16 -6 Q22 -6 24 -1 L28 9 Q30 15 23 21 C20 24 15 23 17 18 L18 14 Q19 11 16 9 L12 6 L-6 9 Z',grad(0,0,7,20,pale,peach,shade),1.85)
    draw('M16 0 L21 1 M19 12 L24 11',None,wine,.9)
  b=16-11*k
  form(f'M-26 -10 Q-3 -7 11 -13 C21 -16 28 -12 37 -10 L55 -6 L71 {b-4} C79 {b} 78 {b+5} 73 {b+6} Q68 {b+7} 61 {b+4} L49 4 L35 4 Q19 9 10 11 L-26 10 Z')
  draw(f'M64 {b-4} Q71 {b-3} 74 {b+1} L72 {b+3} L63 {b} Z',light,shade,.85)
  draw('M-8 -5 Q11 -8 23 -11 M22 -6 L39 -3 M49 -3 L48 0 M54 -3 L53 0 M8 6 Q13 6 18 2',None,shade,1)
  sleeve(-6,0,-5,True)
def grip(t,j):
 lift=q(t,5,10)-q(t,12,20)
 ang=degrees(.13+.065*q(t,1,5)-lift*.43)
 with tr(46,37,ang):
  form('M-72 9 L-31 -6 Q-23 -15 -9 -16 L10 -15 Q18 -13 17 -3 L13 11 L0 17 L-23 15 L-59 26 Z')
  for w,c in [(11,edge),(7,A),(3,W)]:line(-24,0,74,0,c,w)
  for i in range(18,61,9):ln([(i,2),(i+4,-2),(i+8,2)],R,1.2)
  oval(74,1,24,9,A,edge,2);oval(74,-1,23,7,light,edge,1.5)
  oval(74,-1,18,4,grad(57,0,90,0,B,A,W),N,1)
  for i in range(4):
   with tr(10-i*8,3+sin(i)*2,8-i*4,1-.055*i,1-.09*i):
    form('M-5 4 L-6 -3 Q-5 -10 1 -8 Q6 -7 6 -1 L5 9 Q3 15 -2 13 Q-6 12 -5 4 Z',grad(0,-8,0,13,light,pale,peach),1.65)
    draw('M-3 -3 Q0 -9 3 -4 L3 0 L-3 0 Z',light,shade,.8)
    line(-3,5,2,5,shade,.9)
  draw('M-29 -2 Q-19 -16 -11 -17 L6 -18 L19 -11 Q24 -6 19 -4 Q16 -2 10 -5 L4 -7 L-6 -5 Q-13 2 -21 3',pale,edge,2)
  draw('M11 -14 Q18 -13 19 -8 L17 -6 L9 -10 Z',light,shade,.9)
  draw('M-19 -6 Q-12 -11 -5 -10 M-2 -14 L-3 -11',None,shade,1)
  sleeve(-24,5,-22)
@cache(400)
def study(g,j,t):
 s=5
 surf=sk.Surface(320*s,72*s);old=getattr(press,'b',None);press.b=surf.getCanvas();press.b.scale(s,s)
 press.b.clear(rgb('#3b676a' if g==1 else '#4e4266'))
 for x in range(-72,320,9):line(x,0,x+72,72,'#475471',1)
 if g==3:palm(t,j);offered(t,j)
 else:
  grip(t,j)
  if t<8:
   ang=.13+.065*q(t,1,5)-.43*q(t,5,10)
   mushroom(46+74*cos(ang),37+74*sin(ang)-14,3,.67)
 for x in (0,160):
  for i in (x+8,x+152):
   for y in (7,65):bolt(i,y,2.4)
  box(x+1,1,158,70,None,W,2)
 press.b=old
 z=I.fromarray(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)[:,:,:3])
 return z
@cache(500)
def upgraded(g,j,t):
 if g not in (1,3):return orig(g,j,t)
 z=study(g,j,t).resize((320,72),I.Resampling.LANCZOS)
 if g==1:
  o=orig(g,j,t)
  z.paste(o.crop((160,0,320,72)),(160,0))
  if t>=8:
   k=q(t,8,18);xx=119+(256+26*(1-q(t,1,9))-10*j-119)*k
   yy=15+7*k-4*sin(pi*k)
   if xx<206:
    left=z.crop((0,0,160,72))
    if xx<187:mp.mushroom(left,xx,yy,18+j*2)
    if 9<=t<=16:
     for i in (0,1):mp.ln(left,[xx-42,yy+i*6,xx-21,yy-2+i*6],mp.G,2)
    z.paste(left,(0,0))
 return z
def sheet():
 z=I.new('RGB',(1280,576),N)
 for r,t in enumerate([2,10,16,25]):
  for i,g in enumerate([1,3]):
   z.paste(study(g,r,t).crop((0,0,800 if i==0 else 1600,360)).resize((320 if i==0 else 640,144),I.Resampling.LANCZOS),(0 if i==0 else 640,r*144))
   z.paste(orig(g,r,t).crop((0,0,160,72)).resize((320,144)),(320,r*144)) if i==0 else None
 z.save(out/'proof.png')
if __name__=='__main__':sheet()


