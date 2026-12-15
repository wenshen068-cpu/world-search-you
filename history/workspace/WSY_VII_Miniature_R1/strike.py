from plate import *
import press
cells.life91=swap
@cache(1)
def reverse():
 im=layer4(True).toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
 return tuple(bitmap(I.fromarray(im[224+120*j:344+120*j,860+105*i:965+105*i])) for j in range(8) for i in range(8))
@cache(64)
def front(i,j):
 return bitmap(cells.life91(i//4+2*(j//4),j%4,i%4//2,i%2,6840))
def track(x,y,x2,y2,lift):
 for col,k in [(black,14),(auburn,10),(gold,7),(L,4),(black,2)]:
  line(x,y,x2,y2,col,k)
 for t in [.04,.19,.81,.96]:bolt(mix(x,x2,t),mix(y,y2,t),4.6)
def bedding(f):
 box(0,0,1280,720,N)
 z=q(f,6845,6855);m=q(f,6856,6868)
 for u in [-1,1]:
  with tr(640,352,0,u,1):
   for j in [-1,1]:
    with tr(0,0,0,1,j):
     track(185,220,600,273,1)
     track(137,0,611,0,1)
     line(225,248,494,248,plum,2)
     for xx in range(250,497,7):line(xx,242,xx,252 if xx%5 else 258,T,.9)
     for r0 in [38,63,109,140]:
      arc(405,0,r0,0,180,a(A,.3),.85)
    with tr(405,0,j*75*m):
     dot(0,0,87,None,a(G,.25),1.5)
     tick(0,0,84,100,3,a(G,.54),1,5,12)
     for v in (0,90,180,270):
      with tr(0,0,v):
       poly([(-5,79),(0,68),(5,79)],gold)
   with tr(620,0):
    box(-12,-286,24,572,foil4(-13,1,22,0),N,2,4)
    for k in range(-268,269,12):line(-10,k,0 if k%5 else 8,k,N,1.5)
    for k in (-264,0,264):bolt(0,k,7)
def stage4(f):
 bedding(f);hold=q(f,6844,6853);m=q(f,6856,6868)
 if 6857<=f<6867:
  with tr(640,352):
   box(-204,-231,408,461,plum,N,3)
   for i in range(-3,4):
    line(52*i,-230,52*i,230,a(G,.53),1)
    line(-202,60*i,202,60*i,a(G,.53),1)
   for r4 in (38,75,138):dot(0,0,r4,None,gold,1.3)
   cross(0,0,28,L)
 for i in range(8):
  for j in range(8):
   side=1 if i>=4 else -1
   vside=1 if j>=4 else -1
   k=min(i,7-i)+min(j,7-j)
   start=6856+min(2,k//2)*1.28
   t=q(f,start,6866+.31*k)
   flip=q(f,start+.6,start+6.2)
   dx=(i-3.5);dy=(j-3.5)
   x=640+mix(dx*(160-10*hold)+5*side,dx*52.5,t)
   y=mix(342+dy*(71-3*hold)+vside*4,352+dy*60,t)
   w=mix(157-10*hold,52.85,t);h=mix(68-3*hold,60.35,t)
   # Fold around a metal spindle in each cell. The trailing edge narrows in perspective.
   s=max(.024,abs(cos(pi*flip)));e=sin(pi*flip)
   x+=side*e*11;w*=s
   u=h*.5;v=w*.5;dh=side*e*h*.115
   pts=[(x-v,y-u-dh),(x+v,y-u+dh),(x+v,y+u-dh),(x-v,y+u+dh)]
   if t<.99:
    with tr(2,3):poly(pts,black)
   if e>.08:box(x-v-3*e,y-u-dh,6*e,h+2*dh,foil4(x,y-u,0,h),N,.6)
   with project(160,72,pts):
    pic(front(i,j) if flip<.5 else reverse()[8*j+i],0,0,160,72)
    if t<.98:box(0,0,160,72,None,a(L if flip>.5 else W,.85*(1-t)),1.3)
 if 6857<=f<=6868:
  # Thread tension follows the left stack. The metal arc on the right closes with the clock.
  p=q(f,6856,6868)
  for k in range(4):
   with tr(640,318):
    sx=mix(-528,-19-k*3,p);sy=mix(-183+62*k,-96,p)
    curve=sk.Path().moveTo(sx,sy).cubicTo(mix(-382,-75,p),mix(-172+50*k,-78,p),mix(-372,-139,p),mix(-4+36*k,-21,p),-115-k*4,32).quadTo(-103-k*4,104,-159-k*3,166)
    path(curve,None,a(plum,(1-p)*.92),4)
    path(curve,None,a(H,sin(pi*p)),1.7)
    arc(0,0,186+k*4+260*(1-p),-72+17*k,22+75*p,a(L,sin(pi*p)),2.6)
 if f>=6866:frame4(430,112,420,480,q(f,6865,6868))
 # Press jaws carry the four index pins.
 for s in [-1,1]:
  for v in [-1,1]:
   with tr(640,352,0,s,v):
    x=seq(f,6845,675,6854,610,6856,613,6867,211,6868,208)
    y=seq(f,6845,315,6855,276,6867,240)
    with tr(x,y,0,-1,-1):
     poly([(-12,-12),(59,-12),(49,0),(15,4),(3,23),(-4,59),(-12,46)],foil4(0,-15,22,30),N,2)
     line(-8,-8,37,-8,W,1);line(-8,-8,-8,35,L,1)
     bolt(0,0,9)
     if f>=6857:bolt(0,0,4+5*q(f,6865,6868))
 box(0,0,1280,51,N)
 t=q(f,6856,6869)
 if t>.2:
  for i in range(10):
   x=mix(570+14*i,503+i*31,t);y=mix(8+(i*11)%26,33+17*(i%3),t)
   with tr(x,y,90*t):box(-3,-3,7,7,L)
 if f<6864:
  y=seq(f,6844,744,6850,666,6854,666,6855,671,6857,671,6864,759)
  with tr(640,y):
   box(-140,-25,280,58,black,gold,2,6)
   box(-137,-26,274,48,foil4(-136,-12,277,53),black,2,6)
   box(-116,-21,232,38,D if f<6855 else green,N,2,3)
   word('[ MERGE ]',0,-2,171,24,W if f<6855 else N,'m')
   for s in [-1,1]:bolt(s*126,-1,6)
 cursor(seq(f,6845,1187,6851,723,6856,723,6868,902),seq(f,6845,565,6851,655,6855,660,6868,570),seq(f,6845,44,6851,-142,6856,-142,6868,-47),1,6855<=f<6858)
def fold(f):
 z=I.fromarray(render(stage4,f))
 if f<=6860:prev.pieces(z,f)
 else:
  p=q(f,6860,6869)
  for k in range(7):
   u=q(f,6860+k%3,6869)
   c=('PIECES ' if u<.50 else 'EVOLVED')[k]
   if c==' ':continue
   v=prev.typeplate(c,round(34+23*u),W)
   w=max(3,round(v.width*abs(cos(pi*u))))
   v=v.resize((w,v.height),I.Resampling.LANCZOS)
   for m in range(3):
    prev.box(v,round((m+.4)*w/4),10+((k*7+m*14)%32),7,7,(0,0,0,0))
   prev.put(z,v,round(640+(k-3)*mix(24,46,p)-w/2),round(14*p+(-1)**k*8*sin(pi*p)))
 prev.line(z,f)
 return np.asarray(z)
def hinges(f):
 t=q(f,6961,7006);x=430-220*t;y=112-72*t;w=420+440*t;h=592-52*t-y
 frame4(x,y,w,h,1-q(f,6961,6973))
 for s in [-1,1]:
  with tr(640,0,0,s,1):
   for j in range(-1,2):
    r=198+220*t+j*4
    # Raised arch spans the opening, with independent hinge travel.
    arc(0,318-42*t,r,185,84,gold if j==0 else auburn,2 if j==0 else 1,198+23*t+j*4)
   with tr(w/2+28,327):
    for j in range(-23,24):
     line(0,j*8,14 if j%5==0 else 6,j*8,a(T,.8),1.1)
    for j in [-1,1]:
     with tr(0,184*j,0,1,j):
      ridge(-8,0,1,.46,a(auburn,.77))
      bolt(1,0,5)
@cache(1)
def flanks():
 return surface(1280,720,lambda:hinges(6961))
@cache(1)
def windowart():
 return bitmap(prev.view())
@cache(1)
def inkplate():
 return surface(1280,720,lambda:printface(False,False))
@cache(1)
def hardware():
 im=prev.view().crop((187,235,280,325))
 for box4 in [(46,0,93,34),(46,56,93,90)]:im.paste((0,0,0,0),box4)
 return bitmap(im)
def exit4(f):
 travel=q(f,6961,7006);lift=q(f,6960,6993);withdraw=q(f,6991,7010)
 x=430-220*travel;bottom=592-52*travel
 pic('board')
 if f>6961:
  pic(paper,0,0,1280,720,q(f,6961,7006))
 if f<6993:
  # Progressive ink withdrawal. The registration of the eyes remains still.
  with tr():
   clip(x,112-72*travel,1280-2*x,bottom-112+72*travel)
   if f<=6961:pic(layer4(False),0,0,1280,720)
   else:
    box(x,112-72*travel,1280-2*x,bottom-112+72*travel,a(stock4,1-q(f,6961,6974)))
    pic(layer4(False),0,0,1280,720,1-q(f,6961,6969))
    pic(inkplate(),0,0,1280,720,1-lift)

 if f<=6961:pic(flanks(),0,0,1280,720)
 elif f<7010:pic(surface(1280,720,lambda:hinges(f)),0,0,1280,720,1-withdraw)
 if f>=6962:
  # The left locking pin opens into the horizontal handle. Timber follows the lower beam.
  u=q(f,6961,6997)
  v=q(f,6973,7010);rail=q(f,6987,7009)
  if v:
   with tr(640,bottom,0,1,v):
    clip(-640*v,-1,1280*v,87)
    pic(windowart(),-640,-540,1280,720)
   if rail:
    with tr(x-210,0):
     clip(160,280-282*rail,123,560*rail)
     pic(windowart(),0,0,1280,720)
  if f<6997:
   u=q(f,6961,6986)
   with tr(x,280,0,.28+.72*u):
    with tr():
     clip(-23,-45,26,90)
     pic(hardware(),-23,-45,93,90)
    with tr():
     clip(3,-45,12,90)
     pic(hardware(),-23,-45,93,90)
    with tr(0,0,-79*(1-u)):
     for k,c in [(16,N),(12,'#a7aeb7'),(7,B),(2,W)]:line(0,0,59,0,c,k)
     bolt(59,0,6)
    if u>=1:pic(hardware(),-23,-45,93,90)

 head4(f)
def final4(f):
 if f>=7010:return finale(f)
 z=I.fromarray(render(exit4,f))
 # Retain the neighboring scene's bottom chrome, timing and P10.
 layer=prev.old.copy();prev.chrome(layer,f,'MERGE' if f<6998 else 'BLOOM_LAB',True)
 z.paste(layer.crop((0,674,1280,720)),(0,674))
 z.paste(layer.crop((910,0,1280,41)),(910,0))
 prev.box(z,0,0,306,41,prev.PAPER)
 if f<6998:prev.tx(z,105,20,'07 / MERGE',20,prev.J)
 prev.line(z,f);prev.log(z,f)
 m=q(f,6961,7009)
 prev.arrow(z,round(seq(f,6869,902,6890,882,6961,882,7009,163)),round(570-95*m-64*sin(pi*m)),round(-47+70*m))
 return np.asarray(z)
def strike(f):
 if f<6845:return grid(f)
 if f<=6868:return fold(f)
 return final4(f)
if __name__=='__main__':
 for n in sys.argv[1:]:I.fromarray(strike(int(n))).save(R4/(n+'.png'))

