from atelier import *
@lru_cache(8)
def relief(index):
 def plate():
  with tr(55,119):
   p=svg('M0 0 C-9 -16 -50 -40 -34 -80 Q-25 -107 0 -99 Q22 -111 34 -78 C49 -46 11 -18 0 0Z') if index!=2 else svg('M0 0 C-44 -12 -40 -70 0 -108 C38 -71 43 -24 0 0Z')
   colors=[('#49206e','#8d4aba','#dfa2fc','#8453b3'),('#62207e','#bc65d8','#fbe0f9','#b770df'),('#154347','#4a9883','#b3cf92','#337c70'),('#45246e','#733fb3','#d792ed','#9760d0')]
   path(p,grad(-6,-2,12,-97,*colors[index]),dark,2.2)
   with tr():
    crop(p)
    for k in range(-17,18):
     y=-105+abs(k)*.44
     path(bez(0,0,k*2.7,-42,k*2.5,-80,k*1.24,y),None,a(cream,.66) if k%3==0 else a(dark,.54),.7)
    path(bez(0,0,3,-22,-7,-62,0,-97),None,a(cream,.87),1.8)
    if index==2:
     for j in (-1,1):
      for i in range(6):path(bez(0,-14-i*12,j*20,-20-i*12,j*32,-36-i*12,43*j,-57-i*11),None,a(cream,.7),1)
    else:
     for i in range(34):dot(15*sin(i*7),-20-14*sin(i*3.1)-i*.42,1.2,a(cream,.66))
 return layer(110,128,plate,2)
def petal(x,y,r,ang,col,wide=.86):
 with tr(x,y,ang,r/100*wide,r/100):pic(relief(col),-55,-119,110,128)
def bloom(f,x,y,d,bend):
 # outer whorl first, inner tips and pollen lag behind
 with tr(x,y,bend):
  for j in range(14):
   final=(j*137.508+31)%360-180
   op=q(d,j*.014,.84+j*.012)
   angle=final*(.087+.913*op)+op*2.2*sin(f/9+j)
   w=(.52+op*.33)*(1-.16*(j>8))
   petal(0,0,(82-abs(final)*.132)*(1-op)+(112-(j%3)*7-27*(j>8))*op,angle,[0,3,0,1][j%4],w)
  k=q(d,.56,.93)
  if k>.001:
   with tr(0,0,0,k):
    dot(0,0,26,plum,N,1.5)
    for j in range(23):
     pt=pol(0,0,23+4*sin(j+f*.14),j*360/23)
     line(0,0,*pt,foil,1.2);dot(*pt,3.3,cream,wood,1.2)
    dot(0,0,15,grad(0,-16,0,17,cream,foil,'#d86525'),brown,1.6)
    for j in range(16):dot(*pol(0,0,sqrt(j)*3,j*137.5),1.25,brown)
@lru_cache(1)
def pot():
 def body():
  with tr(124,138):
   poly([(-91,-98),(91,-98),(64,-5),(56,0),(-56,0),(-64,-5)],grad(-96,0,100,-10,'#502941','#ae533d','#f4ae73','#ffa868','#a34c3b','#5d3343'),dark,2.6)
   for x in range(-87,88,4):line(x,-92,x*.697,-4,a(brown,.42),.8)
   for y,ww in [(-84,87),(-78,86),(-67,83),(-30,72),(-24,71),(-14,66),(-8,64)]:
    line(-ww,y,ww,y+1,wood,2)
    line(-ww,y-2,ww,y-1,a(cream,.72),1.1)
   for i in range(-3,4):
    with tr(20*i,-49,0,1-.12*abs(i),1):
     poly([(0,-16),(9,0),(0,16),(-9,0)],sea,dark,1.4);poly([(0,-8),(4,0),(0,8),(-4,0)],foil)
   box(-99,-114,198,24,grad(-100,0,98,0,wood,'#d47343','#ffc496','#bd5f45',wood),dark,2.2,3)
   line(-96,-110,96,-110,cream,1.25);line(-97,-96,97,-96,brown,1.2)
   for j in range(-96,97,5):line(j,-94,j,-91,brown,.9)
   box(-64,-7,128,8,grad(-63,0,63,0,wood,peach,wood),N,2,2)
 return layer(250,160,body,2)
def plant(f,opx=0):
 growth=q(f,7013,7040);s=growth*(1+.023*sin(q(f,7025,7044)*pi))
 if s<=.001:return
 with tr(460,540,0,s):
  oval(-21,-1,127,10,a(dark,.24));oval(-3,-1,86,6,brown)
  base=seq(f,7014,0,7055,1,7071,.98,7130,1);hy=103+165*base-18*opx
  dr=12*sin((f-7041)*.082)*q(f,7050,7086)+seq(f,7013,0,7081,17,7116,0,7146,-31,7171,16,7210,3,7300,8)
  stem=bez(0,-105,-43,-144,40,-hy+55,dr,-hy)
  for shade,k in [(dark,11),(leaf,7),(mint,2)]:path(stem,None,shade,k)
  if base>.016:
   petal(-10,-139,102*base,-72+dr*.4,2,.73);petal(5,-174,91*base,49+dr*.22,2,.77)
   petal(12,-211,64*base,-55+dr*.26,2,.72)
   with tr(dr,-hy,0,base):bloom(f,0,0,opx,dr*.36)
  pic(pot(),-124,-138,250,160)


@lru_cache(2)
def stock8():
 def drawPlate():
  box(0,0,1280,720,rad(594,305,807,'#fffaf0','#f9efda','#ebd3ae','#cca88a'))
  for x in range(0,1280,20):line(x,0,x,720,a(wood,.113 if x%100==0 else .062),.68)
  for y in range(0,720,20):line(0,y,1280,y,a(wood,.113 if y%100==0 else .062),.68)
  for sign in (-1,1):
   with tr(640,360,0,sign,1):
    box(585,-340,55,680,a(wood,.04))
    for x in (583,589,601):
     line(x,-315,x,314,a(wood,.34),1)
    for h in [-1,1]:
     with tr(0,0,0,1,h):
      ln([(418,300),(551,300),(587,264)],gold,1);ln([(428,292),(552,292),(582,262)],brown,1)
      for j in range(7):line(462+j*12,293,465+j*12,299,a(brown,.45),.8)
      star(574,288,13)
 return layer(1280,720,drawPlate,1.25)
def daylight(f,strength=1):
 # diagonal edges thrown by the paper window, pivot moves as the lock opens
 off=43*sin((f-7001)*.021)+114*q(f,7040,7137)
 with group(strength):
  for x,w,alp in [(-290,570,.13),(288,12,.12),(530,63,.118),(607,9,.095),(1123,455,.12)]:
   poly([(x+off,0),(x+w+off,0),(x+w+off-446,720),(x+off-446,720)],a('#824f60',alp))
  for x,w in [(251,153),(586,330),(990,83)]:
   poly([(x+off,0),(x+w+off,0),(x+w+off-446,720),(x+off-446,720)],a('#fff2ac',.19))
  for i in range(5):line(524+off-i*4,0,78+off-i*4,720,a(milk,.9),2)
@lru_cache(2)
def arch():
 def art():
  for r,col,w in [(430,a(wood,.43),1),(419,a(brown,.55),1.2),(414,a(wood,.47),1),(403,a(wood,.35),1),(388,a(gold,.46),1)]:
   arc(640,494,r,180,180,col,w)
  for j in range(141):
   ang=180+180*j/140
   line(*pol(640,494,416,ang),*pol(640,494,391 if j%10==0 else 401 if j%5==0 else 408,ang),a(wood,.66),1 if j%5 else 1.4)
  for i in range(9):
   x,y=pol(640,494,385,180+i*22.5);dot(x,y,4,None,a(wood,.68),1)
  for i in (0,1):
   xx=225+830*i
   for j in range(5):line(xx+4*j,451,xx+4*j,542,a(wood,.53),1)
  for l in [-1,1]:
   with tr(640,360,0,l,1):
    for j in range(3):line(397,-274+j*6,546,-274+j*6,a(wood,.64),1)
    for j in range(14):line(471+6*j,-274,471+6*j,-268 if j%5 else -262,a(wood,.67),1)
    for j in range(2):line(545+j*6,-274,545+j*6,145,a(wood,.62),1)
    arc(545,-266,62,90,90,wood,1);arc(545,-266,68,90,90,gold,1)
    star(514,-237,12,gold)
 return layer(1280,600,art)
def rail(x,t):
 with tr(x,0,0,t,1):
  box(-31,0,62,548,grad(-32,0,32,0,'#cba487',milk,'#ecd9b8',cream,'#c0956b'),brown,1.7)
  for i in [-27,-23,17,24,28]:line(i,0,i,540,brown,1)
  for j in range(11,535,8):line(-19,j,-14+int(j%40==3)*7,j,a(wood,.55),.91)
  for j in range(3):line(9+j*2,38,10+j*2,532,a(wood,.26),.76)
  for y in (141,486):
   box(-13,y-11,33,22,brass(-14,y,35,3),brown,1.4,3);bolt(3,y,6)
def latch(f):
 with tr(210,280):
  p=svg('M-15 -20 L-12 -35 Q-2 -41 0 -48 Q4 -40 13 -36 L15 -20 C31 -9 30 12 15 20 L12 39 L0 48 L-12 39 L-15 20 C-28 6 -28 -11 -15 -20 Z')
  path(p,grad(-18,0,23,4,sea2,'#8895a7',sea2),N,2)
  for y in [-33,34]:bolt(0,y,4)
  dot(0,0,21,brass(-20,0,40,20),dark,2);dot(0,0,15,sea,dark)
  with tr(0,0,seq(f,7030,0,7048,-95,7053,-86,7058,-90)):
   box(0,0,64,12,a(N,.4),None,1,5);box(-6,-7,70,14,brass(0,-7,1,14),N,2,6)
   box(48,-9,15,18,brass(47,0,13,1),N,1.6,4);bolt(0,0,6)
@lru_cache(1)
def sill():
 def art():
  box(-2,0,1284,95,grad(0,0,0,95,'#fff0cc','#f3dfbc','#c09061','#fff5d8','#c08343'),brown,2)
  for j in range(10):
   yy=3+4*j;ln([(x,yy+sin(j*.66+x*.026)+sin(j+x*.0071)) for x in range(0,1300,7)],a(wood,.26),.91)
  for j in [0,39,43,50,53,62,83,87,94]:line(0,j,1280,j,brown,1 if j not in (0,43,94) else 2.2)
  box(0,54,1280,28,grad(0,54,0,82,'#ba8566','#efd9ab','#fff1ca'),wood)
  for x in range(-2,1292,8):line(x,82,x+17,54,a(wood,.41),.7)
  for x in (210,1070):
   box(x-42,44,84,46,brass(x-40,44,77,4),dark,1.6,3)
   box(x-37,47,74,39,None,cream)
   for d in [-30,30]:bolt(x+d,66)
   star(x,66,16,cream)
  for t in (1,.89):oval(650,17,89*t,11*t,None,a(wood,.42 if t==1 else .24),1.5)
  for j in (4,106,170,195,330):
   u,w=pol(0,0,89,j);oval(650+u,17+w/7,3.7,1.9,cream,wood,.8)
 return layer(1280,98,art)
def gauze(f,right,grow=1):
 # Continuous weave, tension high at top, loose billow at the hem
 with tr(1280 if right else 0,0,0,-grow if right else grow,1):
  amp=q(f,7041,7094)*(1 if right else .6)
  seed=2.4 if right else -.5
  def pos(t,k):
   w=193 if right else 129
   return (w*(.94-.39*sin(2.7*t)+.17*t)*k-6+amp*t*(64+54*sin(.075*f-t*4+seed)+29*sin(.04*f-2*t+k*2)),44+t*(482-16*cos(k*pi*7)-35*k)+amp*t*t*(19*sin(f*.081-2*t+k*2.3)-35))
  folds=12
  for j in range(folds):
   k=j/folds;v0=(j+1)/folds
   ps0=[pos(i/28,k) for i in range(29)]+[pos(i/28,v0) for i in range(28,-1,-1)]
   poly(ps0,a([cream,'#e0aa79',milk,'#fff3c7'][j%4],[.93,.72,.93,.85][j%4]),a(wood,.28),.66)
   ln([pos(i/32,k) for i in range(33)],a(wood,.48),.83)
   ln([pos(i/32,k+.022) for i in range(33)],a(milk,.79),1.3)
  for k in [.91,.96,1]:
   ln([pos(i/36,k) for i in range(37)],gold if k!=1 else wood,1.42)
  for t in (.954,.966,.988,1):ln([pos(t,j/60) for j in range(61)],a(brown,.75) if t==1 else gold,1)
  for j in range(1,16,2):
   x,y=pos(1,j/16);line(x,y,x,y+8,gold);dot(x,y+9,2.8,foil,brown,.8)
def room(f):
 pic(stock8(),0,0,1280,720);pic(arch(),0,0,1280,600);u=q(f,7043,7103)
 with tr():
  clip(242,42,799,496)
  for i in [0,1]:
   s0=1-.94*u
   with tr(243 if not i else 1041,0,0,s0 if not i else -s0,1):
    box(0,33,399,508,a('#aec8ca',.165 if not i else .12),wood,2)
    box(388,0,11,540,grad(388,0,399,0,wheat,cream,peach),brown,1)
    for x in (0,10,29,86,93):line(x+67,540,x+381,28,a(milk,.64),4 if x<29 else 9)
    box(0,354,399,7,cream,wood,1)
 daylight(f)
 rail(210,1);rail(1070,1);latch(f)
 pic(sill(),0,540,1280,98)
 gauze(f,False);gauze(f,True)
 for j in (0,1):
  x=247+j*711
  for k in range(3):
   line(x+2*k,473,x+2*k,535,a(wood,.3),.9)
def petalFlight(f,start,x,y,X,Y,ang,sz=49,idx=1):
 t=q(f,start,start+34)
 if f<start:return
 h=7*sin(3*t*pi)
 with tr(mix(x,X,t)+h*3,mix(y,Y,t)-48*sin(pi*t),ang+430*t,1,.38+.59*abs(cos(2.3*pi*t))):
  petal(0,0,sz,0,idx,.59)


def divider(f,x):
 c0=seq(f,7318,2,7336,16,7348,8,7358,19)
 with tr(x,350):
  for side in (-1,1):
   with tr(134,side*19,-side*c0,1,side):
    poly([(41,-11),(395,-27),(417,-8),(406,22),(43,14)],a(dark,.28))
    poly([(0,-14),(395,-27),(417,-8),(406,16),(0,12)],brass(0,-15,3,29),dark,2)
    for i in range(77,394,7):line(i,-11,i,-5+5*(i%5==0),wood,1)
    poly([(313,-26),(403,-25),(403,96),(386,96),(379,10),(308,8)],brass(328,-30,69,66),dark,2)
  for rr,col in [(65,sea2),(59,brass(99,-38,85,81)),(50,cream)]:dot(137,0,rr,col,dark,2)
  tick(137,0,47,60,0,wood,1,5,9);line(137,0,*pol(137,0,33,220+c0*5),clay,3.4);bolt(137,0,7)
  box(8,-22,69,44,brass(0,-22,0,46),dark,2.2,3);box(0,-28,18,56,sea2,N,2,3)
  for i in range(6):line(3,i*8-21,15,i*8-21,foil,1.3)
def display(f):
 opx=seq(f,7194,0,7230,.21,7288,.782,7347,.834,7384,1)
 room(f)
 if 7110<=f<=7182:
  x=seq(f,7110,960,7139,487,7150,476,7179,1230)
  with tr(x,seq(f,7110,122,7146,183,7164,152),0,max(.01,seq(f,7110,0,7136,1,7155,1,7174,.04)),1):
   box(-105,-23,216,54,a(N,.21),None,1,5)
   box(-110,-27,220,54,grad(-90,0,110,0,paper,'#ebd1aa',cream),wood,1.6,4)
   for j in range(-96,96,6):line(j,23,j,19-(j%4==0)*5,brown,1)
   for x0 in (-98,98):bolt(x0,-9,4)
   track('MEASURE',0,-6,16,dark)
 plant(f,opx)
 if 7187<=f<=7267:
  u=q(f,7187,7208)*(1-q(f,7237,7265))
  if u>.02:
   with tr(1018-114*u,525-65*u,-6+6*u,.3+.7*u):
    label(0,0,207,48,sea);track('BLOOM_LOG',0,-2,20,cream)
 if f>=7318:
  x=seq(f,7318,1334,7339,743,7343,743,7348,768,7377,1341)
  if x<1294:divider(f,x)
 if f>=7265:
  for j in range(6):
   t=q(f,7266+17*j,7357+17*j)
   if t>0 and t<1:
    with group(min(t*12,(1-t)*9)):
     petal(480+814*t,248+83*sin(7*t+j)+87*j%241,26+9*(j%3),t*488+j*70,j%2,.3+.39*abs(cos(t*7)))
 if f>=7385:petalFlight(f,7385,525,293,656,553,33,65,1)
 petal(567,553,44,63,0,.48)
 mote(f,23)
 if f>7047:
  with group(.89*q(f,7047,7080)):
   windline(f,602+41*sin(f*.017),287,587,-105,.83,cream)
   windline(f,27+37*cos(f*.02),390,317,-99,.38,milk)
 if f<=7055:
  xx,yy=pol(210,280,56,seq(f,7030,0,7048,-95,7053,-86,7058,-90));k=q(f,7021,7031)
  xx=mix(163,xx,k);yy=mix(475,yy,k);theta=23+17*k;grip=7031<=f<=7048
 else:
  xx=seq(f,7055,210,7085,303,7118,814,7139,558,7149,555,7176,1113,7201,818,7216,757,7248,648,7318,648,7339,743,7343,743,7348,768,7375,1211,7402,715,7420,654)
  yy=seq(f,7055,224,7086,390,7117,192,7146,187,7176,169,7201,334,7216,423,7248,550,7318,550,7339,350,7376,350,7402,468,7420,550)
  theta=seq(f,7055,40,7081,41,7118,66,7149,-12,7176,71,7234,-31,7297,-42,7339,86,7376,87,7407,-52)
  grip=(7145<=f<=7154 or 7340<=f<=7347)
 cursor(xx,yy,theta,1.04,grip)
 key='A' if f<7113 else 'B' if f<7214 else 'C' if f<7318 else 'D'
 corners(f);frameskin(f,key,'BLOOM_LAB');lyric(f)
def garden(f):
 if f<=7021:
  pic(asset(7013))
  with group(q(f,7013,7021)):display(f)
 else:display(f)
if __name__=='__main__':
 for n in map(int,sys.argv[1:]):Image.fromarray(printFrame(n,garden,1.5)).save(out/f'g{n}.png')

