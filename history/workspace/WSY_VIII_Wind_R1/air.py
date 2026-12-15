from garden import *
# From the key in memory 08 to the line on IX's desk.
def base(f):
 pic(stock8(),0,0,1280,720)
 daylight(f,.58*(1-q(f,8160,8252)))
 with group(.56*(1-q(f,7885,7943))):
  pic(arch(),0,0,1280,600)
 mote(f,12)
def hud(f,key,lab):
 frameskin(f,key,lab)
 box(145,709,209,3,mint)
 for i in range(6):box(867+i*8,701,4,3,mint if i%2 else wheat)
def search(f):
 u=q(f,7832,7845);close=q(f,7878,7906);alpha=1-q(f,7878,7892)
 # Horizontal paper form. The baseline survives once the type has been erased.
 half=320+282*close;hh=(1-close)*(42+22*(1-u))
 with tr(640,360):
  if hh>.3:
   box(-half,-hh,2*half,2*hh,a(milk,.7),inkb,2)
   for d in [-1,1]:
    with tr(d*half,0,0,d,1):
     box(0,-hh,12,2*hh,brass(0,0,15,0),sea2,1.4)
     if hh>13:
      for sg in [-1,1]:bolt(6,(hh-7)*sg,3)
     for j in range(-3,4):
      if abs(j*5)<hh-14:line(3,j*5,9,j*5,wood,1)
  if close>.78:line(-half,0,half,0,sea2,2)
 with group(alpha):
  # The end bracket has a measured 26 pixel bearing to the caret.
  with tr():
   clip(350,335,max(.01,233*q(f,7834,7845)),50)
   word('world. search',468.5,359,222,23,inkb,'m')
  with tr(605-209*(1-u),360,0,1+.36*(1-u)):
   word('(',0,0,9,27,inkb,'m')
  if u<.999:word(')',884-244*u,360,9,27,a(inkb,1-u),'m')
  if u>=.999 and (f-7845)%19<13:
   box(631,341,4,38,inkb)
 if 7835<=f<=7877:
  st=sung(f)
  p,bb=typepath(st,'m',0)
  with tr(326,289,0,.142):
   with tr(-bb.left(),0):path(p,sea2)
  line(324,301,365+194*q(f,7845,7866),301,gold,2)
 with group(1-q(f,7873,7893)):
  click=seq(f,7854,0,7858,6,7862,0)
  flip=q(f,7855,7863)
  with tr(640,178+click):
   box(-174,-24,348,54,a(dark,.31),None,1,25)
   box(-174,-27,348,54,grad(0,-27,0,30,milk,paper,'#d9b880'),inkb,2,27)
   box(-169,-22,338,44,None,wood,1,22)
   for x in [-149,149]:bolt(x,0,6)
   with tr(0,0,0,1,max(.05,abs(cos(pi*flip)))):
    track('MODE: TASK' if flip<.5 else 'MODE: CHAT [QUIET]',0,0,19,inkb if flip<.5 else sea2,'m',254)
 if f<7858:
  k=q(f,7832,7857)
  x=445+195*k;y=561-62*k-41*sin(pi*k)
  with tr(x,y,-16*sin(pi*k),1-k):
   box(-65,-55,130,128,sea2,N,3,16);box(-65,-55,130,121,mint,N,2.5,16)
   for i in range(-3,4):line(-3+i*16,62,1+i*16,57,sea,1)
   box(-62,-62,124,111,paper,N,2.6,13)
   box(-56,-56,112,98,None,wood,1.1,9)
   track('M',0,-7,56,inkb)
  for i in range(3):box(1000+i*12-210*k,275+i*17-58*k,6*(1-k),6*(1-k),clay if i<2 else gold)
 x=seq(f,7832,989,7857,756,7875,756,7906,201,7914,160)
 y=seq(f,7832,531,7845,238,7857,195,7874,201,7906,436,7914,403)
 cursor(x,y,seq(f,7832,-44,7858,-23,7877,-23,7913,40),.93,7857<=f<=7860)
def air(f):
 base(f)
 if f<7915:search(f)
 if f>7895:bench(f)
 corners(f)
 if f<7915:hud(f,'I','SEARCH')
 else:hud(f,'J','ORBIT')
 if f>=8256:
  with tr():
   clip(0,0,1280,674)
   pic(asset(8272),0,0,1280,720,q(f,8256,8271))
  with tr():
   clip(0,674,1280,46)
   pic(asset(8272))


@lru_cache(1)
def pressure():
 raw=sp.check_output(['ffmpeg','-v','error','-i',str(v/'91/song.mp3'),'-ar','44100','-ac','1','-f','f32le','-'])
 samples=np.frombuffer(raw,'<f4')[7896*1470:8273*1470].reshape(-1,1470)
 rms=np.sqrt((samples*samples).mean(1))
 return np.clip((np.convolve(rms,[.10,.20,.40,.20,.10],'same')-.08)/.31,0,1)
@lru_cache(1)
def dial():
 def engrave():
  with tr(325,325):
   for j in range(24):
    with tr(0,0,j*7.5):
     oval(0,0,247,104,None,a(wood,.39),.83)
   for r in (96,103,140,168,212,239,258,266,282,285,297,308):
    dot(0,0,r,None,wood if r==285 else a(wood,.6),1.05)
   tick(0,0,282,270,0,wood,1,5,16);tick(0,0,209,132,0,wood,1,11,11)
   for j in range(12):
    with tr(0,0,j*30):
     line(0,-300,0,-105,a(wood,.7),1)
     dot(0,-245,7,paper,wood,1.3);dot(0,-245,2,wood)
     arc(0,-245,11,180,180,wood)
     line(-5,-303,5,-294,wood,1)
     line(-5,-294,5,-303,wood,1)
 return layer(650,650,engrave)
@lru_cache(1)
def strip():
 def marks():
  with tr(0,84):
   for sign in [-1,1]:
    with tr(0,0,0,1,sign):
     box(0,17,1980,13,grad(0,17,0,30,'#f1e7ce','#fffbec','#e6c288'),brown,1)
     line(0,34,1980,34,wood,1)
     for i in range(392):
      x=i*5;big=i%10==0;h=21 if big else 12 if i%5==0 else 8 if i%2==0 else 4
      line(x,29,x,29-h,sea2,1.2 if big else .89)
   for i in range(40):
    x=i*50
    if i%5==0:
     dot(x,0,10,cream,sea2,1.5)
     poly([(x,-6),(x+5,0),(x,6),(x-5,0)],leaf,sea,1)
    else:dot(x,0,2.7,sea2)
    if i%2==0:
     line(x,30,x,38,sea2,1.5)
 return layer(1980,168,marks)
def carriage(f,x,vol):
 with tr(x,360):
  for s in [-1,1]:
   with tr(0,0,0,s,1):
    for c,w in [(N,15),(gold,11),(foil,7),(brown,1.4)]:
     ln([(90,62),(151,35),(151,2)],c,w)
    box(126,-22,51,43,brass(127,-21,52,27),sea2,2,4)
    with tr(151,0,((x-275)*3.3)*s):
     dot(0,0,20,cream,sea2,2)
     tick(0,0,20,14,0,wood,1.7,2,6)
     dot(0,0,12,wood,N,1.7)
     bolt(0,0,9)
  dot(6,8,112,a(wood,.21))
  dot(0,0,112,brass(-83,-78,139,160),sea2,3)
  dot(0,0,107,None,cream,2)
  dot(0,0,102,cream,dark,1.6)
  tick(0,0,101,132,-x*.57,sea,1.3,11,12)
  dot(0,0,90,sea2,N,1)
  dot(0,0,87,None,foil,2.3)
  dot(0,0,83,rad(-18,-12,127,milk,paper,'#edd7b3','#bdb686'),inkb,1.5)
  with tr():
   crop(circlepath(0,0,82))
   for i in range(-11,11):
    p=i*12+(776-x)*2.4%12
    line(p,23,p,34+(9 if i%5==0 else 0),sea,1.4)
   for y in (-55,23,51):line(-82,y,82,y,a(inkb,.75),1)
   poly([(0,38),(5,43),(0,48),(-5,43)],leaf)
   if f<8040:
    p=q(f,8022,8040)
    for j in range(4):
     pts=[]
     for i in range(65):
      u=i/64
      pts.append((-90+180*u,-8+sin(u*5+f*.07+j*.15)*12+6*sin(u*20-f*.2)+vol*.37*(j-1.5)*30*sin(pi*u)))
     ln(pts,a(leaf if j%2 else wood,1-p),1.4)
    if p>.01:star(0,-10,2+27*p,foil)
   elif f<8151:
    track('Ar',0,-37,21,leaf,'m')
    word('0.934%',0,-2,127,26,sea2,'m')
   else:
    dot(0,-9,6+11*vol,foil);star(0,-9,15+25*vol,milk)
  for ang in [45,135,225,315]:bolt(*pol(0,0,97,ang),6)
  arc(0,0,75,194,49,a(milk,.95),6)
  arc(0,0,78,18,50,a(wood,.3),3)
  star(-67,-36,6+vol*6,milk)
def bench(f):
 k=q(f,7896,7942);fade=1-q(f,8150,8210);scroll=q(f,7900,8040)
 x=seq(f,7896,149,7938,284,7982,555,8010,606,8040,781,8150,781,8179,981,8192,1090)
 y=360+162*q(f,8150,8270)
 vol=float(pressure()[f-7896])
 if f<8210:
  with group(.355*k*fade):
   with tr(487+243*scroll,360,(f-7896)*.12):
    pic(dial(),-325,-325,650,650)
   for s in [1,-1]:
    with tr(640,360,0,s,1):
     for r in [116,125,161,178]:
      arc(473,0,r,97,166,wood,1)
     for j in [-1,1]:
      for h in [205,211]:
       line(257,h*j,487,h*j,wood)
      for m in range(26):
       xx=273+8*m;line(xx,205*j,xx,(195 if m%5==0 else 200)*j,wood)
      dot(481,208*j,12,paper,wood,1);dot(481,208*j,3,wood)
  if f<8151:
   with group(k):
    for j in range(3):windline(f,54,288+9*j,1150,111,1.1,wood if j==0 else milk)
  if f>=7906:line(0,y,1280,y,inkb,2.2)
  with group(q(f,7897,7931)*fade):
   with tr():
    clip(49,y-80,1182,160)
    dx=-570+351*scroll
    pic(strip(),dx,y-84,1980,168)
    for i in range(20):
     px=dx+i*100
     if 75<px<1206 and (f>8170 or abs(px-x)>135 or f<7916):
      track('%03d'%(120+10*i),px,y+51,11,inkb)
    for i,s in enumerate(('He','Ne','O','N','','Kr','Xe','Ne')):
     px=dx+250*i
     if not s or not 75<px<1206 or (7916<=f<=8170 and abs(px-x)<133) or (8040<=f<=8150 and px<617):continue
     if i in [2,3]:
      track(s,px-4,y-55,15,sea);track('2',px+7,y-51,9,sea)
     else:track(s,px,y-55,15,sea)
     line(px-16,y-42,px+16,y-42,inkb)
  if f<8151:
   with group(q(f,7915,7921)):
    with tr(124,123,seq(f,7915,0,7921,45,7925,45,7932,90,7936,90,7948,0)):
     ln([(-10,-10),(9,0),(-10,10)],sea2,4.6)
  if 8150<f<8192:desk(f,y)
  if 7915<=f<8192:
   s=q(f,7914,7938)*(1-q(f,8150,8192))
   with tr(x,y,0,s):
    with tr(-x,-360):carriage(f,x,vol)
  if f>=7915 and f<=8039:
   cx=seq(f,7915,160,7944,328,7982,612,8003,522,8039,246)
   cy=seq(f,7915,403,7944,488,7982,502,8003,535,8039,552)
   cursor(cx,cy,seq(f,7915,40,7944,-19,7982,-21,8039,51),.92)
  if 7960<=f<=8020:
   label(640,599,444,47,sea2);track('PRIOR // ISOLATION (0016)',640,599,20,milk,'m',382)
  if 8040<=f<=8150:spectral(f,vol)
 if f>=8192:desk(f,y)


def spectral(f,pulse):
 u=q(f,8039,8055)*(1-q(f,8138,8151))
 if u>.002:
  with tr(188,242):
   clip(-10,-35,424*u,130)
   box(2,4,404,84,a(brown,.24))
   box(0,0,404,84,brass(0,0,396,6),sea2,2)
   box(6,6,392,72,milk,sea2,1.3)
   for i in range(128):
    xx=11+i*3
    if i%2==0:line(xx,10,xx,15+5*(i%10==0),inkb,1)
    line(xx,70,xx,74,inkb,1)
   for j,d in enumerate([.039,.088,.109,.174,.223,.341,.422,.486,.506,.534,.584,.67,.742,.755,.812,.904,.946]):
    px=11+382*d
    h=8+(.5+.5*sin(j*11.26))*(25+11*pulse)
    c0=[leaf,sea2,gold,clay][j%4];line(px,68-h,px,68,c0,2+j%2)
    if j%4==0:line(px+4,71-h,px+4,68,c0,1.3)
   track('700 nm',49,-17,14,inkb);track('850 nm',355,-17,14,inkb)
   pos=13+377*(f-8040)/111
   line(pos,2,pos,82,sea,2)
   poly([(pos,12),(pos-5,1),(pos+5,1)],sea)
   for xx in (3.2,400.8):
    for yy in (3.2,80.8):bolt(xx,yy,2.3)
 label(640,536,689,57,sea2)
 track('ATMOS_RATIO: 0.934% // CHAMBER: Ar-18',640,536,22,milk,'m',633)
 with group(1-q(f,8135,8151)):
  cursor(246+29*u,552-9*u,51-3*u,.92)
def desk(f,y):
 # The last trace of the crossbar settles onto the registered edge of the IX plate.
 h=105*q(f,8191,8260)
 d=q(f,8150,8200)
 with group(d):
  line(0,y,1280,y,inkb,4)
  if h>1:
   for s,cx in [(1,210),(-1,1070)]:
    with tr(cx,y,0,s,1):
     box(-7,2,14,h,grad(-7,0,7,0,'#c3a080',paper,'#bf9470'),sea2,1.5)
     with tr():
      clip(-6,2,12,h)
      for j in range(6):
       ln([(-5+j*2+sin(v*.14+j)*1.2,v) for v in range(3,112,2)],a(wood,.72),.8)
     if h>=24:line(-7,23,7,23,sea,1.15);bolt(0,12,4.5)
     if h>=25:
      with group(q(h,25,46)*(1-q(f,8240,8269))):
       poly([(8,3),(57,3),(8,43)],brass(6,4,47,42),sea2,2)
       poly([(15,9),(39,9),(15,26)],paper,sea2,1.3)
       box(-17,1,34,21,brass(0,0,22,15),sea2,1.2,3);bolt(0,12,7)
  with group(1-q(f,8233,8267)):
   for j in range(8):
    line(0,y+j*.81,1280,y+j*.81,[wood,brown,cream,wheat,wood,cream,wood,cream][j],1.3)
   for xx in range(0,1280,143):
    ln([(xx+i,y+6+1.4*sin(i*.041+xx)) for i in range(0,128,3)],a(wood,.8),.8)

