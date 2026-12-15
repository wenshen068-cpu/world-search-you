from atelier import *
# Separate engraved plates, staggered planes about a vanishing point.
def clouds(x,y,size,col):
 with tr(x,y,0,size):
  shape=svg('M-165 3 Q-149 -15 -106 -12 Q-91 -41 -54 -34 C-35 -79 34 -76 43 -29 Q78 -44 108 -15 Q166 -12 184 3 Z')
  path(shape,col,a(wood,.46),1.1)
  with tr():
   crop(shape)
   for j in range(10):line(-155,-1-j*3,122-8*j,-1-j*3,a(gold,.47),.7)
   for k in range(4):arc(0,-22,39-k*4,192,133,a(cream,.81),1.3)
  for j in range(3):line(-97+18*j,10+6*j,155-31*j,10+6*j,a(brown,.33),.92)
def mountains(i):
 ran=rng(789+i);base=296+53*i
 bg=[('#829d9e','#a3b5a6','#e7c8a4'),('#406375','#648486','#caa590'),('#36415d','#356271','#91a89a')][i]
 for j in range(13):
  x=90+165*j+ran.uniform(-94,68);y=base+40*sin(j*1.5+i)+ran.uniform(-61,37)
  w=ran.randint(175,332)
  if 900<x<1190:y+=62
  pts=[(x-w,y+183),(x-w*.6,y+90),(x-w*.4,y+82),(x-26,y+18),(x,y),(x+15,y+16),(x+33,y+18),(x+w*.45,y+96),(x+w*.61,y+86),(x+w,y+247),(x+w,790),(x-w,790)]
  p=polygon(pts);path(p,grad(x,y,x,y+174,bg[1],bg[2]),bg[0],1.2)
  with tr():
   crop(p)
   shade=polygon([(x-7,y-12),(x+15,y+49),(x-25,y+84),(x+33,y+180),(x+w,y+277),(x+w,y-60)])
   path(shade,a(bg[0],.76));path(bez(x,y,x-40,y+83,x-66,y+60,x-149,y+129),None,a(cream,.6),1.7)
   for k in range(22):
    x1=x-9*k;line(x1,y+9*k,x1-60,y+9*k+89,a(bg[0],.51),.9)
    line(x+5*k,y+k*4,x+5*k+49,y+k*4+103,a(bg[2],.36),.95)
   if i==0:poly([(x-98,y+53),(x,y-6),(x+62,y+48),(x+21,y+31),(x+14,y+49),(x,y+19),(x-27,y+56),(x-23,y+29)],a(cream,.89))
def hhouse(x,y,s,seed):
 r=rng(seed)
 with tr(x,y,0,s):
  tile=r.choice(['#b75741','#a05241','#3c586c','#366778','#db8150','#524863'])
  wall=r.choice(['#ffe1ac','#e9bc93','#f1d8ac','#ffeac9','#fab984'])
  box(-37,-74,83,147,wall,dark,1.65)
  box(12,-74,34,145,a(wood,.28),dark,1.2)
  box(23,-102,10,36,cream,dark,1.8);box(21,-104,14,5,tile,dark,1.4)
  poly([(-43,-67),(-13,-112),(20,-112),(53,-66)],tile,dark,2)
  for j in range(8):
   yj=-107+5.4*j;line(-11+j*3.6,yj,22+j*3.5,yj,a(cream,.66),.95)
   for i0 in (1,2,3):line(-12+j*3.6+i0*8,yj,-9+j*3.6+i0*8,yj+4,a(dark,.6),.8)
  poly([(-37,-64),(-13,-109),(12,-64)],wall,dark,1.5)
  ln([(-45,-65),(-13,-113),(18,-65),(52,-65)],dark,5)
  ln([(-45,-66),(-13,-114),(18,-66),(52,-66)],peach,2.7)
  dot(-13,-78,5,dark);dot(-13,-78,3.4,gold)
  box(-37,-66,83,5,a(dark,.37))
  for j in range(3):
   for i0 in (-29,-6,22):
    dx=i0;yy=-53+j*37
    box(dx,yy,10,19,sea,dark,1.3,2);box(dx+2,yy+3,3,14,foil if (seed+j+i0)%5==0 else mint)
    line(dx-3,yy+20,dx+13,yy+20,wood,1.6);line(dx,yy+8,dx+10,yy+8,wood,1)
  for i0 in range(7):line(16+4*i0,20,15+4*i0,40,a(brown,.65),.75)
def cedar(x,y,s,co):
 with tr(x,y,0,s):
  line(0,-60,0,14,wood,4)
  p=svg('M0 -126 Q-17 -75 -13 -30 Q-10 7 0 0 Q24 0 10 -61 Z')
  path(p,co,dark,1.2)
  for i in range(13):
   k=i*7;line(-min(11,i+2),-103+k,1,-95+k,a(wheat,.8),1)
def village(z):
 r=rng(207+z);y=378+72*z
 for i in range(37):
  x=i*56+r.random()*16
  if 980<x<1200 and z<2:continue
  if i%3!=0:cedar(x+17,y+38*sin(x*.01)+24,r.uniform(.34,1.01),r.choice([leaf,sea,sea2]))
  hhouse(x,y+24*sin(x*.01+z)+r.uniform(-20,25),.52+.21*z+r.random()*.40,i+z*9)
def cupola(x,y,s):
 with tr(x,y,0,s):
  box(-36,-99,72,155,'#f6d5a5',dark,2);box(9,-99,27,155,a(wood,.4))
  line(0,-229,0,-160,brown,3);star(0,-229,13)
  draw('M-44 -92 C-48 -163 -15 -149 0 -198 C14 -149 48 -153 44 -92 Z',grad(-38,0,43,0,sea,'#558b81',mint,leaf,sea2),dark,2.4)
  for i in range(-3,4):path(bez(i*12,-94,i*13,-154,i*5,-144,0,-190),None,foil,1)
  for i in (-27,-9,9,27):
   box(i-5,-83,10,32,sea,dark,1.4,5);line(i,-79,i,-53,wheat,1)
  for yy in [-97,-46]:box(-46,yy,92,9,brass(-40,yy,84,0),dark,1.6,2)
  dot(0,-10,22,cream,dark,2);tick(0,-10,20,24,0,wood,1.2,2,6);ln([(-10,-5),(0,-10),(7,-21)],dark,2)
def mill(x,y,s,f):
 with tr(x,y,0,s):
  poly([(-24,-38),(24,-38),(45,115),(-46,115)],grad(-44,0,39,0,'#dd986e',cream,'#eac898',wheat,'#ad6354'),dark,1.9)
  poly([(-34,-36),(0,-80),(34,-36)],clay,dark,2)
  line(0,-90,0,-76,brown,2);star(0,-92,7)
  for j in range(2):
   box(-8,27+j*49,16,27,sea2,brown,2,6)
   line(-5,34+j*49,-5,52+j*49,peach,2)
  for j in range(4):
   with tr(0,-17,j*90+(f-7000)*.66):
    box(-3,-99,6,101,wood,dark,1.4)
    poly([(-3,-97),(-26,-104),(-15,-38),(-3,-27)],cream,dark,1.4)
    for i in range(7):line(-24+1.42*i,-96+9*i,-4,-91+i*9,gold,1.3)
    line(-14,-99,-9,-34,wood,.9)
  dot(0,-17,12,brass(-8,-25,22,19),dark,2);bolt(0,-17,6)
def hillBase():
 for j in range(3):
  y=421+j*62
  for t in range(3):
   x0=t*701-140
   p=bez(x0,y+170,x0+349,y-165,x0+582,y+87,x0+951,y+9)
   p.lineTo(x0+951,980);p.lineTo(x0,980);p.close()
   path(p,[fern,'#426871',sea2][j],dark,1.65)
   with tr():
    crop(p);hatch(x0,y-83,960,349,7,a(wheat,.48),.78)
@lru_cache(9)
def panorama(z):
 def art():
  if z<2:mountains(z);return
  if z==2:village(0);cupola(747,370,.7);cupola(1344,350,.49);return
  if z==3:village(1);return
  if z==4:hillBase()
  if z==5:
   for j in range(13):
    x=93+j*147+26*sin(j*51);y=526+32*cos(j)
    if abs(x-1050)>134:cedar(x,y,.91+(j%3)*.18,sea2)
 def work():
  with tr(0,-88):art()
 return layer(2010,655,work,1.4)
@lru_cache(1)
def sunplate():
 def art():
  with tr(390,390):
   for i in range(152):
    ang=i*360/152
    line(*pol(0,0,61,ang),*pol(0,0,138+(i*33)%229,ang),a(cream,.42 if i%2 else .71),.9)
   for j in (65,69,86,121):dot(0,0,j,None,a(milk,.78),1)
   dot(0,0,60,grad(0,-48,0,62,'#ffffeb','#fff8cb','#ffed9a'),cream,1.5)
   for k in range(14):
    y=4*k;size=sqrt(3600-y*y);line(-size,y,size,y,a(foil,.58),.9)
 return layer(780,780,art)
def bird(x,y,s,f):
 with tr(x,y,12*sin(f*.026),s):
  h=9+sin(f*.20)*12
  poly([(-24,-h),(-5,-4),(0,0),(19,-h*.85),(9,3),(4,3),(-9,9)],cream,sea2,1.4)
  poly([(-5,-3),(1,1),(-9,8)],gold);line(2,1,15,-h*.72,brown,.9)
def skyplane(f,fly=0):
 y=207+123*fly
 box(0,0,1280,720,grad(0,-10,0,479+fly*213,'#5ca6b1','#afd6c5','#ffe2a5','#f8b476',peach))
 pic(sunplate(),812-390-192*fly,y-390,780)
 for j,(x,Y,w) in enumerate([(126,149,.87),(506,216,.55),(1042,198,.8),(781,299,.42),(315,254,.33),(1205,112,.5)]):
  clouds((x+((f-(7000 if f<7800 else 7790))*.29)-135*fly+187)%1690-187,Y+fly*(185+38*j)+sin(f*.02+j)*4,w*(1+fly*.6),a(cream,.84))
def landscape(f,flight=None):
 # Camera travels over successive paper planes on a cubic climb.
 t=0 if flight is None else flight
 fly=q(t,.12,.77);skyplane(f,fly)
 for z in range(6):
  if flight is None:
   k=1+.016*z*q(f,7080,7250)+.04*q(f,7290,7400)
   x=651-997*k+sin((f-7013)/152+z*.02)*z*5;y=345-345*k
  else:
   d=[.85,1.0,1.4,1.72,2.0,2.6][z]
   travel=min(1,t*d)
   k=1+.085*(z/5)+travel*travel*(.9+.27*z)
   x=651-997*k+travel*(80+27*z)*(-1 if z<4 else 1)
   y=342-342*k+travel**2*770+25*travel
  if y+k*(210+z*28)>770:continue
  with tr(x,y,0,k):
   pic(panorama(z),0,88,2010,655)
   if z==2:mill(1126,337,.84,f)
   if z==3:mill(1482,379,.59,f+43)
  if z==2:box(0,0,1280,720,a(cream,.145))
 for i in range(5):
  t2=((f-7013 if flight==None else f-7850)*.0029+.047*i-.27)%1.31
  if 0<=t2<=1.12:bird(1400-1400*t2,207+sin(6*t2)*19+i*11+36*sin(i*68)+83*fly,(.32+i*.044)*(1+fly*.43),f+11*i)

