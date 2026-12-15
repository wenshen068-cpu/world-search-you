from act4 import *
@cache(None)
def obj(k):return sprite(h.card(k))
def railset(f):
 v=seq(f,4137,0,4156,1.02,4160,1)
 phase=seq(f,4139,-1,4156,2,4162,2,4180,6,4188,6,4204,8,4217,8,4223,10)
 s=seq(f,4123,0,4137,1,4142,1)
 if f<4141:
  rig(f,1,.86)
  gauge(469,174,31.8,.91)
  portrait(4112,290,144,429)
  foilbar(240,567,541,23)
  for xx in (251,764):nail(xx,577,15)
  if s<.65:
   for u in [-1,1]:
    for k in [-1,1]:
     with tr(514,346,0,u,k):
      ln([(151,187),(206,187),(206,131)],ivory,4)
   with tr(978,237-380*q(f,4120,4131),-2):
    plate(-207,-50,414,100,N);word('MATCH: NONE',0,0,348,45,ivory,'m')
  if s>.01: proofcard(-1,514,336,-0+1.16*s,-3*s)
 elif f<4226:
  rig(f,1,.86)
 if f>=4141:
  for k in [0,2,1]:
   if k!=1 and v<.04:continue
   x=514+(50+(k-1)*358)*v
   w=401+52*v if k==1 else 222
   plate(x-w/2,41,w,535,oil if k==1 else ind)
   with tr(x,306):
    clip(-w/2+15,-248,w-30,501)
    for side in [-1,1]:
     for t in range(-283,275,19):box(side*(w/2-21)-4,t+(-phase*353)%19,9,11,ivory)
    if k==1:
     for m in range(max(-1,round(phase)-1),round(phase)+2):
      proofcard(m,0,(m-phase)*353,.95,1.7*sin(m*4))
    else:
     off=phase*1.17+.4*k
     for t in range(round(off)-2,round(off)+3):
      with tr(0,(t-off)*157,4*sin(t+k)):pic(obj((t+k*3)%9),-84,-56,168)
  for yy in [66,539]:
   foilbar(80,yy,976,14)
   for xx in [100,1044]:wheel(xx,yy+8,31,phase*86)
  for n in range(3):
   t=q(f,4169+10*n,4183+10*n)
   if t>0:ribbon([(1037,178+139*n),(1037+77*t,178+139*n+sin(f*.6)*10),(1037+109*t,178+139*n+(123-n*35)*t),(1037+195*t,317*t+(178+139*n)*(1-t))],21)
  for n in range(4):
   t=q(f,4196+4*n,4215+4*n)
   if t>0:proofcard([0,3,9,10][n],950+n*61*t,488-(n*60)*t,.32*t,-26+17*n*t)
 if f>=4141:lock()
 if f<=4150:
  title("I'm searching" if f>=4127 else "I'm" if f>=4116 else '',640,647,741,52)
 u=q(f,4138,4156)
 count=min(9,sum(f>=t for t in h.starts))
 slug(993-174*u,436+187*u+6*sin(f*.76)*u,'RETRY' if f<4152 else 'RETRY  /  %02d'%count,303+36*u,94-20*u,oil if f<4152 else plum)
 cursor(seq(f,4113,410,4133,1064,4155,954),seq(f,4113,150,4133,441,4155,617)+5*sin(f*.76),-21,1.17,f%8<3)
def matrix(f):
 stop=min(4430,f);k0=q(f,4293,4357);dark=q(f,4352,4435)
 basepaper(f)
 box(0,0,1280,720,a(N,dark*.27))
 if f>=4305:plate(19,74,983,104+370*q(f,4305,4361)+74,ind)
 for k in range(40):
  x=101+(k%8)*127;y=140+107*(k//8)
  t=4241+5*k if k<8 else 4305+(k-8)*2
  grow=seq(stop,t,.001,t+7,1.09,t+11,1)
  if stop<t+5:
   box(x-53,y-44,106,88,None,a(umber,.32),1);cross(x,y,9,a(umber,.47))
  if grow>.02:
   with tr(x,y,0,grow):
    pic('m%d%d'%(k%4,(k+stop//3)%4),-60,-47,120)
    if k%4==2:proofcard((k//4+1)%12,0,6,.17)
 for k in range(5):
  yy=140+107*k
  if k and stop<4310+(k-1)*16:continue
  ribbon([(54,yy),(952,yy),(1112,357),(1290,357)],22)
  for p in range(10):
   x=57+((p*92+(stop-4247)*6)%888)
   box(x,yy-3,11,6,plum)
 if f<4324:
  for k in range(4):
   t=q(f,4252+k*8,4269+k*8)
   if t==0:continue
   v=1-q(f,4301+k*2,4316+k*2)
   if v<=0:continue
   y=145+(234+44*sin(k*2)+18*sin(f*.22+k))*t*v
   ribbon([(160+k*249,172),(205+k*237,155+(y-155)*.4),(206+k*238,y)],16)
   proofcard([1,4,6,9][k],203+k*239,y,.6*t*v,k*9-17+6*sin(f*.17+k))
 total=min(40,1+sum(stop>=(4241+5*k if k<8 else 4305+(k-8)*2) for k in range(1,40)))
 if f<4306:title('AGENTS     %02d   /   40'%total,459,65,611,34,plum,'c')
 else:
  plate(46,21,907,66,oil)
  tag('AGENTS  %02d      /      DIRECTIVE   NEVER STOP'%total,495,53,19,ivory)
 cursor(1068-46*k0,501+71*k0+6*sin(.45*stop),-21,1.1,stop%9<3)
 if f>=4310:
  for side in [-1,1]:
   pop=q(f,4429,4437)
   with tr(1166+170*(1-q(f,4310,4327)),354,side*16*pop,1,side):
    yy=23+79*pop
    rack(42,145,1,yy+18)
    for b0 in range(8):line(-5,yy+29+14*b0,51,yy+22+14*b0,N,5)
    plate(-48,yy,134,78,red);stripe(-36,yy+14,109,16,G);nail(21,yy+53,12)
  plate(152,600,749,73,oil)
  tag('REQ  %06d     /    MSG  %03d     /    %s'%(round(seq(stop,4310,412,4366,14890,4429,36411)),round(seq(stop,4310,48,4366,219,4429,487)),('AUDITOR' if stop>4383 else 'ENGINEER')),524,636,18,ivory)
 if f<4430:
  for k in range(12):
   v=q(f,4309+(11-k)*7,4347+(11-k)*7)
   if v>.01:proofcard(k,-153+(283+k*66)*v,361+86*sin(k*1.74)+12*sin(k+f*.23),.36+(.11 if k%3==0 else 0),-19+7*(k%6)+4*sin(.35*f+k))
  strength=q(f,4350,4430)
  for i in range(3):
   if f<4339+14*i:continue
   pts=[(689,306+i*61)]
   for t in range(10):
    pts.append((710+37*t+26*sin(t*4+i+f*.19)*strength,348+(-1)**(t+i)*(33+14*t+33*sin(t*1.8+i+f*.17))*strength+i*12))
   pts.extend([(1134,352),(1276,354)])
   ribbon(pts,23+3*i)
 else:
  t=f-4430
  box(0,0,1280,720,a(N,.70*q(t,0,15)))
  for i in range(11):
   ang=90+19*i
   p=[(1081,349)]
   u=1-exp(-t*.19)
   for k in range(1,6):
    xx,yy=pol(1081,349,(89+i%4*47)*k*(.4+.6*u),ang+(-1)**k*(26/k)+.53*t)
    p.append((xx,yy+min(1260,.37*t*t)*k*.33))
   if t<44:ribbon(p,24+i%4*5)
  if t<13:burst(1048,354,60,24+t*23,ivory,1.8)
  if t<15:
   for i in range(8):proofcard([11,2,4,10,7,6,0,8][i],124+i*133+12*t,368+223*sin(i*7)-18*t+.84*t*t,.39+i%3*.11,-54+i*23+4*t)
  y=seq(t,0,-127,4,55,13,365,16,309,21,329)
  with tr(638,y,-7+2*exp(-t*.12)*sin(t*1.3)):
   for yy in [-116,88]:stripe(-828,yy,1656,30,G)
   plate(-518,-94,1036,188,grad(0,-90,0,90,red,umber),4)
   word('ERR_429',-177,-5,576,116,ivory,'i')
   word('RATE  LIMIT',304,-23,262,55,ivory,'i');tag('LOCKED',301,35,22,ivory)
  if 11<t<55:
   for i in range(5):
    u=t-16
    proofcard([10,8,5,3,0][i],127+178*i+u*3,271+54*sin(i*7)+14*u+.39*u*u,.42,18*i-32+u*3)
  if t>9:
   yy=seq(t,10,-154,33,554,38,518,42,539,86,539,96,890)
   card(seq(t,10,1210,36,866),yy,seq(t,10,77,26,24,36,-14,42,-9),seq(t,10,.37,33,1.05),0,True)
   cursor(seq(t,42,1111,75,957),seq(t,42,630,75,583,87,574,94,640),-23,1.3)
 if 4247<=f<4521:lock()
def go(f):
 if f<4225:railset(f)
 elif f<4247:
  t=q(f,4225,4246);matrix(f)
  with tr(640-540*t,360-221*t,0,1-.91*t):
   with tr(-640,-360):
    clip(0,0,1280,720);railset(4224)
 elif f<4521:matrix(f)
 else:
  night(f);t=q(f,4521,4545)
  if t<.998:
   with tr(640,360,0,1-.95*t,1-.994*t):
    with tr(-640,-360):
     clip(0,0,1280,720);matrix(f)
  if f>=4536:
   with tr(640,360,0,max(.015,q(f,4535,4548))):
    dial(0,0,194,5,a(mint,.29))
    for side in [-1,1]:
     with tr(0,0,0,side,1):
      foilbar(65,-4,296,8);wheel(387,0,27,13)
    plate(-64,-70,128,140,N);line(0,-26,0,28,ivory,5)

