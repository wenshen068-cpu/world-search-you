from press import *
import press,old_self as vi
from PIL import Image as I
VROOT=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1'
S91=VROOT/'91'
sys.path.insert(0,str(VROOT.parent));sys.path.insert(0,str(S91))
import scene as prev
sys.path.insert(0,str(ROOT))
import mini_pairs as pairs
def bitmap(im):return sk.Image.fromarray(np.array(im.convert("RGBA")),colorType=sk.ColorType.kRGBA_8888_ColorType)
latch=bitmap(prev.view().crop((183,235,280,324)))
paper=bitmap(prev.old)
portrait=bitmap(prev.bust())
os.chdir(ROOT)
import csv
lyrics=list(csv.DictReader(open(S91/'lyrics.csv',encoding='utf-8-sig')))
cream='#fff4cb'; teal='#327882';green='#89dbc5';inkblue='#2d3359';wood='#af5744';oak='#efaa62';pink='#ff8e77';silver='#adaadf'
def gradmetal(x,r,rt=False):
 palette=[N,'#63374a','#cb7940',L,'#f6b75e','#904429','#582e35',G,W,R,N] if rt else [N,D,'#8284c1',W,H,'#8783cb','#474378',A,W,T,N]
 return grad(x-r,0,x+r,0,*palette)
def ellipse(x,y,u,v):
 return sk.Path().addOval(rect(x-u,y-v,2*u,2*v))
def hole(x,y,w,h):
 pts=[(x+w*cos(j*pi/8)*[1,.21,.51,.21][j%4],y+h*sin(j*pi/8)*[1,.21,.51,.21][j%4]) for j in range(16)]
 poly(pts,N,R,2)
 with tr():
  crop(polygon(pts));pic('board',-640,y-360)
  ln(pts+[pts[0]],a(N,.7),7)
  for i in range(-7,8):line(x-w,y+i*7+14,x+w,y+i*7-14,a(T,.47),.7)
def rim(y,w,h,right,front,th=18):
 metal=gradmetal(0,w,right);cl=L if right else H
 with tr():
  clip(-w-10,y if front else y-h-40,2*w+20,h+th+30 if front else h+40)
  for off,co,k in [(th,N,11),(th-4,metal,11),(th-1,cl,1.2),(5,N,13),(4,metal,10),(0,N,11),(0,metal,8),(-2,W,1.6)]:
   oval(0,y+off,w,h,None,co,k)
  for j in range(1,100):
   ang=pi*j/100
   x=w*cos(ang);v=y+h*sin(ang)
   line(x,v+8,x,v+(th if j%5==0 else 11),N,1.3 if j%5==0 else .72)
   if not j%10:bolt(x,v+th*.65,3.8)
  for i in [-1,1]:
   arc(0,y,w,40 if i>0 else 111,23,W,3,h)
def skyline(y,w,h,rt):
 with tr(0,y,0,w/195,h/90):
  for j in range(3):
   rng=random.Random(23+j)
   p=[]
   for i in range(41):
    x=i*9.75-195
    v=-max(0,(abs(x)-30)*.52+25*sin(x*.047+j*1.4)+rng.uniform(-8,16)-j*19)
    p.append((x,v))
   with tr():
    crop(polygon(p+[(195,35),(-195,35)]))
    box(-196,-138,393,180,(['#a15b50','#674058','#322440'] if rt else ['#7751aa','#48337b',B])[j])
    for i in range(-226,238,5):line(i,24,i+65,-89,a(cream,.35),.78)
   ln(p,G,1.25)
def footing(f,rt,bottom,h,t):
 with tr(0,bottom,0,.91+.09*t,1):
  if t:
   for sign in [-1,1]:
    with tr(sign*139,31,0,sign*t,t):
     poly([(-24,1),(19,-7),(33,26),(22,33),(-13,33)],N,G,2)
     box(-10,22,40,8,gradmetal(10,21,True),N,2,3);bolt(5,11,5)
  oval(0,12*t,203,h,gradmetal(0,205,rt),N,4)
  oval(0,0,202,h,grad(0,-h,0,h,D if not rt else '#7b4236',N,inkblue),N,3)
  rim(0,200,h,rt,False)
  with tr(0,0,0,1,h/200):
   for j in range(120):
    ang=j*3
    line(*pol(0,0,177 if j%5 else 157,ang),*pol(0,0,190,ang),G if rt else H,2)
   for r in [186,171,152,147,109,104,87]:dot(0,0,r,None,R if rt else A,1.6)
   if rt:
    if f<6248:vi.disk((179-32*t)*(1-q(f,6237,6248)),6220,1,0,True)
    hole(0,0,107-14*t,107-14*t)
   elif f<6264:vi.disk((179-40*t)*(1-q(f,6245,6264)),6220,-1,1,True)
  rim(0,200,h,rt,True,22)
def arm(f,rt,y,h,show):
 ang=seq(f,6231,0,6242,.52,6249,.39 if rt else .47,6292,.43,6306,1.06,6313,1,6473,1,6498,0)
 if show<=.002:return
 with tr(0,y+44,0,1,show):
  arch=77+ang*33
  p=sk.Path().moveTo(-238,0).cubicTo(-234,-arch*1.32,-141,-arch,-71,-arch).lineTo(71,-arch).cubicTo(141,-arch,234,-arch*1.32,238,0)
  for col,k in [(N,19),(gradmetal(0,240,rt),14),(N,6),(L if rt else W,2)]:path(p,None,col,k)
  with tr(0,-arch):
   box(-86,-12,172,24,grad(0,-12,0,12,R,L,wood,D,N),N,3,10)
   for x in range(-69,70,6):line(x,-9,x-6,8,N,1)
   for x in [-74,74]:box(x-6,-14,12,28,gradmetal(x,6,True),N,2,3)
   line(-57,-6,58,-6,cream,2)
def joint(x,y,rt,s):
 if s<.01:return
 with tr(x,y,0,s):
  poly([(-21,-24),(-6,-38),(13,-29),(22,5),(8,36),(-12,30)],gradmetal(0,24,rt),N,3)
  for r,c in [(24,N),(21,gradmetal(0,21,True)),(16,N),(13,gradmetal(0,13,rt))]:dot(0,0,r,c)
  bolt(0,0,9)
def wall(rt,y,b,f,fore,op):
 height=b-y
 with tr(0,y,0,1,height/350):
  if not fore:
   draw('M-231 0 Q-231 60 -210 90 C-170 174 -245 257 -197 349 Q0 425 197 349 C245 257 170 174 210 90 Q231 60 231 0 Z',grad(-230,0,230,0,*[a(c,o*op) for c,o in [(teal,.75),(C,.19),(W,.08),(W,.08),(C,.15),(teal,.59)]]))
   for s in [-1,1]:
    with tr(0,0,0,s,1):
     for j in range(6):
      x=204-j*6
      draw(f'M{x} 0 C{x-78} 134 {x+2} 200 {x-30} 324',None,a(T,.26),.86)
   return
  for sign in [-1,1]:
   with tr(0,0,0,sign,1):
    for dx,k,col in [(0,5,N),(-3,4,G if rt else H),(-11,12,a(teal,.54)),(-10,1.6,W),(-19,2,N),(-24,4,a(W,.78))]:
     with tr(dx,0):draw('M231 5 Q231 60 210 90 C170 174 245 257 197 349',None,col,k)
    draw('M206 42 Q174 111 176 158 Q173 121 184 74 Z',a(W,.82))
    draw('M192 243 Q206 305 172 339 L160 342 Q185 314 192 243 Z',a(W,.69))
    for j in range(31):
     yy=110+j*6;xx=197+12*cos((yy-70)*.025)
     line(xx,yy,xx-9,yy+7,a(N,.6),.86)
    for j in range(7):line(214-j*2,62+j*5,194-j*2,75+j*5,W,1)
    draw('M196 297 Q210 286 214 262 L220 293 L206 354 L173 366 Z',gradmetal(196,23,rt),N,2)
    bolt(203,313,6)
def deck(x,y,w,d=13,h=14):
 with tr(x,y):
  poly([(3,h),(w-6,h),(w+3,h+6),(12,h+6)],a(N,.36))
  poly([(0,0),(w,0),(w-6,h),(5,h)],grad(0,0,0,h,wood,'#643649',N),N,2)
  poly([(0,0),(d,-d),(w-d,-d),(w,0)],oak,N,2)
  for i in range(6,int(w-d),16):line(i,0,i+d*.65,-d,N,.8)
  line(1,1,w-1,1,cream,2)
  for i in range(9,int(w-4),19):box(i,4,6,5,N,G,.7)
def flower(x,y,r,an):
 with tr(x,y,an,r/20):
  for i in range(5):
   with tr(0,0,i*72):
    draw('M0 2 Q-16 -14 -5 -22 L0 -19 L5 -22 Q15 -12 0 2',grad(0,-21,0,0,H,'#a366ea',U),D,1.6)
    line(0,-15,0,-6,cream,1.3)
  dot(0,0,4,G,N,1)
def window(f):
 sway=seq(f,6393,0,6402,17,6414,-4,6425,0)
 with tr(-9,340,0,1,.80):
  # arch, reveal, casement
  for z,c,k in [(1,N,5),(.966,G,2),(.93,D,3),(.857,grad(0,-145,0,0,cream,'#ffdd84','#ffa164'),W and 2)]:
   with tr(0,0,0,z):
    draw('M-128 0 L-128 -86 C-128 -198 128 -198 128 -86 L128 0 Z',c,N,k)
  for j in range(1,10):
   t=j*pi/10;line(0,-80,109*cos(t),-80-65*sin(t),wood,2.4)
  box(-111,-84,222,9,wood,N,2);line(-108,-82,108,-82,cream,2)
  box(-4,-145,10,145,wood,N,2);line(-1,-142,-1,-2,cream,1.8)
  for j in range(6):line(12,-66+j*6,40+j*6,-76,cream,1.2)
  with tr(108,-90,0,-1,1):
   draw(f'M-3 -3 L43 -3 Q38 25 16 45 L{36+sway} 85 Q{29+sway} 93 16 86 L0 90 Z',grad(0,0,44,0,'#c76956','#ffaf87',cream),N,2)
   for i in range(4):draw(f'M{13+i*7} 0 Q{11+i*4} 27 10 43 L{9+i*6+sway*i/4} 85',None,wood,1.2)
   box(-2,39,22,6,G,N,1.6)
  pic(latch,-11,-70,50,46)
  deck(-142,0,284,11)
  for x,y,r in [(-79,-106,25),(-28,-87,17),(-106,-65,22),(-51,-128,16),(-54,-81,27)]:
   draw(f'M-69 -27 Q-70 -60 {x} {y}',None,N,6);draw(f'M-69 -27 Q-70 -60 {x} {y}',None,teal,3)
   flower(x,y,r,x+7)
  for sign in [-1,1]:
   with tr(-69,-34,0,sign,1):
    draw('M0 0 Q5 -31 45 -23 Q39 -3 0 0',green,N,2);line(1,-1,37,-19,teal,2)
  poly([(-98,-33),(-40,-33),(-49,-4),(-89,-4)],grad(-98,0,-43,0,wood,pink,wood,D),N,2)
  box(-102,-40,66,11,oak,N,2,3);line(-93,-21,-47,-21,L,3)

def lever(f):
 t=seq(f,6336,0,6353,1,6361,1.74,6367,2)
 x,y=34+15*sin(pi*t),500-15*cos(pi*t)
 with tr(34,500,180*t):
  for j in range(16):
   with tr(0,0,22.5*j):box(-4,-38,8,12,oak,N,2)
  dot(0,0,32,gradmetal(0,33,True),N,2);dot(0,0,25,N,G,1)
  for j in range(6):
   with tr(0,0,j*60):line(0,0,0,-23,G,5)
  bolt(0,0,9)
 for k,c in [(10,N),(6,G),(2,cream)]:line(x,y,64,454+19*sin(pi*t/2)**2,c,k)
 bolt(x,y,7)
 with tr(-98,444,7*sin(pi*t/2)**2):
  for k,c in [(9,N),(6,oak),(2,cream)]:
   px=147;py=-8
   line(px,py,145-4*sin(pi*t/2),-47-17*sin(pi*t/2)**2,c,k)
  bolt(145-4*sin(pi*t/2),-47-17*sin(pi*t/2)**2,5)
  for xx in [15,149]:
   with tr(xx,3,0,1,1 if xx==15 else .42):
    poly([(-8,1),(10,1),(6,73),(-11,73)],wood,N,3)
    line(-4,10,-6,66,oak,4)
    box(-14,57,24,17,gradmetal(-2,12,True),N,2,2);bolt(-3,64,4)
  deck(0,0,180,24,17)
  with tr(57,-15):
   oval(8,2,39,6,a(N,.55))
   oval(20,-21,14,10,None,N,8);oval(20,-21,14,10,None,cream,4)
   draw('M-24 -34 L-18 -5 Q0 7 18 -5 L24 -34 Z',grad(-22,0,22,0,C,W,green,teal),N,2.5)
   oval(0,-34,24,7,cream,N,2)
   with tr(0,-34,seq(f,6339,0,6355,-12,6365,7,6372,-3,6378,0)):oval(0,0,20,4,wood,N,1)
   line(-15,-22,13,-22,teal,2)
def mushroom(x,y,ang,scale=1):
 with tr(x,y,ang,scale):
  draw('M-6 -2 L-9 18 Q1 25 10 17 L6 -2 Z',cream,N,2)
  draw('M-25 0 C-19 -32 19 -32 25 0 Z',grad(0,-24,0,0,pink,'#cb352e'),N,2.5)
  for u,v,r in [(-13,-8,3),(0,-16,4),(9,-7,2.4)]:dot(u,v,r,cream)
  oval(0,0,25,6,cream,N,2)
  for i in range(-4,5):line(i*3,-2,i*5,2,wood,1)
def kitchen(f):
 p=q(f,6362,6381);lift=seq(f,6355,0,6360,9,6365,-16,6375,0,6381,5,6386,0)
 for j in range(7):
  deck(66+j*11,521-j*16,52,10,14)
 deck(66,405,113,11)
 for x in [86,145]:box(x,382,12,18,wood,N,2)
 with tr(-137,408,-13):
  box(-11,-9,237,19,grad(0,-9,0,10,W,A,B),N,3,9)
  line(0,-6,223,-6,cream,2)
  for i in range(4,195,12):ln([(i,3),(i+5,-2),(i+10,3)],L,1.4)
  oval(241,3,44,21,B,N,3);oval(241,-3,44,18,F,N,2)
  oval(242,-3,35,13,grad(210,0,272,0,B,A,W),N,1)
  arc(242,-3,32,140,90,W,2,10)
  bolt(0,0,6)
 with tr(64,391,lift):
  for k,c in [(15,N),(10,wood),(3,oak)]:line(-27,5,59,-17,c,k)
  draw('M16 -20 Q20 22 95 0 L109 -23 Z',grad(18,0,110,0,N,A,B,N),N,3)
  oval(62,-22,47,11,N,G,2.5)
  for u in [32,42]:bolt(u,-11,3.6)
 mushroom(132-20*p,355-91*4*p*(1-p)+lift*.7,14+360*p,.91)
 with tr(64,391,lift):arc(62,-22,47,0,180,L,3,11)
def roof(f):
 u=seq(f,6383,0,6395,1,6399,.94,6408,0)
 deck(-176,417,93)
 for x in [-163,-107]:
  box(x,351,10,59,wood,N,2);line(x+2,356,x+2,404,oak,2)
 with tr(-142+u*78,378-18*u,-17*u):
  box(-34-u*40,-14,45+u*40,27,cream,N,2,10)
  for j in [-1,0,1]:oval(13-4*abs(j),j*11,11,8,cream,N,2);oval(15-4*abs(j),j*11,5,4,pink)
  dot(1,0,13,cream);oval(1,1,7,8,pink)
 box(-175,355,18,58,grad(-175,0,-157,0,wood,oak,wood),N,2);bolt(-166,367,4)
 poly([(-189,359),(-150,303),(-100,300),(-66,349),(-115,360)],'#ffe291',N,2.7)
 box(-175,355,18,58,grad(-175,0,-157,0,wood,oak,wood),N,2);bolt(-166,367,4)
 poly([(-189,359),(-150,303),(-115,360)],oak,N,2)
 poly([(-105,359),(-88,330),(-66,349)],cream,N,1.8)
 for j in range(4):line(-141+j*5,309+j*8,-104+j*5,307+j*8,wood,1.4)
 bolt(-148,320,4)
 x=-118+u*74
 for c,k in [(N,4),(V,2.5)]:
  draw(f'M-149 322 Q-105 377 {x} {380-18*u} Q{18+u*6} {410-49*u} 88 292',None,c,k)
def water(f,y):
 draw(f"M-185 {y} Q0 {y+55} 185 {y} L178 538 Q0 599 -178 538 Z",a(teal,.18))
 arc(0,y,187,4,172,teal,6,24)
 arc(0,y,187,6,165,green,3,24)
 for i in range(4):
  arc(0,y+4+i*5,178-i*6,10+i*9,64-5*i,a(W,.8),1.4,23)
 for i in range(5):
  u=((f-6252+i*21)%106)/106
  x=-159+77*i+6*sin(6*u)
  dot(x,y+18+86*(1-u),5*(1-u**8),a(teal,.37),W,1.2)
 t=q(f,6398,6416)
 if t>0:
  with tr(-57+112*t+24*sin(3*pi*t),243+(y-222)*t,380*t):
   draw('M0 -13 Q19 -1 0 11 Q-11 3 0 -13',H,U,2)
  for i in [0,4,8]:
   v=q(f,6415+i,6438+i)
   if 0<v<1:oval(54,y+21,v*119,v*16,None,a(cream,1-v),2)
def pop(f,start,end,d):
 t=seq(f,start,.001,end-4,1.04,end,1)
 return tr(0,d*(1-t),0,1,t)
def globe(f,rt,par):
 t=q(f,6222,6242);op=q(f,6241,6265);ear=q(f,6231,6242)
 top=q(f,6474,6499)
 x=mix(912 if rt else 329,934 if rt else 333,t)
 x=mix(x,924 if rt else 364,top)
 y=mix(300,172,t)+top*(190 if rt else 174)
 b=mix(300,545,t)+seq(f,6238,0,6242,5 if rt else 10,6247,0)+top*(-183 if rt else -199)
 look=(q(f,6432,6461)-q(f,6474,6496)) if rt else 0
 b-=55*look
 h=mix(178,43,t)+top*160+look*29
 bh=mix(172,46,t)+top*150+look*54
 with tr(x,0,0,1-top*.09,1):
  if t>0:
   oval(14,b+51*t,234,40,a(N,t*.24*(1-top)))
   oval(8,b+48*t,201,31,a(N,t*.5*(1-top)))
  if f<6265 and t:
   for u in (-1,1):
    with tr(0,0,0,u,1):
     p=[(mix(172,229,t),y+10),(mix(173,198,t),mix(y+7,b,.53)),(mix(173,188,t),b)]
     ln(p,N,6*t);ln(p,L if rt else H,3*t);bolt(*p[1],5*t)
  if top<.95:arm(f,rt,y+top*57,h,ear*(1-q(top,.4,.7)))
  with tr(par*.23,0):
   if op and top<1:
    with tr():
     crop(polygon([(231*cos(j*pi/80),y-h*sin(j*pi/80)) for j in range(81)]+[(-232,b),(232,b)]))
     wall(rt,y-h,b,f,False,op)
   rim(y,mix(177,231,t),h,rt,False)
  if op and top<.994:
   with tr(par*.21,b,0,1,op*(1-top)):
    with tr(0,-30-look*29):skyline(0,182,72 if rt else 179,rt)
  if t:
   with tr(0,0,0,t*.1+.9,1):
    footing(f,rt,b,bh,t*(1-top))
  if op and top<.994:

   if not rt:
    with tr(0,b,0,1,max(.003,1-top)):
     with tr(0,-545):
      with tr(0,0),pop(f,6252,6289,531):
       for sign in (-1,1):
        with tr(0,0,0,sign,1):
         poly([(77,337),(99,337),(132,516),(112,522)],inkblue,N,2)
         for j in range(2):line(81+13*j,344,115+13*j,514,oak,1.5)
         for j in range(10):bolt(89+j*3.4,348+16*j,2.6)
       draw('M-97 344 L98 344 L128 515 Q60 358 -101 453 Z',grad(0,344,0,469,B,teal,C),N,2)
       for i in range(16):line(-80+i*11,348,-79+i*11,361+12*cos(i/2),A,1.2)
      with tr(par,0),pop(f,6263,6292,523):window(f)
      with tr(par*.42,0),pop(f,6251,6275,530):kitchen(f);roof(f)
      with tr(-par*.45,0),pop(f,6242,6262,541):
       deck(-166,530,104,16);deck(-16,538,110,17);lever(f)
      with tr(-par*.58,0),pop(f,6266,6293,533):water(f,451)
      if 6412<=f<6448:
       i=q(f,6412,6448)
       arc(0,451,186,150-i*145,22,W,3,24)
   if rt and 6421<=f<=6473:
    with tr(-186,y+100+21*q(f,6421,6473),0,max(.001,q(f,6421,6438)-q(f,6464,6473)),.87):
     crop(polygon([(0,0),(16,28),(24,99),(10,180),(-5,178)]))
     with tr(12,95,0,-.41,.41),tr(0,-285):window(f)
   with tr(-par*.23,0):
    clip(-270,y,540,(b-y+62)*op);wall(rt,y,b,f,True,op)
   if top<.60:rim(b,200,bh,rt,True,22)
  if top:
   oval(0,y,228,h,None,N,10*top);oval(0,y,228,h,None,W,4*top)
   with tr():
    crop(ellipse(0,y,227,h))
    box(-234,y-h,468,h*2,a('#ede1ca' if rt else '#78aeb4',q(top,.04,.75)))
    if top>.58 and not rt:
     for j in range(3):arc(0,y,106+j*32,37+j*120,70,a(W,top),2,(106+j*32)*h/203)
  if top>.2:rim(y,231,h,rt,False)
  with tr(-par*.23,0):rim(y,mix(177,231,t),h,rt,True)
  for sign in [-1,1]:joint(sign*(232-par*.23*sign),y+46*(1-top),rt,ear*(1-.38*top))
def captions(f):
 words=[row['word'] for row in lyrics if int(row['display_in'])<=f<=int(row['display_last'])]
 if not words:return
 text=' '.join(words)
 if f<6400:
  pre=' '.join(words[:6]);accent=' '.join(words[6:]).upper()
  wid=16*len(pre)+(19*len(accent)+30 if accent else 0)
  with tr(640,43):
   for m,c in [(6,N),(3,G),(1,N)]:
    w=wid/2+37+m;h=22+m
    poly([(-w+11,-h),(w-11,-h),(w,-h+11),(w,h-11),(w-11,h),(-w+11,h),(-w,h-11),(-w,-h+11)],c)
   for i in [-1,1]:bolt(i*(wid/2+21),0,5)
   word(pre,-wid/2+8*len(pre),0,16*len(pre),22,W,'m')
   if accent:word(accent,wid/2-9.5*len(accent),0,19*len(accent),32,L,'i',space=13)
 elif f<=6503:
  box(46,47,26+len(text)*18,52,cream)
  word(text,58+9*len(text),73,len(text)*18,27,N,'m')
 else:cap(text,640,45,23,W,16*len(text))
def p8(f):
 if 6470<=f<=6545:cap('PRIOR // TRAPPED IN LO-O-OVE',248,680,16,W,378)
def paintworld(f):
 vi.background(6220)
 t=q(f,6222,6242)
 if t<1:vi.split_frame(6220,t)
 z=seq(f,6334,1,6368,1.61,6402,1.66,6429,1.36,6461,1.48,6474,1.48,6499,1)
 x=seq(f,6334,640,6363,410,6381,413,6403,409,6426,520,6461,841,6473,841,6499,640)
 y=seq(f,6334,360,6365,395,6400,372,6430,360,6461,379,6473,379,6499,360)
 par=(640-x)*.052
 with tr(640,360,0,z),tr(-x,-y):
  if f>=6223:
   for rt in [False,True]:globe(f,rt,par)
 if f<=6503:captions(f)
 if f<6500:p8(f)
 px=seq(f,6221,905,6242,924,6253,743,6281,618,6333,593,6359,497,6376,497,6384,493,6402,517,6434,576,6462,841,6477,880,6499,761,6510,602)
 py=seq(f,6221,416,6242,567,6253,504,6281,365,6333,391,6359,421,6376,311,6384,403,6402,382,6434,300,6462,305,6477,249,6499,303,6510,410)
 angle=seq(f,6221,1,6242,0,6261,-61,6320,-89,6362,-29,6377,-5,6397,-86,6434,-193,6466,-185,6499,-180,6510,-263)
 if f<6511:cursor(640+(px-x)*z,360+(py-y)*z,angle,seq(f,6221,1.57,6246,1.01,6499,.93))
def still(f):
 if f==6221:return np.asarray(I.open(AS.parent/'work/rgb/6220.png').convert('RGB'))
 return render(paintworld,f)
if __name__=='__main__':
 for n in sys.argv[1:]:I.fromarray(still(int(n))).save(n+'.png')




