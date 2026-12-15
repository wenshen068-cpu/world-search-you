from strike import *
import act
R5=ROOT/'R5'
dark='#23162c';sepia='#98473f';soft='#df8f6b';wash='#ffc79f';pearl='#ffedce'
def cut(st,width=1.1,col=sepia):draw(st,None,col,width)
def cuff5(her):
 # Flared cloth, double welt and silk lining
 c1,c2,c3=(D,'#603998','#b593dc') if her else ('#14283e','#305370','#76b6bd')
 draw('M-358 -73 L-154 -67 Q-125 -74 -90 -55 L-66 -60 L-10 -55 L-7 54 L-70 60 Q-99 79 -148 63 L-360 105 Z',grad(0,-74,0,71,c1,c2,c1,N),dark,4)
 draw('M-350 -42 Q-202 -47 -101 -6 L-151 -40 Q-72 3 -41 -15 L-36 31 Q-107 -9 -144 1 L-95 36 Q-191 9 -350 45 Z',a(N,.64))
 cut('M-298 -49 Q-157 -38 -110 -14 M-173 -45 Q-86 -2 -70 -11 M-158 16 Q-90 53 -67 27',1.6,c3)
 oval(-9,0,22,56,N,dark,3)
 draw('M-75 -59 Q-32 -48 -8 -55 Q-34 -25 -7 55 L-72 62 Q-95 -3 -75 -59 Z',grad(0,-60,0,60,c2,c1,N,c2),dark,3)
 for dx,k,c in [(-68,4,G),(-60,1.5,L),(-22,4,G),(-16,1.7,L)]:
  with tr(dx,0):cut('M0 -53 Q-17 -3 0 55',k,c)
 for i in range(8):
  with tr(-47-8*sin(i*pi/7),i*12-42):
   poly([(-5,0),(0,-5),(5,0),(0,5)],None,c3,1.2)
 bolt(-49,3,8)
 if her:
  with tr(-120,-2,10):
   draw('M0 -26 L6 -5 L25 0 L6 6 L0 26 L-6 6 L-25 0 L-6 -5 Z',foil4(-18,-17,37,39),dark,3)
   ln([(0,-23),(0,0),(-21,0)],cream,2)
def hold5():
 # Coordinate system of the 0003 key. The thumb goes behind the handle.
 draw('M-36 41 Q-15 40 7 36 Q36 17 50 14 Q61 12 75 14 L74 48 Q60 59 52 51 L27 57 Q12 68 -22 90 Z',grad(18,14,34,68,pearl,wash,soft),dark,2.3)
 draw('M37 40 L57 36 Q72 36 73 49 Q72 58 61 55 L42 48 Z',wash,dark,1.8)
 cut('M27 47 Q38 46 45 39 M22 48 L30 49 M30 40 L35 42')
 # The diagonal shaft sits inside the fist.
 with tr(59,43,-1):
  box(-8,-6,172,12,grad(0,-6,0,6,cream,F,A,B),dark,2,4)
  line(6,-3,159,-3,W,1)
  for j in range(60,154,11):ln([(j,-.4),(j+4,2),(j+8,-1)],L,1)
 draw('M-26 35 C7 38 20 22 33 15 Q47 6 66 6 L98 2 Q104 1 109 8 L122 23 L135 49 Q139 56 133 57 Q126 59 120 50 L109 34 L100 26 L107 44 C112 53 104 61 95 57 Q88 64 81 59 Q73 66 65 58 L54 47 Q41 44 29 51 L-7 76 Z',grad(63,4,72,62,pearl,'#ffe2be',wash),dark,2.45)
 draw('M30 50 Q46 42 50 43 Q40 38 47 29 Q48 41 58 44 L69 57 Q73 60 81 56 Q87 61 94 54 Q103 57 108 48 Q106 60 95 56 Q89 63 81 58 Q74 64 66 58 L54 46 Q42 44 30 50',a(soft,.7))
 cut('M48 29 Q45 40 55 47 M71 37 Q76 48 81 59 M84 27 Q89 39 94 49 Q96 54 95 57 M98 18 L100 26',1.6,dark)
 cut('M70 14 Q78 13 80 17 M88 10 L93 9 M104 15 L107 19 M111 29 L115 27 M116 37 L120 35 M88 46 L92 44 M75 50 L77 49 M65 54 L68 52 M27 27 Q41 19 46 19 M13 36 L24 33',.79)
 draw('M124 48 L129 45 Q135 52 133 54 Q129 56 124 48',pearl,soft,.8)
 for j in range(5):line(9+j*2,56,13+j*2,54,soft,.64)
def spoon5(t):
 with tr(238,390-54*t,5-22*t,1.52):
  with tr(-75,-41):
   hold5()
   with tr(216,40,-2):
    oval(0,4,61,22,grad(-61,0,61,0,D,B,A,N),N,2)
    oval(0,0,61,21,grad(-4,-21,5,20,W,A,F),N,2.1)
    oval(1,0,52,16,grad(-30,-8,37,10,B,A,F,W),N,1.4)
    arc(0,0,48,141,99,W,1.65,13)
    for j in range(9):line(-33+j*4,6,-25+j*4,10,a(cream,.41),.87)
  with tr(-69,8,-26,.77):cuff5(True)
def receive5(f,x,y):
 # Follow the 0005 palm. Thumb rests behind the palm; fingers settle on contact.
 b=q(f,6641,6658);pressdown=q(f,6666,6669)-q(f,6670,6675)
 angle=74+11*b-6*pressdown
 with tr(x,y,angle,-1.61,-1.61):
  with tr(-29,-126):
   draw('M16 127 Q19 119 13 105 L6 83 Q2 77 5 67 L25 45 L51 23 Q56 21 58 26 L43 48 Q37 57 36 69 L41 81 L43 64 C44 53 49 46 54 48 Q58 49 57 57 L55 76 Q54 83 57 95 Q61 105 55 126 L55 133 L15 133 Z',grad(8,120,58,63,pearl,wash,'#f5ae8b'),dark,2.0)
   draw('M31 68 Q35 51 47 42 L40 63 L43 82 L33 75 Z',soft)
   cut('M44 70 Q49 68 54 72 M42 81 Q47 85 48 91 M48 56 Q52 51 55 54',.95)
   draw('M15 129 C13 114 6 94 2 80 Q-1 71 4 59 L13 39 Q19 28 32 19 L55 3 Q61 0 59 7 L56 12 L64 10 Q71 9 66 16 Q63 21 50 29 L41 36 L32 53 L26 65 Q36 69 38 79 Q51 94 52 110 L52 128 Z',grad(3,50,43,102,cream,'#ffe1bc','#ffca9d'),dark,2)
   draw('M16 67 L21 50 L39 34 Q50 27 49 22 L52 26 L45 34 L35 42 L26 65 L33 70 Z',soft)
   draw('M4 60 Q11 41 24 33 L44 23 Q50 19 49 26 Q48 31 39 36 L24 51 L18 66',pearl,dark,1.5)
   cut('M17 39 L30 26 Q40 19 56 12 M24 51 Q22 58 19 63 M24 66 Q35 71 38 79 M15 66 Q22 65 24 74 Q28 89 39 93 M29 81 Q36 78 42 81 M37 89 Q48 98 49 115 M23 35 L27 38 M33 21 L36 24 M38 29 L40 31',1.03,sepia)
   draw('M42 25 L47 23 Q48 26 45 28 Z M53 7 L58 4 L56 8 Z M59 14 L65 11 L63 15 Z',light5,soft,.65)
   for i in range(5):line(36+i*2,101+i*3,39+i*2,98+i*3,soft,.64)
   draw('M14 122 L16 118 L52 119 L55 116 L54 132 L16 132 Z',wash)
 with tr(x-9,y-7,189+3*b,.81):cuff5(False)
light5='#fff7e5'
def action5(f,u):
 t=seq(f,6643,0,6648,-.15,6654,1,6665,.36,6674,.56)
 v=q(f,6651,6669);drop=seq(f,6666,0,6669,14,6674,0)
 spoon5(t)
 ax=1120-71*q(f,6643,6657);ay=390-42*q(f,6643,6657)+drop
 receive5(f,ax,ay)
 theta=radians(5-22*t)
 x0=238+214*cos(theta);y0=390-54*t+214*sin(theta)
 mushroom(mix(x0,ax-93,v),mix(y0-49,ay-12,v)-132*4*v*(1-v),12+360*v,2.14)
 if f>6641:cursor(mix(582,ax-184,u),mix(537,ay+130,u),-28,1.16)


def duet5(f):
 u=q(f,6634,6646)
 if f==6635:return pic(last7())
 if u<1:pic(last7())
 else:pic('board')
 with tr():
  x=mix(760,640,u);y=mix(580,360,u);w=238+404*u;h=235+126*u
  if u<1:
   for j in range(-4,5):
    line(x+j*w/4,y-h,x+j*w/4,y+h,U,1)
    line(x-w,y+j*h/4,x+w,y+j*h/4,U,1)
  if u:
   with tr():
    clip(x-649*u,y-360*u,1298*u,720*u)
    pic('board')
    for i in range(2):
     with tr(43+610*i,116):
      box(7,10,582,469,a(N,.35),None,1,24)
      box(0,0,582,469,gradmetal(291,291,i),N,4,24)
      box(9,9,564,451,grad(0,0,440,446,D if not i else '#763d4b',B,N),N,3,18)
      for j in (0,1):
       for k in (0,1):bolt(23+536*j,22+423*k,7)
      for r in [132,137,170,185,191,202]:
       dot(291,232,r,None,a(G if i else H,.43),1.4)
      for j in range(96):line(*pol(291,232,180 if j%4 else 171,j*3.75),*pol(291,232,188,j*3.75),L if i else A,1.4)
      with tr(291,431,0,1.37,.77):skyline(0,195,98,i)
    action5(f,u)
 if f>=6642:captions(f)

if __name__=='__main__':
 for n in sys.argv[1:]:I.fromarray(render(duet5,int(n))).save(R5/(n+'.png'))

