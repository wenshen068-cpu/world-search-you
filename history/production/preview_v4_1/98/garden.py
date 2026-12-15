from stage import *
@lru_cache(1)
def windowlight():
 z=layer();garden(z,3338)
 for y in range(546,565,3):
  for x in range(-80,1280,117):
   ln(z,[(x+i,y+2*sin(x+y+i*.055)) for i in range(0,93,3)],'#aba091')
 for k in range(64):
  x=20*k;ln(z,[x,577,x+8,586],W)
 for i in range(4):
  x=111+i*19;ln(z,[x,547,x+1,553],B)
 for x in (182,239):ln(z,[x,45,x,539],'#c3b6a6')
 for i in range(3):ln(z,[166+i*3,47,166+i*3,539],W)
 return z
@lru_cache(64)
def petal(k,l,w,bend):
 # Tapered, scalloped and slightly cupped, with a light-returning engraved rim.
 u=np.linspace(0,1,51);base=l*.57;z=I.new('RGBA',(2*w+20,l+20))
 palette=['#75429e','#9861ce','#b084df','#754abb','#8953be']
 def vein(v):
  a=np.array(v);bulge=(np.sin(u*pi)**.54)*(.41+.84*u)
  xx=w+10+w*(bulge*a+bend*np.sin(u*pi)/100)
  yy=10+l*(1-u)+w*(.19*a*a*bulge+.06*np.cos(3*pi*a)*u**6)
  return list(zip(xx,yy))
 poly(z,vein(-1)+vein(1)[::-1],palette[k%5],IND,2)
 for j in range(-12,13):
  v=vein(j/13);ln(z,v[2+abs(j)%4:44+(j*3)%7],['#532d79','#ceb1fa','#7c40b5','#ddacf2'][j%4])
 for j in (-10,-6,2,11):ln(z,vein(j/13)[23:46],W if j>8 else '#e6c2fa')
 for j in range(7,32,3):
  ln(z,[vein(.12)[j],vein(.72)[j+6]],'#673980')
  ln(z,[vein(-.18)[j],vein(-.75)[j+4]],'#582979')
 ln(z,vein(0)[:36],IND,2)
 return z
def pet(b,x,y,ang,k,length,width,bend):
 z=petal(k,length,width,bend)
 z=z.rotate(-ang,I.Resampling.BICUBIC,expand=True)
 u=radians(ang)
 ink(b,z,1,x+.5*length*sin(u)-z.width/2,y-.5*length*cos(u)-z.height/2)
def flowerhead(b,f):
 t=.74+.21*prog(f,7318,7338)+.05*prog(f,7374,7384)
 g=prog(f,7374,7385);x,y=460,300
 vx=sin(.19*(f-7318))*.6
 for j in range(12):
  if j==8 and f>=7386:continue
  ang=(j-5.5)*(23*t+6)+vx
  pet(b,x,y,ang,j,round((104+10*sin(4*j))*t+5*g),round(32*t+3),round(15*sin(j)))
 for j in range(8):
  ang=360*j/8-6+12*(1-g)+vx
  pet(b,x,y,ang,j+1,round(51+17*t+11*g+6*sin(j*4)),25,round(8*cos(j)))
 for j in range(24):
  a=j*15;pt=polar(x,y,32+4*sin(j*6+f*.15),a)
  ln(b,[(x,y),pt],N,2);disc(b,*pt,3,LIT,IND)
 disc(b,x,y,24,PLUM,N,2);disc(b,x,y,19,'#efbf6e',W,2)
 for j in range(53):
  pt=polar(x,y,2.3*sqrt(j),j*137.508)
  disc(b,*pt,1 if j<16 else 2,LIT if j%3 else OCH,OCH)
def foliage(b,f):
 ink(b,windowlight());p=curve([(460,457),(448,404),(467,350),(460,300)])
 for w,c in [(10,N),(7,C),(3,G),(1,LIT)]:ln(b,p,c,w)
 for k,(x,y,angle) in enumerate([(455,417,-2.57),(453,399,-.43),(461,386,-2.88)]):
  a=angle+.035*sin(.18*f+k)
  leaf(b,x,y,98 if k<2 else 81,a,C,.22)
  for j in range(14):
   l=12+j*5;u=round(16*sin(l*pi/93))
   for s in [-1,1]:
    ln(b,[(x+l*cos(a),y+l*sin(a)),(x+(l+7)*cos(a)+s*u*sin(a),y+(l+7)*sin(a)-s*u*cos(a))],G)
 pottery(b)
 oval(b,466,546,93,4,'#a99787');ln(b,[397,537,520,537],N,2)
 for j in range(6):
  x=410+20*j;diamond(b,x,502,4,LIT,N)
 flowerhead(b,f)
 # Vacated IV instrument socket, engraved but unoccupied.
 z=layer();rectdash(z,1114,183,110,314,DUSK);corner(z,1114,183,110,314,11,B)
 for r in (39,44):disc(z,1169,265,r,None,S)
 axis(z,1169,265,39,145,390,6,B,4,8);tx(z,1169,211,'LUX',21,B)
 for i in range(13):ln(z,[1137,338+i*11,1157+(i%3==0)*32,338+i*11],S)
 ink(b,z,.38)
def loose(b,f):
 if f<7386:return
 q=prog(f,7386,7415);rot=73+257*q
 x=460+230*q+71*sin(q*2*pi);y=300+231*q
 # Tip of the petal stays over the sill as the leaf rolls onto its side.
 u=prog(f,7405,7415);rot-=61*u
 a=layer();pet(a,x,y,rot,3,round(105+24*u),round(34-19*u),21)
 for j in range(13):
  v=max(0,q-j*.016)
  if 0<v<.99:disc(a,464+230*v+71*sin(v*pi*2)+20*cos(17*j),306+231*v-16*sin(j),1+j%2,BR)
 t=prog(f,7414,7420)
 if t:
  m=I.new('L',b.size);box(m,0,0,1280,round(566-58*t),255)
  a.putalpha(I.fromarray(cv.bitwise_and(np.asarray(m),np.asarray(a.getchannel('A')))))
  ln(b,curve([(552,527),(591,512),(633,519),(689,531)]),PLUM,2)
  for j in range(10):ln(b,[575+8*j,520,578+8*j,515],OCH)
 ink(b,a)
def cal(f):return round(1588-818*prog(f,7317,7338)+920*max(0,f-7346)/24)
@lru_cache(2)
def jaw(sign):
 z=I.new('RGBA',(414,76))
 poly(z,[(0,48),(21,19),(98,7),(399,7),(413,21),(413,58),(50,58),(12,72),(0,72)],IND)
 put(z,brass(355,48),54,9);box(z,76,17,289,13,IND)
 scale_marks(z,66,53,273,-1)
 for j in range(13):ln(z,[84+j*22,19,78+j*22,27],LIT,2)
 poly(z,[(3,48),(23,22),(58,14),(58,54),(14,68),(3,68)],'#d39f59',N,2)
 for j in range(6):ln(z,[8+j*7,48-j*3,8+j*7,63-j*2],LIT)
 bolt(z,34,37,8);bolt(z,67,23,6)
 box(z,3,65,13,6,IND);ln(z,[4,64,16,64],W)
 return z if sign==1 else z.transpose(I.Transpose.FLIP_TOP_BOTTOM)
def pressure(b,f):
 if f>=7371:return
 x=cal(f);u=prog(f,7317,7338);g=round(140-29*u)
 z=layer()
 for sign in [1,-1]:
  y=300-sign*g+(11 if sign==1 else 0)
  # The gripping lips descend as the throat tightens.
  ink(z,jaw(sign),1,x-368,y-(55 if sign==1 else 8))
  for k in range(3):
   ln(z,[x-272+k*49,y-25*sign,x-248+k*49,y-25*sign],OCH,2)
 put(z,brass(53,366,True),x,161)
 for j in range(42):
  y=168+j*8;ln(z,[x+7,y,x+21+9*(j%5==0),y],IND,2)
  if j%5==0:tx(z,x+39,y,str(j//5),12)
 for j in [0,1]:
  y=174 if j==0 else 410
  put(z,brass(82,51),x-13,y);bolt(z,x+6,y+23,10);bolt(z,x+50,y+23,10)
 # force gauge, lead screw, travelling ratchet and contact pad
 for j in range(9):
  xx=x+52+j*8;ln(z,[xx,308,xx+8,290],N,5);ln(z,[xx,306,xx+8,292],W,2)
 cx=x+156
 for r,c in [(64,IND),(60,'#bc8652'),(56,LIT),(53,N),(49,'#efe1c0')]:disc(z,cx,300,r,c)
 axis(z,cx,300,46,140,402,5,N,5,11)
 a=149+208*u-196*prog(f,7346,7367)
 ln(z,[(cx,300),polar(cx,300,39,a)],OCH,4);bolt(z,cx,300,8)
 tx(z,cx,331,'HOLD',14)
 box(z,x,277,32,48,IND);box(z,x+1,281,6,39,BR)
 for j in range(5):ln(z,[x+12,284+j*8,x+23,284+j*8],W)
 if f<=7354 and x<976:
  box(z,x+70,187,201,39,N);tx(z,x+170,206,'LOCK_FRAME',24,LIT if f%8<5 else W)
 shadow(b,z,7,9);ink(b,z)
def d(f):
 b=field(f);foliage(b,f);pressure(b,f);loose(b,f)
 t=prog(f,7338,7341);r=prog(f,7370,7384)
 x=round(790-20*t+min(460,cal(f)-770)*int(f>=7347)-440*r)
 y=round(420-120*t+120*r)
 arrow(b,x,y,round(16+74*t-150*r),1.19)
 furniture(b,f,'d','BLOOM_LAB')
 # A single pressure-sensitive line. Future words have registration marks only.
 box(b,44,58,1190,92,'#f4e9d6',IND,2)
 ln(b,[46,146,1232,146],OCH,2)
 for k in range(7):ln(b,[56+k*21,136,66+k*21,136],S)
 for j,t0 in enumerate([7323,7330,7337]):
  if f>=t0:txt(b,63 if j<2 else 116,87 if j==0 else 117,["You're","the","only"][j],25,IND if j<2 else PLUM)
 x0=204;h=62
 dist=5-3*prog(f,7318,7338)+5*prog(f,7347,7370)+2*prog(f,7371,7397)
 for i,(start,s,c) in enumerate([(7350,'PERFECT',V),(7376,'FLOWER','#ddadff'),(7396,'FOR',G),(7408,'ME',G)]):
  dx=round(h*.72+dist);width=dx*len(s)
  if f>=start:
   logotype(b,x0,72-round(4*sin(pi*prog(f,start,start+6))),s,h,dist,c)
  else:
   for k in range(len(s)):
    u=x0+k*dx;ln(b,[u,125,u,133,u+dx-10,133,u+dx-10,125],MIST)
    diamond(b,u+dx//2-4,94,3,T)
  x0+=width+17
 return b

