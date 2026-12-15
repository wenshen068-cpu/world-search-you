import pursuit as pu
from pursuit import *
PIV=[(609,311),(614,304),(603,287),(598,279)]
def portrait(f):
 x,y,s,ang=pu.cam(f);dt=f-5382
 z=q(f,5429,5446)
 skybox(f,x-147*s,y+106*s,391*s+55)
 # Milky flare from the opening shutter crosses the glass, behind the portrait.
 with tr(0,0,-14):
  dx=1510-51*dt
  box(dx-155,-90,320,1400,grad(dx-155,0,dx+165,0,a(W,0),a(sun,.28),a(W,0)))
 if 5410<=f<5452:
  u=0;xx=971;yy=438;ww=489
  with tr(xx,yy,-11+5*u):
   for i in [1,2]:
    word('Argon',-37*i,-55*i,ww,167,None,'g',a(sun,.22/i),1.5)
   line(-272,113,269,113,G,1);line(-242,124,299,124,sun,2)
 i=1+(f>=5390)+(f>=5393)+(f>=5396)
 px,py=PIV[i-1]
 with tr(x,y,ang,s):
  pu.pic(art(i),-px+9,-py+12,alpha=.47,tint=N)
  pu.pic(art(i),-px+2,-py+1,alpha=.95,tint=sun)
  pu.pic(art(i),-px,-py)
 # Rotating brass sight. Its two edges mask the bottom crop and travel on different axes.
 with tr(440,385,-22+dt*.18):
  for offset in [0,5]:
   arc(0,0,1004,3+offset,165,a(sun,.74),1.5,333+offset)
  arc(0,0,1004,19+dt*.33,93,sun,2.4,336)
 for side in (0,1):
  r=1150-86*z if side==0 else 996+147*z
  cx=1043+160*q(f,5382,5411) if side==0 else 155
  cy=43 if side==0 else 832
  band(cx,cy,r,dt*(-.52 if side else .7)+27*z,G,True)
 if 5410<=f<5452:
  with tr(xx,yy,-11+5*u):
   word('Argon',5,9,ww,167,D,'g',N,10)
   word('Argon',0,0,ww,167,grad(0,-93,0,85,W,paper,sun),'g',N,1.8)
   box(-222,132,482,47,G,N,2)
   word('LAST_SEEN   //   03:12:44',19,155,438,23,N,'m')
   star(260,-112,21)
 if 5452<=f<5458:
  k=q(f,5454,5457);stroke_text('YOU',971+53*k,438-202*k,480-153*k,177-45*k,sun,N,-11,'i',4)
 if f<5455:
  tx,at=speech(f,[(5395,"I'M"),(5405,"I'M SEARCHING"),(5420,"I'M SEARCHING FOR"),(5432,'SEARCHING'),(5446,'SEARCHING FOR')])
  if tx:
   wi=min(465,34*len(tx)+45)-21*(1-q(f,5405,5415)) if f>=5405 else min(465,34*len(tx)+45)
   with tr(1223-wi/2,179-6*q(f,at,at+4),-9):
    box(-wi/2-11,-48,wi+21,96,D,G,2)
    word(tx,0,0,wi-18,62,W,'i',N,1)
    for j in range(3):line(wi/2-17-j*13,56,wi/2+14-j*13,56,G,4)
 else:
  k=q(f,5454,5462)
  with tr(640+160*(1-k),585,-12+8*k):
   box(-995,-81,1990,182,N)
   for j in [-1,1]:line(-900,j*89,900,j*89,G,3)
   for j,ch in enumerate('EVERYWHERE'):
    u=q(f,5454+j*.51,5458+j*.51)
    xx=-552+j*122
    if u>.001:
     with tr(xx,135*(1-u)*(-1 if j%2 and j!=3 else 1),0,1,1.26-.26*u):
      wd=145 if ch=='W' else 98 if ch=='Y' else 100
      stroke_text(ch,0,0,wd,141,W if j<5 else sun,D,0,'i',2)
 chrono(f)
 # The lid sweeps open from the screen that just covered LOVE.
 t=q(f,5381,5392)
 if t<1:
  with tr(640,366,-9):
   w=29+t*520
   for side in (-1,1):
    with tr(0,0,0,1,side):
     box(-890,w,1780,580,N);box(-890,w,1780,5,metal(0,w,0,5))
     for j in range(63):
      xx=-810+j*26
      line(xx,w+7,xx+15,w+23,a(L,.72),1.3)
