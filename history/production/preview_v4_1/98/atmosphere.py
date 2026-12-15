from stage import *
@lru_cache(1)
def music():
 raw=sp.check_output(['ffmpeg','-v','error','-i',str(song),'-ar','44100','-ac','1','-f','f32le','-'])
 a=np.frombuffer(raw,'<f4')[7915*1470:8273*1470].reshape(-1,1470)
 rms=np.sqrt((a*a).mean(1))
 return np.clip((np.convolve(rms,[.1,.2,.4,.2,.1],'same')-.08)/.31,0,1)
def spin(b,n):
 a=seq(n,7915,0,7921,45,7925,45,7932,90,7936,90,7948,0)
 x,y=124,123
 ln(b,[polar(x,y,14,a+133),polar(x,y,9,a),polar(x,y,14,a-133)],PLUM,5)
def skyprint(b,n,o):
 z=layer();q=prog(n,7914,7949)*(1-prog(n,8150,8218))
 if not q:return
 # Planetarium engravings in two paper depths, sweeping through a wide sky.
 x=round(392+o*.54);y=385
 for i,r in enumerate([122,154,159,210,232,258,260,323,380,457,571,636]):
  arc(z,x,y,r,197,349,PLUM,1)
  arc(z,x,y,r,9,167,PLUM,1)
  for j in range(5 if i%3==1 else 0,355,2 if i%3==1 else 20):
   xx,yy=polar(x,y,r,j)
   if 96<yy<600:ln(z,[(xx,yy),polar(x,y,r-(11 if j%10==5 else 5),j)],B)
 for a in range(-90,86,15):
  r=radians(a+12+n*.007);u,v=sin(r),cos(r)
  ln(z,[(x+520*u*cos(t)+130*v*sin(t),y+520*v*cos(t)-130*u*sin(t)) for t in np.linspace(0,2*pi,182)],B)
 for i in range(136):
  xx=round((i*367+61+o*.39)%1280);yy=(201*i**2+17*i)%474+112
  if i%13==0:star(z,xx,yy,8,IND)
  else:disc(z,xx,yy,1 if i%7 else 2,IND)
 ink(b,z.crop((58,93,1222,613)),q*.14,58,93)
 nodes=[(103,263),(168,248),(203,199),(261,222),(291,197),(429,261),(527,165),(706,264),(792,206),(842,230),(947,177),(979,155)]
 for sign in [1,-1]:
  shift=round(o*.64)
  pts=[(v+shift,yy if sign==1 else 717-yy+round(14*sin(k))) for k,(v,yy) in enumerate(nodes)]
  z=layer()
  for i,(x,y) in enumerate(pts):
   if i:ln(z,[pts[i-1],(x,y)],PLUM)
   size=round((6+2*cos(.061*n+.71*i))*(1 if i%3==0 else .66))
   disc(z,x,y,size,W,PLUM);star(z,x,y,1.45*size,IND)
   if i in (4,8):
    disc(z,x,y,13,None,PLUM);disc(z,x,y,16,None,PLUM)
    ln(z,[x-20,y,x+20,y],DUSK);ln(z,[x,y-20,x,y+20],DUSK)
  ink(b,z.crop((61,94,1220,610)),q*(.36 if sign==1 else .21),61,94)
@lru_cache(1)
def scroll():
 z=I.new('RGBA',(1960,190));b=95
 for dy,col in [(-28,W),(-27,PLUM),(-23,MIST),(23,MIST),(27,PLUM),(28,W)]:
  ln(z,[0,b+dy,1959,b+dy],col)
 for i in range(391):
  x=i*5;h=19 if i%10==0 else 12 if i%5==0 else 6 if i%2==0 else 4
  for sign in [-1,1]:
   ln(z,[x,b+sign*25,x,b+sign*(25-h)],IND if i%5==0 else S,1)
   if i%20==0:
    ln(z,[x,b+sign*27,x,b+sign*34],B)
    if sign==1:tx(z,x,b+47,f'{(i//2+120)%360:03d}',14,J)
   if i%10==0:diamond(z,x,b,3,PLUM)
  if i%50==0:
   for r in [7,10]:disc(z,x,b,r,W,U)
   star(z,x,b,8,U)
 for k,word in enumerate(['Ne','O₂','N₂','Ar','Kr','Xe','He']):
  x=250+250*k
  if k==3:continue
  tx(z,x,b-50,word.replace('₂','2'),17,B)
  ln(z,[x-18,b-38,x+18,b-38],S)
 return z
def armature(b,x,y,n,pulse):
 # Same 216 px lens construction and four pivots as I-1a.
 roller=round(136+13*prog(n,8040,8060))
 for sign in [-1,1]:
  cx=x+sign*roller;cy=y+6
  for k,c in [(16,IND),(11,'#a79e95'),(6,W),(2,'#75675b')]:
   ln(b,[(x+sign*82,y+55),(cx,cy+31),(cx,cy)],c,k)
  put(b,brass(54,45),cx-27,cy-25)
  for r,c in [(22,IND),(20,'#8d744f'),(18,'#fbe2ab'),(15,N),(13,T)]:disc(b,cx,cy,r,c)
  for j in range(10):
   a=j*36+round(n*3 if n<8059 else 8059*3)+sign*round(pulse*2)
   ln(b,[polar(cx,cy,17,a),polar(cx,cy,20,a)],IND,2)
  bolt(b,cx,cy,8)
def optic(b,x,y,n,pulse):
 # A local optical print with magnified divisions, fixed reticle and paired glare arcs.
 for r,c in [(111,IND),(108,W),(105,IND),(102,'#bda47f'),(98,W),(89,IND),(87,PLUM),(86,IND)]:
  disc(b,x,y,r,c)
 axis(b,x,y,97,0,360,4,IND,4,8)
 for a in [45,135,225,315]:
  bolt(b,*polar(x,y,96,a),6);arc(b,x,y,103,a+10,a+52,BR,2)
 arc(b,x,y,101,185,285,U,2)
 z=fx.stock(168,168,[245,235,215],14,2.4)
 for j in range(-8,9):
  xx=84+j*11
  ln(z,[xx,105,xx,115+9*int(j%5==0)],DUSK,2)
 for k in [29,104,133]:ln(z,[0,k,167,k],S)
 for j in range(5):
  arc(z,84,84,71-j,193,240,W,2);arc(z,84,84,76-j,9,57,'#d9cbac',2)
 disc(z,84,84,80,None,S)
 tx(z,84,46,'Ar',24,TEAL)
 tx(z,84,81,'0.934%',34,IND)
 diamond(z,84,126,5,PLUM)
 star(z,34,44,round(5+pulse*5),W)
 mask=I.new('L',z.size);disc(mask,84,84,84,255)
 b.paste(z,(x-84,y-84),mask)
def spectral(b,n,cx,pulse):
 # Graphical band illustration, not calibrated laboratory spectroscopy.
 z=layer();q=prog(n,8040,8055)*(1-prog(n,8141,8151))
 w=round(404*q);x=195
 if w>3:
  box(z,x,277,404,82,'#ddd5ca',IND,2)
  box(z,x+6,283,392,70,'#faf0dc',S)
  for j in range(134):
   xx=x+4+j*3
   if j%2==0:ln(z,[xx,287,xx,291+5*(j%10==0)],B)
   ln(z,[xx,345,xx,348],S)
  for i,p in enumerate([.039,.088,.109,.174,.223,.341,.422,.486,.506,.534,.584,.67,.742,.755,.812,.904,.946]):
   xx=x+10+round(p*382);h=round(8+(.5+.5*sin(i*11.26))*(23+11*pulse))
   c=[PLUM,'#9e65bc',TEAL,'#c57041'][i%4]
   ln(z,[xx,343-h,xx,343],c,2+i%2)
   if i%4==0:ln(z,[xx+4,343-h+3,xx+4,343],c)
  tx(z,x+57,262,'700 nm',16,B);tx(z,x+343,262,'850 nm',16,B)
  a=x+round(13+377*((n-8040)/111));ln(z,[a,277,a,359],U,2)
  ink(b,z.crop((x,244,x+w,360)),1,x,244)
def cartridge(b,n,x,pulse):
 q=prog(n,8039,8055)*(1-prog(n,8141,8151))
 z=layer();y=360
 for sign in [-1,1]:
  ln(z,[x+sign*96,282,x+sign*126,255,x+sign*197,255],DUSK,2)
  diamond(z,x+sign*197,255,5,U)
 armature(z,x,y,n,pulse);optic(z,x,y,n,pulse)
 w=max(2,round(111*q))
 cut=z.crop((x-203,243,x+204,475)).resize((round(406*(.17+.83*q)),232),L)
 ink(b,cut,q,x-cut.width//2,243)
 box(b,309,512,661,48,PAPER)
 for yy in (512,559):ln(b,[309,yy,970,yy],S)
 tx(b,640,535,'ATMOS_RATIO: 0.934% // CHAMBER: Ar-18',26,IND)
 for u in [310,970]:diamond(b,u,536,6,TEAL)
 arrow(b,round(239+35*q),round(624-74*q),54,max(.1,q))
def legs(b,n):
 t=prog(n,8150,8270);y=round(360+160*t)
 edge(b,n)
 h=round(105*prog(n,8200,8268))
 if h<4:return
 z=layer()
 for x in [210,1070]:
  for j in range(6):
   ln(z,[(x-5+j*2+sin(k*.14+j)*1.3,y+k) for k in range(3,h)],'#925d42')
  if h>26:
   put(z,brass(36,24),x-18,y+2);bolt(z,x,y+13,7)
   v=1 if x==210 else -1
   poly(z,[(x+v*8,y+4),(x+v*57,y+4),(x+v*8,y+42)],'#d9bd90',IND,2)
   poly(z,[(x+v*15,y+9),(x+v*39,y+9),(x+v*15,y+26)],PAPER,IND,1)
 for x in range(0,1280,143):
  ln(z,[(x+i,y+5+2*sin(i*.041+x)) for i in range(126)],'#ac8966')
 ink(b,z,1-prog(n,8257,8270))
def j(n):
 pulse=float(music()[n-7915]);b=field(n,True)
 t=prog(n,8150,8270)
 offset=round((n-7915)*.78+2*sin((n-7915)*.021))
 skyprint(b,n,offset)
 if n<8151:ln(b,[0,360,1279,360],IND)
 else:legs(b,n)
 if n<8200:
  q=prog(n,7914,7949)*(1-prog(n,8150,8200));y=round(360+160*t)
  x=-347+offset;u=x+1000
  rail=scroll().crop((44-x,0,1236-x,190))
  # Guard small type from the edge of the travelling aperture.
  for k in range(7):
   v=x+250+250*k
   if not 73<v<1206 or (8040<=n<=8150 and (v<625 or abs(v-u)<224)):
    box(rail,v-44-24,28,48,33,(0,0,0,0))
  for k in range(20):
   v=x+100*k
   if not 69<v<1211:box(rail,v-44-19,129,38,32,(0,0,0,0))
  ink(b,rail,q,44,y-95)
  if n<8151:
   spin(b,n)
   if n<8040:diamond(b,u,y,round(5+4*pulse),TEAL,IND)
  if 7960<=n<=8020:
   box(b,419,636,442,27,N);tx(b,640,649,'PRIOR // ISOLATION (0016)',24,W)
   for v in (419,857):box(b,v,636,4,27,G)
  if 8040<=n<=8150:
   spectral(b,n,u,pulse);cartridge(b,n,round(u+235*(1-prog(n,8040,8058))),pulse)
 if n<=8270:
  furniture(b,n,'j','ORBIT')
  if n>=8257:b=I.blend(b,end(n),prog(n,8257,8270))
 else:b=end(n)
 return b

