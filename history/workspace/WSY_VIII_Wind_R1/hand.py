from garden import *
routes=json.loads((SRC/'channel.json').read_text())
@lru_cache(1)
def brassdial():
 def plate():
  with tr(674,382):
   for i in range(20):
    with tr(0,0,i*9):
     oval(0,0,244,74,None,a(wood,.19),.85)
   for r,co in ((94,gold),(99,wood),(156,gold),(209,brown),(218,wood),(248,wood),(254,wood),(268,brown),(310,gold),(376,wood)):
    dot(0,0,r,None,a(co,.44),1.1)
   tick(0,0,249,300,0,a(wood,.53),1,5,19)
   for j in range(12):
    with tr(0,0,30*j):
     line(0,-268,0,-156,a(wood,.36),.8)
     dot(0,-260,5,cream,wood,1.2);dot(0,-260,1.8,gold)
   for s in [-1,1]:
    with tr(0,0,0,s,1):
     x,y=413,-11
     line(x-165,y,x+140,y,a(brown,.5))
     for r in (46,53,78,90,118):dot(x,y,r,None,a(wood,.33))
     for i in range(4):
      with tr(x,y,i*45):oval(0,0,116,16,None,a(wood,.47))
     tick(x,y,88,110,0,a(wood,.65),1,5,15)
     dot(x,y,9,paper,wood,1.3);star(x,y,15,foil)
 return layer(1280,720,plate)
def lightnet(f):
 for k in range(2):
  pts=[(75+90*i,386-10*i+87*sin(i*.72+f*.012+k*.49)) for i in range(14)]
  ln(pts,a(wood,.48),.8)
  for j,(x,y) in enumerate(pts):
   val=q(f,7591+abs(x-620)*.013,7597+abs(x-620)*.013)
   dot(x,y,4+8*val,cream,gold if val else wood,1)
   if k==0:star(x,y,4+14*val,foil)
 for j in range(22):
  x=672+18*j;y=617-x*.5;line(x,y,x+13,y-6.5,a(wood,.82),1.8)
  line(x,y,x+3,y+5,gold,1)
def heat(f):
 if f<=7532:return
 k=q(f,7532,7546);p=f-7535
 dot(687,578,14*k,foil,brown,2)
 for i,route in enumerate(routes):
  n=round(q(f,7536+i*2,7577+i*2)*127)
  if n<2:continue
  data=route[:n+1]
  if i==1 and f>=7585:data=data+[(620,220)]
  for col,w in [(wood,8.1),(gold,6.3),(foil,4.6),(cream,1.8)]:ln(data,col,w)
  for l,(x,y) in enumerate(data[::12]):
   dot(x,y,3.9,gold,brown,.78);dot(x,y,2.17,cream)
  for j in range(-1,2):
   b=(f*3+47*j+i*3)%129
   if b<n:dot(*route[b],2.8,milk)
  dot(*data[-1],5,foil,wood,1);dot(*data[-1],2.9,milk)
def lock(f):
 with tr(268,200,0,1.03):
  u=q(f,7530,7535)
  for col,w in [(dark,15),(gold,11),(cream,3)]:
   p=sk.Path();p.moveTo(-23,-11);p.lineTo(-23,-27-17*u);p.cubicTo(-23,-62-17*u,23,-62-17*u,23,-27-17*u);p.lineTo(23,-9-27*u);path(p,None,col,w)
  box(-41,-23,82,60,brass(-40,-22,73,18),dark,2.2,7)
  box(-36,-18,72,49,None,cream,1.3,5)
  dot(0,0,7,dark);poly([(0,-2),(-6,16),(6,16)],dark)
  label(0,61,211,33,sea2);track('DO_NOT_EVICT',0,61,14,cream)
  if 7530<=f<=7541:star(26,-32,30*sin(q(f,7530,7541)*pi),cream)
def golden(f):
 # Each of five physical petals turns into the axis of a finger.
 t=q(f,7423,7468);u=q(f,7446,7477);k=q(f,7454,7477)
 if f<7469:
  with group(1-q(f,7422,7450)):
   room(7420);plant(7420,1);petal(567,553,44,63,0,.48)
 with group(q(f,7422,7453)):
  pic(brassdial(),0,0,1280,720)
  for j in range(3):
   arc(674,382,234,f*.57+j*120,63,gold,1.2)
   star(*pol(674,382,234,f*.57+j*120),7)
  lightnet(f)
 with group(k):
  # One source hand, textured, kept at its registered finger coordinates
  dx=-9*(1-q(f,7576,7592))
  with tr(dx,0):
   pic(asset(SRC/'palm.png'),449,170,460);heat(f)
 if f<7477:
  with group(1-k):
   for i,route in enumerate(routes):
    x,y=route[-1];z=i/4
    b=seq(f,7422,0,7441,.6,7465,1)
    sx=mix(653,687,b);sy=mix(551,529,b)
    d=hypot(x-sx,y-sy)
    ang=degrees(atan2(x-sx,sy-y))
    petal(sx,sy,mix(53,d,t),mix(48,ang,t)+14*sin(pi*t)*(i-2),i%2,.59-.33*t)
 with group(q(f,7442,7476)):
  for rr,co,w in [(241,N,30),(241,brass(518,529,246,90),26),(233,cream,2),(248,brown,2)]:arc(683,384,rr,59,62,co,w)
  for j in range(61,120):line(*pol(683,384,245,j),*pol(683,384,235 if j%5==0 else 240,j),wood,1)
  for j in [60,76,104,120]:bolt(*pol(683,384,241,j),6)
  star(683,626,10)
 if 7472<f<7545:
  with group(q(f,7472,7490)*(1-q(f,7535,7545))):lock(f)
 if 7534<=f<7554:
  for i in range(9):
   z=q(f-i*.55,7534,7548)
   if 0<z<1:dot(268+420*z,204+369*z-74*sin(pi*z),6-i*.5,foil,brown,.85)
 if f>=7592:
  for jj in range(3):
   r=(1-(1-sat((f-7592-jj*2)/23))**2)*280
   if not r:continue
   u=1-q(r,165,279)
   dot(620,220,r,None,a('#e49b2e',u),1.65)
   tick(620,220,r,140,3*jj, a(gold,u),1.4,7,8)
  dot(620,220,62,rad(620,220,62,a('#fffbcc',.94),a(foil,.28),a(foil,0)))
  star(620,220,23+6*sin(f*.3),cream)
 xx=seq(f,7421,654,7447,431,7488,379,7517,261,7531,263,7575,577,7587,609,7592,620)
 yy=seq(f,7421,550,7448,471,7492,332,7517,189,7531,196,7574,164,7587,211,7592,220)
 angle=seq(f,7421,-52,7518,-33,7536,-60,7574,-139,7592,-142)
 cursor(xx,yy,angle,1.12,7529<=f<=7532)
def hand(f):
 pic(stock8(),0,0,1280,720);daylight(f,.77)
 if f<=7605:golden(f)
 else:profile(f)
 mote(f,14);corners(f)
 if f<7727:
  frameskin(f,'E' if f<=7522 else 'F' if f<=7626 else 'G','WARMTH' if f<=7626 else 'MEMORY')
  lyric(f)


def thread(f):
 # Five curves meet one filament, the filament lifts into the left lock.
 k=q(f,7605,7618);kk=q(f,7614,7630)
 for i,line0 in enumerate(routes):
  pts=[]
  for j,(x,y) in enumerate(line0):
   d=j/127
   xx=mix(x,620+34*sin(5*d),k)
   yy=mix(y,380-170*d,k)
   # Ahoge arc takes the end of the animated path
   u=d*2.22
   pts.append((mix(xx,557+48*cos(1.5+u),kk),mix(yy,213-50*sin(u),kk)))
  for co,w in [(N,10),(plum if f>=7612 else gold,7),(iris if f>=7612 else cream,3.5)]:ln(pts,co,w)
def tuftline(pen):
 # tapered right strand with separated traces of ink
 for j in range(6):
  cc=[dark,plum,iris,'#d298ff',plum,milk][j];h=[1,.86,.66,.40,.14,.065][j]
  curve=[];ed=[]
  for b in range(61):
   t=b/60
   x=539+85*t+10*sin(t*pi)
   y=95+33*t**3-pen*sin(t*2.4)-.97*sin(t*5)+3.2*exp(-((t-.91)*12)**2)
   w=7*sin(pi*t)**.7*h;vx=x+max(t-.58,0)*w
   curve.append((vx,y-w-j*.08));ed.append((2*x-vx,y+w-j*.08))
  poly(curve+ed[::-1],cc)
def girl(f):
 pic(asset(v/'96/body.png'),0,0,1024)
 with tr():
  clip(274,1,384,208)
  pic(asset(SRC/'crown.png'),270,0,450,216)
 # adjacent eyelid and lashes; eye sees the disturbed lock, blinks once
 blink=seq(f,7638,0,7651,0,7656,1,7660,1,7668,0)
 if blink>0:
  with tr():
   crop(svg('M395 218 Q404 209 421 212 L422 214 L431 212 L440 216 Q442 234 429 245 L402 245 Z'))
   box(393,208,52,41,'#ffe2c5')
   if blink<.99:
    with tr(415,236,0,1,1-blink):
     oval(0,-10,6.3,16,'#ffb534',N,1.6);oval(-1,-16,3,8,wood);dot(2,-17,2,milk)
   y=217+14*blink
   path(bez(396,y+5,406,y-4+15*blink,425,y-3+13*blink,438,y-1-3*blink),None,'#130927',4)
   line(428,y+2,437,y-6,'#180c24',2)
 tuftline(4.6*sin((f-7622)*.144)*(1-q(f,7691,7720)))
def profile(f):
 cover=q(f,7605,7619);unwind=q(f,7615,7630);zoom=q(f,7684,7725)
 with group(1-q(f,7607,7662)):pic(brassdial(),0,0,1280,720)
 if f<7618:
  with group(1-q(f,7605,7616)):lightnet(f)
 with group(q(f,7612,7630)*(1-zoom*.9)):pic(arch(),0,0,1280,600)
 if f<7620:
  # a turning paper disc closes on the start of the thread
  with tr():
   r=max(.001,584*(1-cover))
   crop(circlepath(620,220,r))
   pic(asset(SRC/'palm.png'),449,170,460);heat(7605)
  if r>4:
   dot(620,220,r,None,brown,7);dot(620,220,r,None,foil,4)
   dot(620,220,r+9,None,wood,1)
  with group(1-q(f,7605,7616)):
   dot(620,220,62,rad(620,220,62,a('#fffbcc',.94),a(foil,.28),a(foil,0)))
   star(620,220,23+6*sin(f*.3),cream)
 if f<7632:
  with group(1-q(f,7624,7632)):thread(f)
 scale=1.02+2*zoom
 ax=seq(f,7613,612,7632,561,7654,537,7679,551,7684,551,7725,432)
 ay=seq(f,7613,177,7631,196,7658,202,7684,190,7725,320)
 tilt=seq(f,7620,1,7650,0,7659,-3.6,7678,1.6,7693,0)
 # the head is rigid about the neck, separate fringes carry the breeze
 if f>7617:
  with tr():
   clip(0,48,1280,626)
   if f<7631:crop(circlepath(558,188,992*unwind))
   with tr(ax,ay,tilt,scale):
    with tr(-425,-70):girl(f)
 if 7635<=f<=7679:
  d=q(f,7635,7678);alpha=sin(pi*d)
  with group(alpha):
   for i in range(4):
    x=483-i*9-127*d
    path(bez(x,423+i*7,x-78,419-39*d,x-139,416+16*cos(5*d+i),x-210,354+9*i),None,a(wood,.62),1.2)
   petal(469-202*d,435-87*d,36,-79-d*179,0,.43)
 if f>=7641:
  shift=q(f,7662,7684);u=q(f,7641,7650)
  with tr():
   clip(90,124,1093,514)
   for sheet in range(2):
    offset=1050*sheet*shift;skew=45*sheet
    box(120+offset,125,1031,507,a(cream,(.115 if sheet==0 else .055)*u),a(wood,.33*u),1.5)
    h=sk.Path()
    for j in range(100):
     x0=offset+145+10*j;h.moveTo(x0,125);h.lineTo(x0-skew,630)
    path(h,None,a('#35284e',u*(.08-.045*shift)),2.5)
 if f>=7694:
  j=q(f,7694,7716)
  with tr(0,round((1-j)*149)):
   label(640,591,511,78,cream);track('DOUBLE-CHECK MEMORY',640,592,22,N,'m')
   for x in [440,840]:
    dot(x,591,23,brass(x-14,562,24,57),dark,1.7);dot(x,591,16,paper,dark,1.4);star(x,591,10,sea)
 x=seq(f,7606,620,7624,917,7657,155,7662,155,7686,1172,7699,1006,7726,933)
 y=seq(f,7606,220,7624,303,7657,147,7662,147,7686,555,7703,479,7726,418)
 cursor(x,y,seq(f,7606,-142,7624,-60,7658,-37,7686,67,7704,-26,7726,-55),1.16,7659<=f<=7665)

