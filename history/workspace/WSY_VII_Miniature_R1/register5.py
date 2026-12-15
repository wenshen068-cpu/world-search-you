from duo5 import *
import strike
act.duet=duet5
act.duoend.cache_clear()
def bed5(f,m):
 box(0,0,1280,720,'#10172b')
 for i in range(0,1281,16):line(i,43,i,642,a(A,.12),.68)
 for j in range(49,650,16):line(0,j,1280,j,a(A,.12),.68)
 # A measuring circle and pair of co-axial sliding racks.
 for r0 in [243,247,256,271]:
  dot(640,348,r0,None,a(G,.52),1)
 tick(640,348,268,180,0,a(L,.75),1,5,11)
 for s in [-1,1]:
  with tr(640,350,0,s,1):
   for y in (-219,222):
    line(182,y,610,y,A,1.5)
    line(182,y+6,610,y+6,T,1)
    for i in range(220,612,7):line(i,y-3,i,y+(7 if i%5 else 12),a(W,.68),.8)
   for y in [-142,-53,53,142]:
    ln([(204,y),(365,y),(397,y*.70),(582,y*.70)],a(A,.83),1.3)
    dot(582,y*.70,3.3,G,N,1)
    dot(397,y*.70,2,L)
   for j in [-1,1]:
    with tr(0,0,0,1,j):
     ln([(8,277),(562,277),(600,243),(600,123)],A,1.2)
     for i in range(44):
      x=267+i*6
      line(x,258,x,267 if i%5 else 271,L if i/44<m else T,1.3)
   with tr(467,0):
    for r0 in (71,75,84,107):dot(0,0,r0,None,a(A,.55),1)
    tick(0,0,99,90,-60-123*m,a(F,.73),1,5,11)
    for u in (1,-1):
     arc(0,0,81,u*90+95*m,51,G,2.5)
    line(-140,0,140,0,T,1)
    line(0,-119,0,119,T,1)
    dot(0,0,9,N,G,1.2);dot(0,0,3,L)
   for x in (610,619):
    line(x,-260,x,260,A,1)
   for yy in [-220,0,220]:bolt(614,yy,4)
def carriage5(x,y,w,h,side,step,index,spin):
 with tr(x,y):
  if step<.99:
   box(-w/2+2,-h/2+4,w,h,black)
   for u in [-1,1]:
    with tr(0,0,0,u,1):
     box(w/2-3,-h/2,4,h,grad(0,-h/2,0,h/2,A,W,T,A),N,.8)
     for v in (-1,1):
      bolt(w/2-1,v*(h/2-9),2.8)
   for u in [-1,1]:
    with tr(0,0,0,1,u):
     box(-w/2,-h/2-5,w,10,grad(0,-h/2-5,0,-h/2+6,N,A,F,B,N),black,1)
     box(-w*.29,-h/2-5,w*.58,10,N,T,1)
     for i in range(7):
      x1=(i-3)*w*.056
      line(x1,-h/2-2,x1,-h/2+2,L if i<spin*7 else '#60698b',1.4)
def roll5(f):
 s=q(f,6840,6848)
 m=q(f,6847,6867)
 bed5(f,m)
 # Opposite columns close in pairs. Use cumulative widths so rails never pass through a neighbor.
 for side in (-1,1):
  accum=0
  for idx in range(4):
   i=4+idx if side==1 else 3-idx
   delay=idx*1.8
   t=q(f,6846+delay,6860+delay)
   spacing=mix(160-11*s,52.5,t)
   x=640+side*(accum+spacing/2+5*(1-s)*(1-t))
   accum+=spacing
   w=spacing-mix(4+4*s,-.3,t)
   pitch=mix(71-5*s,60,t)
   center=mix(342,352,s)+(-1)**idx*6*sin(pi*t)
   height=8*pitch
   carriage5(x,center,spacing-2,height,side,t,i,q(f,6841+idx,6847+idx))
   for j in range(8):
    r=abs(j-3.5)-.5
    start=6846+delay+.75*r
    spin=q(f,start,start+9)
    y=center+(j-3.5)*pitch+copysign(4*(1-s)*(1-t),j-3.5)
    h=mix(68-3*s,60.4,t)
    # Turn the engraved back about the long horizontal hinge, in a wave down each column.
    tilt=sin(pi*spin);v=max(.8,h/2*abs(cos(pi*spin)));u=w/2
    dw=tilt*u*.075
    pts=[(x-u+dw,y-v),(x+u-dw,y-v),(x+u+dw,y+v),(x-u-dw,y+v)]
    if tilt>.01:
     box(x-u,y+v-2,w,6*tilt,foil4(x-u,0,w,1),black,.85)
    with project(160,72,pts):
     pic(front(i,j) if spin<.5 else reverse()[j*8+i],0,0,160,72)
     if 0<spin<1:box(0,0,160,72,a(L if spin<.5 else N,tilt*.32))
     if spin>=.5 and t<.99:box(0,0,160,72,None,a(G,1-t),1.8)
   if idx==3:
    jaw=abs(x-640)+spacing/2+1
    for v in [-1,1]:
     with tr(640+side*jaw,center+v*height/2,0,-side,-v):
      poly([(-11,-12),(43,-12),(53,-1),(13,4),(3,31),(-11,44)],foil4(-12,-11,54,28),N,2.5)
      bolt(0,0,7);bolt(26,-5,3.3)
      line(-7,10,-7,32,cream,1.7)
 if f>=6865:
  z=q(f,6864,6868)
  with tr(640,352,0,1+.07*(1-z),1+.05*(1-z)),tr(-640,-352):frame4(430,112,420,480,z)
 if f>=6850:
  for s in [-1,1]:
   with tr(640,318,0,s,1):
    for i in range(3):
     arc(0,0,200+i*4+124*(1-m),-89,175*m,a(L,sin(pi*m)*.75),1.7)
 box(0,0,1280,50,N)
 if f>=6841 and f<=6862:
  y=seq(f,6840,745,6844,664,6846,664,6847,670,6850,670,6862,757)
  with tr(640,y):
   box(-133,-25,266,56,black,gold,2,6)
   box(-130,-26,260,49,foil4(-130,-10,260,46),black,2,6)
   box(-112,-21,224,39,D if f<6847 else green,N,2,3)
   word('[ MERGE ]',0,-2,171,24,W if f<6847 else N,'m')
   for i in [-120,120]:bolt(i,-2,5)
 cursor(seq(f,6840,1198,6845,722,6848,722,6868,902),seq(f,6840,549,6845,655,6847,660,6849,660,6868,570),seq(f,6840,38,6845,-142,6849,-142,6868,-47),1,6847<=f<=6849)
strike.stage4=roll5
def version5(f):
 if 6636<=f<=6674:return render(duet5,f)
 if 6675<=f<=6840:return grid(f)
 if 6841<=f<=6868:return fold(f)
 return strike.final4(f)
if __name__=='__main__':
 for n in sys.argv[1:]:I.fromarray(version5(int(n))).save(R5/(n+'.png'))

