from plates import *
def soften(b,z,q):
 if q<=0:return
 if q<1:z=z.copy();z.putalpha(z.getchannel('A').point(lambda a:round(a*q)))
 put(b,z,0,0)
def layer():return I.new('RGBA',(1280,720))
@lru_cache(1)
def pane():
 z=layer();garden(z,3338);return z
def caliper(f):
 if f<7302:return 1281
 if f<=7317:return seq(tick(f,7302),7302,1349,7317,1292)
 if f<=7346:return round(1292-554*prog(f,7317,7338))
 return round(738+865*(f-7346)/24)
def vise(b,f):
 if 7295<=f<7302:
  x=seq(f,7295,1278,7301,1262);box(b,x,190,30,203,'#dcd5c9')
 if not 7302<=f<=7370:return
 x=caliper(f);u=prog(f,7317,7338);arm=round(56+238*u)
 gap=round(155-48*u);y=278-gap;v=278+gap
 for i,sign in [(y,1),(v,-1)]:
  j=i-12;w=arm+23
  box(b,x-arm+4,j+5,w,24,B);put(b,fx.metal(w,24,44),x-arm,j);box(b,x-arm,j,w,24,None,N,2)
  for k in range(4,w-3,5):
   h=11 if k%25==4 else 5
   ln(b,[x-arm+k,i+10*sign,x-arm+k,i+(10-h)*sign])
  poly(b,[(x-arm,j),(x-arm-16,i),(x-arm,i+12)],Q,N,2)
  ln(b,[x-arm+2,i-8,x+15,i-8],W)
  ln(b,[x-arm-8,i,x-arm-8,i+sign*8],N,3)
 height=v-y+60
 put(b,fx.metal(26,height,45),x,y-30);box(b,x,y-30,26,height,None,N,2)
 for j in range(y-21,v+25,5):ln(b,[x+4,j,x+(14 if j%25==(y-21)%25 else 8),j])
 for j in (y,v):
  box(b,x-8,j-17,42,34,N);put(b,silver(38,30),x-6,j-15);fx.rivet(b,x+11,j,9)
 box(b,x,306,25,32,N);ln(b,[x,310,x,334],Q,3)
 if 7321<=f<7355:
  box(b,x+39,y-17,162,36,N);tx(b,x+120,y+1,'LOCK_FRAME',21,W if (f//5)%2 else '#cbc5d4')
  ln(b,[x+24,y,x+40,y],N,2)
def pointer(f):
 if f<=7213:
  t=prog(f,7135,7150);return round(163-101*t),round(475+96*t),round(23-9*t)
 if f<7246:
  t=prog(f,7213,7238);u=prog(f,7238,7246)
  return round(62+651*t+77*u),round(571+20*t-171*u),round(14+67*t-139*u)
 if f<=7338:return 790,420,round(-58+83*prog(f,7301,7317))
 if f<=7370:
  t=prog(f,7338,7341);return round(790-52*t+865*min(14,max(0,f-7346))/24),round(420-98*t),round(25+65*t)
 t=prog(f,7370,7385);return round(1243-453*t),round(322+98*t),round(90-148*t)
def focus(b,f):
 if 7046<=f<7190:
  t=prog(f,7045,7060);u=prog(f,7060,7072)+.52*prog(f,7112,7135);q=prog(f,7160,7190)
  x=round(1222-620*t-40*u+690*q);y=round(80+82*t+38*u-148*q)
  w=round(198*(1-q));h=round(144*(1-q))
  if w>10:
   rectdash(b,x,y,w,h,F);corner(b,x,y,w,h,min(20,w//3),J)
   ruler(b,x,y-14,w,F)
   ln(b,[x+w/2-8,y+h/2,x+w/2+8,y+h/2],F);ln(b,[x+w/2,y+h/2-8,x+w/2,y+h/2+8],F)
   if f>=7113:box(b,1205,78,17,13,None,B,2)
 if 7191<=f<=7265:
  d=sum(max(0,1-abs(f-k)/6)**2 for k in [7201,7220,7234])
  x=round(1290-302*prog(f,7190,7199)+305*prog(f,7245,7265));y=round(594-16*d)
  panel(b,x,y,227,48);box(b,x+3,y+3,221,42,None,U,2);tx(b,x+113,y+25,'BLOOM_LOG',26)
  if f>=7220 and f<=7245:ln(b,[x-35*d,y+23,x,y+23],U,3)
 if 7214<=f<=7317:
  q=prog(f,7214,7222)-prog(f,7302,7317)
  if q:ln(b,[(1220-j,95-9*exp(-((j-((7317-f)*3)%206)/17)**2)) for j in range(1+round(208*q))],F,2)
def petal(b,x,y,a,r,c):
 def xy(t,v):
  w=sin(pi*t)**.72*(.19+.21*t);u=r*(v*w+.08*sin(t*pi))
  return x+r*t*cos(a)-u*sin(a),y+r*t*sin(a)+u*cos(a)
 ts=np.linspace(0,1,33)
 poly(b,[xy(t,1) for t in ts]+[xy(t,-1) for t in ts[::-1]],c,N,2)
 for n in range(-4,5):
  ln(b,[xy(t,n/5) for t in ts[1:31-abs(n)]],W if n==-3 else '#64368e' if n%2 else '#d893fc',1)
def free(b,f):
 k=tick(f,7386);q=prog(k,7386,7416)
 x=460+153*q+35*sin(2*pi*q);y=278+147*q
 a=.8+q*5.71
 t=prog(f,7415,7420);z=layer();petal(z,x,y,a,88+50*q,'#b588ed')
 soften(b,z,1-t)
 if t:ln(b,curve([(613,425),(657,434),(704,452),(751,457)]),U,2)
def plant(b,f):
 t=prog(tick(f,7013),7013,7045) if f<7045 else 1
 x=460+int(f in (7122,7123,7131,7132));y=457-round(176*t)-round(3*prog(f,7161,7190))
 if t:
  p=curve([(460,457),(460-12*t,457-53*t),(460+7*t,457-111*t),(x,y)])
  for w,c in [(9,N),(6,C),(2,G)]:ln(b,p,c,w)
  for i in [8,17,24]:
   leaf(b,*p[i],62*t,(-.57 if i==17 else -2.6),C,.19)
  k=tick(f,7213)
  u=.05*prog(f,7113,7187)+.65*prog(k,7245,7317)+.25*prog(f,7318,7338)+.05*prog(f,7374,7384)
  if not u:flower(b,x,y,0,max(5,round(69*t)))
  else:
   for i in range(10):
    if i==9 and f>=7386:continue
    a=-pi/2+(i-4.5)*(.054+.47*u)
    petal(b,x,y,a,(69+19*u)*(1-.085*(i%3)),['#6a3693','#b588ed','#874bc8','#b888ee','#985be3'][i%5])
   if u>.23:
    v=(u-.23)/.77
    for i in range(14):dot(b,*polar(x,y,18*v,i*360/14),round(3*v),H,N)
    dot(b,x,y,round(11*v),G,N,2)
    for i in range(6):dot(b,*polar(x,y,6*v,60*i),1,W)
 pottery(b)
 if f>=7386:free(b,f)
def bloom(b,f):
 put(b,pane(),0,0)
 if f>7013:
  z=layer();plant(z,f);soften(b,z,prog(f,7013,7019))
 focus(b,f);vise(b,f)
 arrow(b,*pointer(f))



