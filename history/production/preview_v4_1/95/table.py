from puppy import *
stain=tuple(json.loads(Path('anchors.json').read_text())['P_STAIN_SCREEN_XY'])
def zoom(f):return prog(f,8499,8566)
def angle(f):return -4.5 if f>=8460 else 0
def sway(f):return [0,1,3,4,4,2,1,0][f-8653] if 8653<=f<=8660 else 0
def Y(x,f):return round(318+tan(radians(angle(f)))*(x-1019)+zoom(f)*146)
def leg(b,x,y,h,short=False,rear=False,fold=0):
 c='#887990' if rear else '#65577d';bot=y+h
 x2=x+fold
 poly(b,[(x-21,y),(x+20,y),(x2+14,bot),(x2-15,bot)],c,N,2)
 poly(b,[(x+19,y),(x+7,y),(x2+7,bot),(x2+13,bot)],T if rear else W,N)
 for i in range(10,h-10,7):
  t=x+round(i*fold/h);ln(b,[t-12,y+i-5,t,y+i],B,2)
 box(b,x2-17,bot-12,34,12,N);box(b,x2-15,bot-6,30,4,G if short else F)
 fx.rivet(b,x+round(fold*47/h)-6,y+47,4)
 if short:
  rail(b,x2-18,bot-32,36,28);box(b,x2-17,bot-29,34,21,B,N)
  poly(b,[polar(x2,bot-18,10 if j%2==0 else 3,45*j) for j in range(8)],'#ffbf51',N)
def wood(b,f):
 q=zoom(f);left=239;right=1076+round(q*491)
 # II-1a: 260/970 front feet, 338/1048 rear, extents 203..1040. Paper alone reverses.
 def strip(u,v):return [(left,Y(left,f)+u),(right,Y(right,f)+u),(right,Y(right,f)+v),(left,Y(left,f)+v)]
 for i,h in [(338,260),(1048,204)]:
  x=1279-i;leg(b,x,Y(x,f)-53,h,False,True)
 for i,h in [(260,259),(970,191)]:
  x=1279-i;leg(b,x,Y(x,f),h,i==970,False,seq(f,8459,0,8460,7,8463,35,8467,23,8470,27) if i==970 else 0)
 a=round(78+q*44);h=round(53+q*138)
 poly(b,[(left-a,Y(left,f)-h),(right-a,Y(right,f)-h),(right,Y(right,f)),(left,Y(left,f))],'#bdb1ab',N,3)
 for i in range(1,h,4):
  v=i/h;x=left-round(a*v)
  ln(b,[(x+j,Y(left+j,f)-i+2*sin(j*.018+i*.2)*sin(pi*v)) for j in range(5,right-left-4,8)],['#d6c6b8','#9d8584','#d8cbba'][i%3])
 for i in range(13,right-left-5,36):
  ln(b,[left+i,Y(left+i,f),left+i-a,Y(left+i,f)-h],S)
 poly(b,[(left-a,Y(left,f)-h),(left,Y(left,f)),(left,Y(left,f)+32),(left-a,Y(left,f)-h+32)],B,N,2)
 poly(b,strip(0,32),'#e5dacc',N,3)
 for j in range(6):
  ln(b,[(x,Y(x,f)+16+8*sin((x+j*5)*.063)) for x in range(left,right,3)],S if j%2 else F)
 ln(b,[left+1,Y(left,f)+2,right,Y(right,f)+2],W,2)
 for x in [309,1019]:
  rail(b,x-29,Y(x,f),58,32)
  for k in [-16,16]:fx.rivet(b,x+k,Y(x,f)+16,6)
 if f<=8499:
  # arc which registers the 4.5 degree tilt against the pre-impact horizon
  for x in range(178,1123,16):ln(b,[x,318,x+6,318],F)
  for j in range(0,10):
   ln(b,[polar(1019,318,819,180-j*.5),polar(1019,318,835 if j%3==0 else 825,180-j*.5)],B,2)
  dot(b,187,Y(187,f),5,U)
def mass(f):
 if f<8475:x=805
 elif f<=8498:x=round(805-2.8*(f-8475)-.209*(f-8475)**2)
 else:x=seq(f,8498,630,8510,523,8530,415,8546,356,8566,254,8573,244,8580,247,8583,247,8592,276,8605,304)
 s=.155+.41*zoom(f)
 shake=(-1 if int((f-8583)*.4)%2 else 1) if 8583<=f<=8605 else 0
 x+=shake
 y=Y(x,f)-round(226*s)-4+shake
 return x,y,s
@lru_cache(1)
def sphere():
 a=art('whole_skin').copy();a.alpha_composite(art('whole_dots'))
 return a
def fruit(b,f):
 x,y,s=mass(f)
 oval(b,x-5,y+round(220*s),round(190*s),round(23*s),'#665459')
 if f<8567:
  z=(sphere() if f<8530 else art('whole')).crop((340,60,940,660))
  a=15*max(0,f-8475) if f<8530 else 0
  if f>=8530:a=15*(f-8530) if f<=8554 else 21*sin(pi*(f-8554)/12)*(1-prog(f,8554,8566))
  z=z.rotate(a,resample=I.Resampling.BICUBIC)
  # Track the rind tangent, never the stem. Compress stem on the underside of a roll.
  if f>=8530 and 90<a%360<270:
   mask=I.new('L',z.size)
   ID.Draw(mask).ellipse((42,31,558,538),255)
   z.putalpha(I.fromarray(cv.bitwise_and(np.asarray(z.getchannel('A')),np.asarray(mask))))
  z=scaled(z,s)
  extent=z.getchannel('A').point(lambda r:255 if r>100 else 0).getbbox()[3]-z.height//2
  put(b,z,x-z.width/2,y-z.height/2+round(223*s)-extent)
  if 8478<=f<8566:
   for i in range(3):
    t=round(260*s);u=x+t+14*i;v=y+(i-1)*t*.44
    ln(b,[u,v,u+36+i*22,v-(36+i*22)*.0787],B if i==1 else S,2)
 elif f<8627:
  depth=1+sum(f>=i for i in [8590,8598,8605])
  z=art('dent_'+str(depth)).copy()
  if f>=8606:
   ID.Draw(z).arc((749,259,831,354),138,212,'#fffefa',6)
  if f>=8621:
   v=art('dent_drop').crop((760,289,835,370))
   z.alpha_composite(v.resize((75,round(81*(f-8620)/6)),L),(760,289))
  stretch=round(13*prog(f,8583,8605))
  z=z.resize((round(1280*s)+stretch,round(720*s)),L)
  put(b,z,x-z.width//2,y-z.height//2)
 else:
  u=prog(f,8626,8631)
  # 2 separately timed plates. Left spray expands from the split seam.
  z=art('burst_juice').crop((74,120,512,529));r=seq(f,8627,64,8629,108,8633,98,8636,100)/100
  z=scaled(z,s*r*.814);put(b,z,x-128*s-z.width,y-12-z.height*.54)
  a=art('burst_skin').copy()
  for n in ['dots','calyx','split']:a.alpha_composite(art('burst_'+n))
  a=a.crop((375,120,848,610))
  w=round(a.width*s*(1+.13*u));h=round(a.height*s*(1.24-.27*u))
  # hold bottom edge; dent contact is now uncovered
  put(b,a.resize((w,h),L),x-w*.64,y+242*s-h)
  for i,(dx,dy) in enumerate([(-110,-117),(-222,-159),(-60,-194),(-208,78),(-122,57),(-137,-88),(-232,-30)]):
   v=prog(f,8626,8631+i%4)
   px=x-72+round(dx*v*.875);py=y+22+round(dy*v+53*prog(f,8631,8646))
   dot(b,px,py,5+i%4,'#ed672f',A);dot(b,px-1,py-2,2,'#fbd79e')
def tip(f):
 x,y,s=mass(min(f,8626))
 if f<8566:
  return (seq(f,8481,563,8498,354,8500,354,8502,359,8510,660,8522,683,8545,600,8557,508,8566,382),
    seq(f,8481,472,8498,553,8500,553,8502,550,8514,318,8520,258,8545,253,8558,307,8566,356))
 if f<8637:
  mark=seq(f,8566,225,8567,213,8589,213,8590,195,8597,195,8598,177,8604,177,8605,159)
  return x+round(mark*s+3*prog(f,8583,8605)),y-round(s*63)
 if f<=8652:
  i,j=tip(8636);u=1-(1-(f-8636)/16)**2.6
  return round(i+(1136-i)*u),round(j-277*u-51*sin(pi*u))
 if f<=8688:
  return seq(f,8671,1136,8675,1184,8681,1256,8683,1226),seq(f,8671,tip(8652)[1],8675,139,8681,160,8683,166)
 q=prog(f,8690,8710)
 return round(1226-586*q),round(166+194*q+40*sin(pi*q))
def goldrule(b,f):
 x=seq(f,8668,1282,8671,1184,8675,1184,8681,1256,8682,1282)
 if x>1279:return
 y=seq(f,8669,139,8675,139,8681,160)
 for w,c in [(21,N),(17,'#99642e'),(11,Q),(3,'#fff3bc')]:
  ln(b,[x+8,y,1300,y+58],c,w);ln(b,[x+8,y,1300,y-56],c,w)
 dot(b,x+13,y,13,Q,N,2);fx.rivet(b,x+13,y,6)
def selection(b,f):
 x,y=tip(8636);r,t=tip(min(f,8652))
 p=[(x,y),(x+9,t+19),(r,t),(r-4,y-16),(x,y)]
 ID.Draw(b,'RGBA').polygon(p,(68,87,161,35))
 for a,d in zip(p,p[1:]):
  count=max(1,round(hypot(d[0]-a[0],d[1]-a[1])/14))
  for i in range(count):
   ln(b,[(round(a[0]+(d[0]-a[0])*k/count),round(a[1]+(d[1]-a[1])*k/count)) for k in (i,i+.61)],N,3)
 for a,d in p:box(b,a-4,d-4,9,9,W,N,2)
def seed(b,f):
 if not 8627<=f<=8694:return
 x,y=stain
 if f<8636:
  q=prog(f,8626,8636)
  x=round(199+(x-199)*q);y=round(367+(y-367)*q-125*sin(pi*q))
 s=round(11+28*prog(f,8627,8636))
 a=art('seed').crop((458,175,835,548)).resize((s,s),L)
 inkshadow(b,a,x-s//2,y-s//2,3)
def chase(b,f):
 if f<8709:
  z=old.copy();wood(z,f);fruit(z,f)
  if f<8695:put(b,z,sway(f),0)
  else:
   # Hard-edged line screen withdrawal, from the lower corners
   k=f-8694
   m=I.new('L',b.size)
   for y in range(0,720,14):
    h=round(14*(1-prog(k,1+4*sin(y*.008),14)))
    if h:box(m,0,y,1280,h,255)
   b.paste(z,(0,0),m)
 if f<=8565:register(b,f)
 if f<8482:dog_c(b,f);return
 if 8637<=f<=8687:selection(b,f)
 if 8669<=f<=8682:goldrule(b,f)
 seed(b,f)
 x,y=tip(f)
 a=seq(f,8482,-19,8498,-138,8500,-138,8506,42,8515,24,8535,-45,8566,-57,8636,-57,8641,46,8652,56,8671,56,8675,89,8683,83,8689,83,8710,-22)
 if f==8688:dot(b,x,y,18,None,C,3)
 arrow(b,x,y,a,(.99 if 8567<=f<8653 or f==8688 else 1.027) if f<=8688 else 1.027-.197*prog(f,8689,8710))
def register(b,f):
 # Pivot-driven angle index and three pressure pins on a hinged measuring arm.
 u=prog(f,8416,8428)*(1-prog(f,8499,8512))
 if u:
  a=I.new('RGBA',b.size);x,y=309,318
  r=round(151*u)
  for n in [0,6,16]:
   ID.Draw(a).arc((x-r+n,y-r+n,x+r-n,y+r-n),186,358,B if n==0 else F,2) if r>n else None
  if r>25:
   for i in range(51):
    k=190+i*3.2
    ln(a,[polar(x,y,r-7,k),polar(x,y,r-(22 if i%5==0 else 13),k)],B,2 if i%5==0 else 1)
  if u>.8:
   d=sum(f>=i for i in [8430,8443,8456])
   for i in range(3):
    dot(a,281+28*i,214,9,G if i<d else W,N,2);dot(a,281+28*i,214,4,C if i<d else F)
   tx(a,x,246,'-4.5°' if f>=8460 else '0.0°',24,N)
   for k in (-1,1):ln(a,[x+52*k,246,x+71*k,246],B,2)
   t=seq(f,8459,270,8460,309,8462,324,8466,311,8469,315)
   ln(a,[polar(x,y,r-22,t),polar(x,y,r+8,t)],A,4);dot(a,*polar(x,y,r+8,t),5,A)
   s=round(451*prog(f,8425,8430));h=169
   for j in (-3,3):ln(a,[463,h+j,463+s,h+j],F)
   if s:
    for j in range(466,463+s,9):ln(a,[j,h+3,j,h+(14 if (j-466)%45==0 else 7)],B)
    for j,t0 in enumerate([8430,8443,8456]):
     if f>=t0:
      h0=seq(f,t0,23,t0+2,50,t0+6,24,t0+10,12)
      v=514+j*140;ln(a,[(v-44,h),(v-10,h),(v,h-h0),(v+10,h+8),(v+19,h),(v+44,h)],C if j!=2 else U,3)
      dot(a,v,h-h0,4,N)
  a.putalpha(a.getchannel('A').point(lambda k:round(k*u)))
  put(b,a.crop((0,0,960,263)),0,0)
 if 8482<=f<=8558:
  x,y,s=mass(f)
  q=prog(f,8481,8492)*(1-prog(f,8547,8559))
  r=round(272*s);j=round(30*q)
  if j>0:
   for k in [-1,1]:ln(b,[(x+k*r,y-r+j),(x+k*r,y-r),(x+k*(r-j),y-r)],C,2)
   for i in range(-2,3):ln(b,[x+i*7,y-r-4,x+i*7,y-r-4-(j//2 if i==0 else j//4)],C,2)



