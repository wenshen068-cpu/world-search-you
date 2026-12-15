"""R3.1 / copperplate and celestial twins. Coordinates are global 1280x720."""
from press import *
import press
from PIL import Image
BRASS='#dfa146';PLUM='#7545ba'; PALE='#ffedc0'; STEEL='#7270a8'
def foil(x,y,u,v):
 return grad(x,y,u,v,'#8b4621','#efa23c','#fff2b5','#b66726','#ffcf63','#ffefab','#b9662f')
def keycap(x,y,scale=1):
 with tr(x,y,0,scale):
  box(-44,-39,88,86,foil(-44,0,45,0),N,4,10)
  box(-43,-38,86,76,grad(0,-39,0,38,'#704394',D,N),N,2,9)
  box(-38,-33,76,66,None,L,1.7,7)
  poly([(28,-17),(28,4),(23,8),(-14,8),(-14,15),(-31,3),(-14,-10),(-14,-2),(18,-2),(18,-17)],W)
  for i in range(8):line(-26+7*i,38,-26+7*i,41,N,1.1)
  star(32,26,5)
def gem(x,y,r,rot=0,col=G):
 # Four long and four engraved short points cut into the same brass blank.
 with tr(x,y,rot,r/70):
  points=[pol(0,0,70 if k%4==0 else 35 if k%2==0 else 13,-90+k*22.5) for k in range(16)]
  poly(points,foil(-60,-24,50,33),N,4.5)
  for k in range(0,16,2):
   poly([(0,0),points[k],points[(k+1)%16]],W if k%4==0 else L)
   poly([(0,0),points[k-1],points[k]],col)
  dot(0,0,9,N,G,2);dot(-1,-1,5,PALE)
def pin(x,y,r):
 dot(x,y,r+3,N);dot(x,y,r,foil(x-r,y-r,x+r,y+r),N,1)
 dot(x,y,.67*r,N);dot(x,y,.42*r,BRASS);dot(x-r*.16,y-r*.19,r*.18,W)
def rosette(x,y,r,f,alpha=1):
 with tr(x,y,.52*f,r/200):
  for k in range(2):
   pts=[]
   for i in range(721):
    t=i*pi/360
    rho=176+18*cos(36*t+k*1.3)
    pts.append((rho*cos(t+.055*sin(t*36)),rho*sin(t+.055*sin(t*36))))
   ln(pts,a(BRASS,.29*alpha),1.05)
  for d,clr in [(151,BRASS),(155,BRASS),(199,G),(202,BRASS)]:
   dot(0,0,d,None,a(clr,.4*alpha),1)
  tick(0,0,149,120,0,a(BRASS,.62*alpha),1.25,5,11)
def background(f):
 pic('board')
 t=1-.6*q(f,6192,6216)
 # Fine etched instrument arcs inside the old paper margins, with a clear path around the code.
 for sign in (-1,1):
  with tr(640,315,0,sign,1):
   for j in range(3):
    arc(0,0,548+22*j,211,139,a(BRASS,.62*t),1.1,258+11*j)
    arc(0,0,548+22*j,15,122,a(R,.36*t),1.25,237+9*j)
   for j in range(12):
    x=428+j*21
    line(x,-320,x+111,-114,a(U,.19*t),1)
    line(x,407,x+90,216,a(U,.21*t),1)
 for side in (-1,1):
  with tr(640,326,0,side,1):
   x=677-96*q(f,6094,6104)+49*q(f,6189,6218)
   rosette(x,-36,265,f-6094,.75*t)
   for i in range(10):
    arc(x,-36,312+i*3,87,184,a(U,.18*t),.87)
   for k in range(4):
    y=-256+k*144
    line(460,y,644,y-79,a(R,.32*t),1)
 if 6094<=f<=6103:
  for i in range(44):
   th=i*137.508
   dt=(f-6093)*.1
   x,y=pol(640,350,(545+106*cos(i*47)+433*dt),th)
   with tr(x,y,th+57*dt,1+.45*dt):
    poly([(-23,0),(11,-6),(24,2),(7,6)],a([D,U,G,A][i%4],1-dt))
 if f>=6095:
  for k in range(19):
   r=120+((k*379+f*.27)%560)
   x,y=pol(640,316,r,k*137.508)
   if 48<x<1232 and 45<y<586 and r>=345 and f<6208:
    star(x,y,4+k%4*2)
def display(f):
 # A shared moving baseline keeps an entire sung phrase visible once per word.
 cues=[(6098,'My'),(6104,'old'),(6111,'self'),(6124,"that’s"),(6137,'gone'),(6150,'since'),(6163,'you'),(6176,'have'),(6189,'left')]
 if f<6098 or f>6205:return
 words=[w for at,w in cues if f>=at]
 last=cues[len(words)-1][0]
 text=' '.join(words)
 def width(st):
  _,bb=typepath(st,'b',0);return 34*bb.width()/bb.height()
 w=min(1146,width(text));h=34
 rise=4*(1-q(f,last,last+3))
 with tr(640,640+rise):
  pts=[(-w/2-38,-30),(w/2+38,-30),(w/2+46,0),(w/2+38,30),(-w/2-38,30),(-w/2-46,0)]
  with tr(3,5):poly(pts,a(N,.38))
  poly(pts,N,N,1.5)
  line(-w/2-33,-27,w/2+33,-27,BRASS,1.15)
  line(-w/2-33,27,w/2+33,27,BRASS,1.15)
  for s in [-1,1]:star((w/2+25)*s,0,8,G)
  p=word(text,0,-1,w,h,W,'b')
  if len(words)>=1:
   span=width(words[-1])
   if len(words)>1:
    ff=face('b');ids=ff.textToGlyphs(text)
    span=w*sum(ff.getWidths(ids[-len(words[-1]):]))/sum(ff.getWidths(ids))
   with tr():
    clip(w/2-span-3,-30,span+7,60);path(p,L)
def lead(f):
 # Exact R2.2 outline on entry. Three frames to expose the rolled edge before the return.
 yy,sx,sy,px,py,rr,sc,down={
  6108:(529,.976,.87,1083,531,-43,1.31,False),
  6109:(539,.932,.71,1054,481,-35,1.32,False),
  6110:(548,.91,.455,1009,441,-23,1.37,False)
 }.get(f,(525,1,.96,1084,563.4,-47,1.36,True))
 if f>=6108:
  h=[126,100,74][f-6108];w=[949,981,1012][f-6108]
  box(640-w/2,yy-h/2,w,h,N,K,6,9)
  box(640-w/2+2,yy-h/2+2,w-4,h-4,None,foil(170,500,1108,577),3,8)
 with tr(640,yy,0,sx,sy):
  with tr(-640,-470):
   p=ink(S,640,470,896,106,'b')
   with tr(7,14):path(p,K,K,17)
   with tr(3,10):path(p,G,N,12);path(p,None,G,7)
   with tr(-3,5):path(p,U,N,8)
   path(p,grad(0,416,0,524,'#fffdf6',W,'#f3e4c7','#e2bf86'),N,5)
   path(p,None,'#fff3d6',1.1)
 cursor(px,py,rr,sc,down)
def code(f):
 if f>6136:return
 y=seq(f,6111,542,6113,522,6116,531,6119,529,6134,529,6136,534)
 with tr(640,y,0,1,seq(f,6111,.86,6113,1.06,6117,1)):
  box(-545,-52,1102,121,a(K,.46),None,1,15)
  box(-552,-57,1104,120,foil(-555,-6,548,44),K,5,14)
  box(-549,-57,1098,110,grad(0,-55,0,49,'#62527c','#302759',N),K,4,12)
  box(-541,-50,1082,96,None,G,1.9,9)
  box(-530,-40,943,78,N,'#8f6cb4',1.55,3)
  for dx in (-516,400):
   for dy in (-27,26):bolt(dx,dy,4.6)
  for dx in range(-502,414,13):line(dx,54,dx,58,N,1.4)
  text='return world.search(old_self);'
  p=word(text,-58,0,883,47,W,'c',W,.65)
  with tr():
   clip(-58-441.5+20*29.54,-36,8.1*29.54,70);path(p,L,L,.65)
  keycap(477,-2+seq(f,6111,6,6114,-4,6118,0),1.046)
  if f<6120:
   with tr():
    clip(-540,-50,1080,96)
    with tr(-677+167*(f-6111),0,26):
     box(-67,-116,97,244,a(L,.115));box(37,-116,14,244,a(W,.21))

# A single engraved sheet breaks at its vertical score. The dry stamp starts at the old trajectory.
OX,OY=640,267
FW,FH=446,172
TILT=-4.5
def global_pt(x,y):
 return (OX+x*cos(radians(TILT))-y*sin(radians(TILT)),OY+x*sin(radians(TILT))+y*cos(radians(TILT)))
TIP=global_pt(FW,-FH)
FOOT=global_pt(-FW,FH)
def point_route(pts,u):
 lengths=[hypot(c-x,d-y) for (x,y),(c,d) in zip(pts,pts[1:])]
 rem=sat(u)*sum(lengths);result=[pts[0]]
 for j,length in enumerate(lengths):
  if rem>=length:
   result.append(pts[j+1]);rem-=length
  else:
   result.append(tuple(mix(a,b,rem/length) for a,b in zip(pts[j],pts[j+1])));break
 return result
def cut_stroke(points,t,width,colors):
 p=point_route(points,t)
 for c,w in zip(colors,[width+8,width+3,width,width*.46]):ln(p,c,w)
 for i,(x,y) in enumerate(p[1:-1]):
  dot(x,y,width*.25,colors[-1])
 return p[-1]
def orbitfield(f):
 # The stock darkens behind a front expanding from the registration mark. It is not a full-screen exposure change.
 v=sat((f-6094)/13)
 if v==0:return
 with tr():
  if v<1:
   p=[]
   for i in range(120):
    x,y=pol(640,380,(640*sqrt(v)-38)*(1+.015*sin(17.51*i)),3*i)
    p.append((x,380+(y-380)*.704))
   crop(polygon(p))
  with tr(OX,OY,TILT):
   clip(-FW,-FH,2*FW,2*FH)
   box(-FW,-FH,2*FW,2*FH,grad(-FW,-FH,FW,FH,'#38235e','#211c45','#152238','#242544','#3d2549'))
   for i in range(33):
    line(-460,-173+i*11,460,-173+i*11,a(A,.1),.7)
   for i in range(45):line(-450+21*i,-180,-450+21*i,180,a(A,.125),.65)
   for h in (-1,1):
    with tr(h*223,0,0,1,1):
     disk(151,f,h,0,False)
   # The joining map contains only two active luminous marks. Other stars are deep in the paper.
   g=random.Random(1974)
   for i in range(273):
    x,y=g.uniform(-450,450),g.uniform(-172,172);s=g.random()
    dot(x,y,.39+s*.98,a(W,.24+.55*s))
    if i%27==0:
     line(x-5,y,x+5,y,H,1);line(x,y-5,x,y+5,H,1)
   with tr(0,0,-12):
    for k in range(4):oval(0,0,470+k*9,89+k*10,None,a('#af944d',.36),1.1)
   for y in [-150,150]:
    line(-424,y,424,y,a(BRASS,.53),1.1)
    for n in range(84):line(-415+n*10,y,-415+n*10,y-copysign(4+4*(n%5==0),y),a(G,.45),1)
def disk(r,f,side,live,front):
 # Multiple concentric turned rings, a guilloche and a bright twelve-hour crown.
 with tr(0,0,0,r/150):
  c=G if side>0 else H;edge=BRASS if side>0 else '#9780d0'
  t=(f-6111)*side
  dot(0,0,145,rad(-31,-45,203,*(['#674146','#38243f','#282039',N] if side>0 else ['#54447c','#342755','#242046',N])),a(edge,.7),2)
  with tr(0,0,t*.25):
   for m in range(48):
    an=m*7.5
    poly([(0,0),pol(0,0,133,an),pol(0,0,133,an+3)],a(c,.076))
  for rr,w in [(149,1.5),(142,4),(137,1.4),(125,1),(122,1),(101,.7),(91,.86),(72,.9)]:
   dot(0,0,rr,None,a(edge,.84 if front else .51),w)
  tick(0,0,135,120,t*.34,a(c,.83 if front else .53),1.25,5,11)
  for k in range(12):
   x,y=pol(0,0,115,k*30+t*.34)
   if k%3:dot(x,y,2.1,a(c,.7))
   else:
    with tr(x,y,k*30+t*.34):poly([(0,-4),(5,0),(0,4),(-8,0)],c)
  for j in range(2):
   points=[]
   for i in range(301):
    th=i*1.2
    points.append(pol(0,0,98+10*cos(radians(th*24)+j*pi/2),th+t*.26))
   ln(points,a(edge,.48),.94)
  if not front:
   for i in range(6):
    with tr(0,0,t*.19+i*30):oval(0,0,90,46,None,a(c,.27),1)
  elif live>.001:
   with tr(0,0,t*.38,live):
    for i in range(24):
     an=i*15
     x,y=pol(0,0,55,an)
     line(x,y,*pol(0,0,79 if i%2 else 88,an),c,1.42)
    dot(0,0,58,None,c,1.5)
    dot(0,0,51,D if side<0 else N,c,2)
    gem(0,0,86,side*(1-live)*50,c)
    for i in range(3):
     arc(0,0,83,i*120+t*1.6,41,W,2.3)
def marks(f):
 # Paths are resolved in plate coordinates. Both begin at precisely (640,380) in the fixed camera.
 u=q(f,6094,6104);v=q(f,6095,6108)
 if f<6095:return
 x0,y0=640,380
 phi=[(640,380),(578,321),(524,301),(481,310),(450,339),(453,364),(484,382),(526,375),(561,359),(608,369),(637,380)]
 gold=[(640,380),(680,411),(711,348),(740,305),(803,248),(887,205),(968,183),(1019,147),TIP]
 if f>=6151:
  # Both impressions pull back toward the register mark under the metal.
  u*=1-.97*q(f,6151,6157)
  v*=1-.98*q(f,6151,6157)
 for i,(path,t,cols,w) in enumerate([(phi,u,(N,'#a887f1','#7153a9','#dec9ff'),16),(gold,v,(N,'#ffb239','#bd631f','#ffedaa'),17)]):
  point=cut_stroke(path,t,w,cols)
  if i==1 and f>=6104:
   for a0,b0 in zip(path[2:],path[3:]):
    if b0[0]>point[0]:break
    line(a0[0],a0[1]+15,b0[0],b0[1]+15,a(G,.44),1.1)
  if t<.992:
   gem(*point,16+19*sin(pi*t),51*t,H if i==0 else G)
  elif i==1:
   rr=seq(f,6108,27,6111,52,6115,32,6125,25,6135,28,6155,18)
   gem(*point,rr,seq(f,6107,-35,6114,0),G)
 dot(x0,y0,18,N,G,2.5)
 dot(x0,y0,11,W,N,2)
 cross(x0,y0,29,N);cross(x0,y0,23,G)
def dry_frame(f):
 if f<6111:return
 t1=q(f,6110,6126);t2=q(f,6110,6129)
 with tr(OX,OY,TILT):
  top=(FW,-FH);bottom=(-FW,FH)
  for pts,dt in [([top,(-FW,-FH),bottom],t2),([top,(FW,FH),bottom],t1)]:
   p=point_route(pts,dt)
   for c,w in [(N,26),('#8a432a',21),('#ffcd6c',16),('#8e4726',10),('#e59942',5)]:
    ln(p,c,w)
   for j in range(len(p)-1):
    (x,y),(xx,yy)=p[j:j+2]
    l=hypot(xx-x,yy-y)
    with tr(x,y,degrees(atan2(yy-y,xx-x))):
     for k in range(2,int(l),8):
      line(k,-6,k+3,4 if k%32==2 else -2,'#6e331d',1.18)
     line(0,7,l,7,L,1)
   if dt<1:
    pin(*p[-1],12);star(*p[-1],21)
  if t1>.33:pin(FW,FH,11)
  if t2>.74:pin(-FW,-FH,11)
  if t2>.97:pin(-FW,FH,12)
  if f>=6126:
   for i in (-1,1):
    for j in (-1,1):
     with tr(FW*i,FH*j,0,-i,-j):
      ln([(0,59),(16,34),(16,16),(34,16),(59,0)],L,1.8)
      dot(23,23,4,R,L,1.9)
def drawer(f):
 orbitfield(f)
 dry_frame(f)
 marks(f)
 if f>=6153:
  z=q(f,6152,6158)
  with tr(OX,OY,TILT):
   for side in (-1,1):
    x0=223*side
    line(-9,112,mix(-9,x0,z),112*(1-z),L,1.8)
    gem(x0,0,81*z,35*side*(1-z),H if side<0 else G)
   line(0,108,0,108-z*304,BRASS,6);line(0,108,0,108+67*z,BRASS,6)



def clamp(f):
 # The brass rule tries to correct the corner twice and rebounds from the white pointer.
 x=seq(f,6128,-21,6136,104,6140,160,6142,176,6144,168,6146,155,6149,181,6151,169,6153,130,6156,-85)
 y=FOOT[1]+12
 if f>=6128 and f<=6156:
  with tr(x,y):
   box(-608,-26,595,76,N,N,2)
   box(-608,-30,595,63,foil(0,-30,0,33),K,4)
   for j in range(5,572,9):
    line(-j,-27,-j,-9 if j%45==5 else -17,N,2)
    line(-j,29,-j,23,N,1.5)
   box(-595,-4,555,21,B,K,2)
   for j in range(55,565,30):line(-j+5,0,-j-5,12,L,4)
   pts=[(-162,-87),(-61,-87),(-22,-44),(0,-13),(0,19),(-52,73),(-162,73)]
   with tr(3,8):poly(pts,a(K,.59),K,6)
   poly(pts,foil(-121,-87,-121,73),N,5)
   poly([(-153,-77),(-69,-77),(-16,-11),(-16,12),(-61,62),(-153,62)],N,BRASS,3)
   for j in range(6):line(-150+j*12,-71,-142+j*12,-58,BRASS,4)
   for j in range(7):line(-150+j*12,55,-142+j*12,42,BRASS,4)
   pin(-93,-5,39);tick(-93,-5,35,40,f*3,L,1,5,6)
   with tr(-93,-5,6*x):line(-13,0,13,0,L,4)
   for j in range(6):line(-8,-13+j*6,1,-13+j*6,N,1.5)
 if f<6111:return
 if f<6137:
  xx=seq(f,6111,982,6115,959,6120,989,6129,1015,6136,997)
  yy=seq(f,6111,411,6115,360,6120,389,6128,392,6136,361)
  cursor(xx,yy,seq(f,6111,-18,6115,8,6120,-5,6131,0,6136,17),seq(f,6111,1.47,6114,1.64,6119,1.31,6136,1.4))
  return
 if f<6141:
  xx=(933,795,543,298)[f-6137];yy=(381,441,510,525)[f-6137]
  for m in range(5):
   x0=xx+64+m*28;y0=yy+7*m
   line(x0,y0,x0+(m+1)*26,y0-m*6,BRASS if m%2 else N,2)
  cursor(xx,yy,-35-(f-6137)*16,1.59+(f-6137)*.21)
  return
 pivot=seq(f,6141,187,6142,180,6144,172,6146,171,6149,185,6151,173,6153,176,6156,189,6159,254,6162,354)
 y=seq(f,6141,489,6143,485,6151,485,6156,489,6159,501,6162,504)
 r=seq(f,6141,-80,6142,-97,6145,-84,6149,-97,6153,-83,6156,-62,6159,-41,6162,-25)
 if 6141<=f<=6155:
  line(pivot,485,FOOT[0],FOOT[1],K,9);line(pivot,485,FOOT[0],FOOT[1],G,3)
 cursor(pivot,y,r,seq(f,6141,2.17,6144,1.86,6148,2.01,6150,1.9,6157,1.64,6162,1.5))
 if f in (6142,6143,6144,6149,6150,6151):
  age=(f-6142)%7
  for k in range(13):
   ang=-95+18*sin(k*12)+(180 if k%2 else 0)
   u,v=pol(pivot,y,(25+7*k)*(1+age*.31),ang)
   line(*pol(pivot,y,8+22*age,ang),u,v,G if k%3 else U,1.3+(k%3)*.85)
  gem(pivot,y,22-6*age,15)
def split_frame(f):
 # Split exactly where the two engraved disks already sit.
 t=q(f,6156,6173)
 for side in (-1,1):
  x0,y0=global_pt(223*side,0)
  cx=mix(x0,640+side*277,t)
  cy=mix(y0,297,t)
  angle=TILT*(1-t)+side*(2.75*t+2*sin(pi*t))
  if f>=6186:
   p=q(f,6186,6219)
   cx+=(-31 if side<0 else -6)*p;cy+=18*p
   angle+=p*(-3 if side<0 else 2)
  with tr(cx,cy,angle,1+t*.078+.105*q(f,6186,6216)):
   w=446;h=344+62*t
   # Deckled edge with clipped brass corners.
   def contour(dx,dy,notch):
    return [(-dx+notch,-dy),(dx-notch,-dy),(dx,-dy+notch),(dx,dy-notch),(dx-notch,dy),(-dx+notch,dy),(-dx,dy-notch),(-dx,-dy+notch)]
   edge=contour(223,h/2,17*t)
   with tr(6,10):poly(edge,a(N,.38),a(N,.2),3)
   poly(edge,foil(-225,-127,220,176),N,4)
   poly(contour(216,h/2-7,14*t),grad(-180,-190,180,191,*([D,N,B] if side<0 else ['#533141',N,'#352a44'])),N,3)
   for x in [-1,1]:
    for y in [-1,1]:
     with tr(x*201,y*(h/2-18),0,-x,-y):
      ln([(0,37),(18,12),(37,0)],BRASS,1.8)
      ln([(0,63),(38,12),(57,0)],BRASS,.87)
      gem(5,6,15,0,H if side<0 else G)
   for i in range(2):
    poly(contour(199-i*6,h/2-20-i*6,19),None,a(BRASS,.9-i*.3),1.4-i*.3)
   g=random.Random(251+side)
   for k in range(142):
    x=g.uniform(-195,195);y=g.uniform(-h/2+22,h/2-22)
    dot(x,y,g.uniform(.25,1.33),a(W,.68))
   for i in range(45):
    y=i*6.8-145
    for s in (-1,1):line(202*s,y,208*s,y+5,BRASS,1.05)
   lost=q(f,6175,6189) if side>0 else 0
   with tr(0,-12*t):
    disk(151,f,side,1-lost if side>0 else .92+.08*q(f,6156,6162),True)
    if lost:
     # A hole, cut in the shape of the star, exposes the same paper stock as the margins.
     with tr(0,0,-38*(1-lost),lost):
      pts=[pol(0,0,81 if k%4==0 else 41 if k%2==0 else 16,-90+k*22.5) for k in range(16)]
      with tr(0,0,0,1.155):
       poly(pts,N,'#ad743c',2.7)
       with tr():
        crop(polygon(pts))
        pic('board',-640,-380)
        ln(pts+[pts[0]],a(N,.62),9)
        for i in range(-4,5):line(-106,i*10+2,105,i*10-32,a('#5c4c59',.28),.72)
        with tr(3,5):ln(pts+[pts[0]],a('#7d6447',.53),3)
       for j in range(8):
        ln([pts[2*j-1],pts[2*j]],L if j in (2,3,4) else '#814f34',1.8)
    if f>=6187 and side<0:
     glow=sin(pi*q(f,6187,6203))
     for j in range(8):
      an=j*45+(f-6187)*2
      line(*pol(0,0,21,an),*pol(0,0,58+43*glow,an),a(H,glow*.72),1.8)
   # Hand-cut skyline and hatching hold the two halves together.
   if t>0:
    with tr(0,h/2-13,0,1,t):
     for j in range(3):
      hill=[]
      for i in range(41):
       x=-197+9.85*i
       y=-19-25*sin(x*.018+side+j)-g.uniform(1,12)+(j-1)*10
       hill.append((x,min(-8,y)))
      poly(hill+[(197,0),(-197,0)],['#5a4282','#37275c',N][j],BRASS,1.2)
      for x,y in hill:
       if y<-21:line(x,y+1,x-9,y+10,a(PALE,.52),.7)
   if 6160<=f<=6185:
    name='CASTOR // TWIN_A' if side<0 else 'POLLUX // 0xNULL'
    with tr(0,115+9*q(f,6160,6166)):
     box(-175,-24,350,53,N,K,4,3)
     box(-170,-21,340,45,None,BRASS,1.6)
     word(name,0,0,294,23,W,'m')
     for x in [-162,162]:bolt(x,0,4.5)
   if 6175<=f<=6219 and side>0:
    g=random.Random(372)
    for m in range(147):
     u=sat((f-6175-g.random()*12)/g.uniform(12,34));angle=g.uniform(-53,-21)
     if not 0<u<1:continue
     x0,y0=pol(0,-14,g.uniform(4,65),m*137.5)
     x,y=pol(x0,y0,(408+212*g.random())*u**1.3,angle)
     sz=(.5+g.random()**2*11)*(1-u*.79)
     if m%8==1:star(x,y,sz*2)
     else:
      with tr(x,y,angle+u*189,sz):
       poly([(-1,-.8),(1.9,0),(-.5,.68)],G if m%3 else W)
   if side==1 and 6179<=f<=6204:
    v=q(f,6179,6204)
    x=453*v;y=-12-337*v**1.47
    for j in range(5):
     t=sat(v-(j+2)*.036)
     line(453*t,-12-337*t**1.47+j*3,x,y+j*3,a([W,G,H][j%3],.75),1.35)
    gem(x,y,31*(1-v)+5,81*v,G)
   if side==1 and f>=6189:
    c=seq(f,6189,0,6197,1,6219,.32)
    for i in range(3):
     arc(0,-12,87+16*i+28*q(f,6189,6213),-85+4*(f-6189)+i*120,71,a(L,.76*c),2)
def finale_pointer(f):
 # The pointer chases the last spark but can only touch the edge of the missing point.
 x=seq(f,6163,398,6173,627,6179,642,6184,686,6189,799,6196,885,6200,903,6205,907,6218,905)
 y=seq(f,6163,506,6173,489,6179,488,6184,452,6189,409,6196,410,6200,395,6205,412,6218,416)
 r=seq(f,6163,-21,6173,0,6183,10,6189,29,6196,12,6202,4,6220,1)
 cursor(x,y,r,seq(f,6163,1.5,6175,1.54,6189,1.83,6196,1.63,6208,1.57))
def draw_frame(f):
 background(f)
 if f<=6110:
  drawer(f);lead(f)
 elif f<=6136:
  drawer(f);code(f);clamp(f)
 elif f<=6156:
  # Short, off-axis push to the leg the pointer defends.
  z=seq(f,6137,1,6139,1.127,6142,1.51,6144,1.43,6149,1.57,6151,1.48,6156,1)
  with tr(105,567,0,z):
   with tr(-105,-567):
    drawer(f);clamp(f)
 else:
  split_frame(f)
  if f<=6162:clamp(f)
  else:finale_pointer(f)
 display(f)
def save(f):
 im=render(draw_frame,f)
 cv.imencode('.png',im[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])[1].tofile(ROOT/'work/rgb'/f'{f}.png')
 return f
if __name__=='__main__':
 from multiprocessing import Pool
 l,h=map(int,sys.argv[1:3])
 with Pool(3) as pool:
  for j,k in enumerate(pool.imap(save,range(l,h+1))):
   if j%24==0:print(k,flush=True)

