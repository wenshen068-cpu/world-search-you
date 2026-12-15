from bloom import *
import hem
from crown import rest,portrait,deform
X,Y0=438,151
def sky(b,f):
 t=prog(f,7421,7455)*(1-prog(f,7606,7623))
 if not t:return
 z=layer()
 for r in [208,211,237,304,307,440,516]:
  dot(z,674,383,r,None,B)
  for a in range(0,360,3):
   ln(z,[polar(674,383,r,a),polar(674,383,r+(11 if a%15==0 else 4),a)],B)
 for x in range(110,1240,90):ln(z,[x,80,x,641],S)
 for i in range(53):
  x=95+(163*i)%1080;y=105+(i*137)%500
  dot(z,x,y,2,U)
  if i%4==0:ln(z,[x-6,y,x+6,y],U);ln(z,[x,y-6,x,y+6],U)
 for i in range(25):
  x=738+19*i;ln(z,[x,617-x*.5,x+14,610-x*.5],N,3)
 for x in [814,1061]:
  y=round(617-x*.5)
  dot(z,x,y,7,N);dot(z,x,y,13,None,N,2)
  for a in range(0,360,90):ln(z,[(x,y),polar(x,y,24,a)],N,2)
 soften(b,z,.12*t)
def goldlock(b,f):
 t=prog(f,7455,7477)*(1-prog(f,7534,7541))
 if t:
  z=layer();gap=seq(f,7529,0,7531,-2,7534,6)
  lock73(z,178,174,gap,f in (7476,7533));soften(b,z,t)
def approach(f):
 if f<7486:
  t=prog(f,7420,7455);return round(790-50*t),round(420-200*t),round(-58-32*t)
 if f<=7540:
  t=prog(f,7486,7522);return round(740-475*t),round(220-31*t-89*sin(pi*t)),round(-90+45*t)
 t=prog(f,7540,7575);q=.64*prog(f,7576,7592)+.36*min(1,max(0,(f-7576)/16))
 return round(265+381*t-26*q),round(189+31*t-87*sin(pi*t)-45*t*(1-q))-int(7588<=f<7592)*2,round(-45-90*t)
def warm(b,f):
 sky(b,f)
 u=prog(f,7421,7455);v=prog(f,7605,7626)
 dx=round(-6*(1-prog(f,7576,7592)))
 if f<=7455:
  z=layer();free(z,7420);soften(b,z,1-u)
 if u and not v==1:
  z=layer();put(z,palm(),449+dx,170)
  if f>=7541:
   for i,p in enumerate(channels()):
    a=prog(f,7540,7576+i%3*3);n=round(42+86*a)
    pts=[(x+dx,y) for x,y in p[42:n]]
    if len(pts)>1:
     for w,c in [(6,'#aa6029'),(4,'#eba134'),(1,'#fff7b6')]:ln(z,pts,c,w)
     for x,y in pts[11::24]:
      dot(z,x,y,4,Q,A);dot(z,x,y,1,W)
     dot(z,*pts[-1],4,'#ffd259',A)
     if i==1 and f>=7576:ln(z,[pts[-1],(620+dx,220)],Q,3)
  if u<1 or v:
   r=round((1-v)*460*u);cx,cy=(620,220) if v else (680,440)
   mask=I.new('L',b.size);dot(mask,cx,cy,r,255)
   z.putalpha(I.fromarray(cv.bitwise_and(np.asarray(mask),np.asarray(z.getchannel('A')))))
  soften(b,z,1-v)
 goldlock(b,f)
 if 7592<=f<=7608:
  t=prog(f,7591,7609);r=round(7+55*t)
  for a in range(0,360,12):dot(b,*polar(620,220,r,a),max(1,round(3-2*t)),Q)
  if f<7603:dot(b,620,220,round(r*.64),None,'#dc9239',2)
 if f<7606:arrow(b,*approach(f),.91 if 7530<=f<=7532 else 1)
 else:
  # Contact turns into the lifted end of the original strand, still at print scale.
  a=31.8*prog(f,7606,7638);strand,_=deform(a,0)
  put(b,strand,X+round(64*(1-v)),Y0+round(43*(1-v)))
  arrow(b,620+round(223*v),220+round(118*v),-135+round(105*v))
def grating(b,f):
 t=prog(f,7626,7642)*(1-prog(f,7726,7743))
 if not t:return
 d=ID.Draw(b,'RGBA');k=tick(f,7653);q=prog(f,7663,7680)
 for x in range(348,1100,10):
  d.line([x,100,x,548],(72,48,91,round(28*t)),4)
 if q>=1:return
 dx,dy=sheet(f)
 for x in range(389,1100,10):
  a=x+dx;d.line([a,100+dy,a-450*tan(radians(5.2)),550+dy],(54,39,86,round(34*t)),4)
 d.line([1040+dx,550+dy,1100+dx,550+dy,1100+dx,490+dy],(62,55,78,round(200*t)),3)
 poly(b,[(1077+dx,550+dy),(1100+dx,527+dy),(1100+dx,550+dy)],H,U,2)
def sheet(f):
 q=prog(f,7663,7680);return round(765*q)+seq(min(7660,tick(f,7653)),7653,0,7658,6),round(580*q)
def strength(f):
 return np.interp(f,[7704,7713,7731,7732,7733,7735,7738,7741],[0,.08,.08,.69,1.2,.88,1.035,1.])
def wick(f):
 t=strength(f);x=X+208;y=Y0+39
 return [(x,y),(x+6,y-6-7*t),(x+14,y-9-14*t),(x+22,y-9-17*t),(x+30,y-6-12*t)]
def short(b,f):
 p=curve(wick(f))
 def painting(d,s):
  for dy,width,c in [(0,9,N),(0,6,'#7032ad'),(-1,4,'#ab4af3'),(-2,1,'#ffc7ff')]:
   for i,((x,y),(u,v)) in enumerate(zip(p,p[1:])):
    xx=round((x-X-195)*s);yy=round((y-Y0+dy)*s)
    d.line([xx,yy,round((u-X-195)*s),round((v-Y0+dy)*s)],c,max(1,round(width*s*(1-(i/31)**2))))
 fx.aa(b,X+195,Y0,62,57,painting)
def pro(f):
 u=prog(f,7725,7741);v=prog(f,7743,7750)
 return round(1425-448*u-906*v),round(259+588*v)
def measure(b,f):
 x,y=pro(f)
 for r,c,w in [(158,N,29),(158,'#94622f',25),(158,'#ddb368',20),(149,W,2),(166,'#fff5cc',2)]:
  ID.Draw(b).arc((x-r,y-r,x+r,y+r),180,360,c,w)
 for a in range(180,361,2):
  ln(b,[polar(x,y,152,a),polar(x,y,136 if a%10==0 else 145,a)],N,2 if a%10==0 else 1)
  if a%30==0 and 180<a<360:tx(b,*polar(x,y,116,a),360-a,16)
 rail(b,x-168,y,336,31,False)
 for j in [-145,0,145]:fx.rivet(b,x+j,y+16,7)
 ln(b,[x,y,x-76,y-97],A,3);dot(b,x,y,10,Q,N,2)
def hairtip(f):
 if f<7683:
  u=prog(f,7640,7660);dx,dy=sheet(f)
  return round(843+250*u+min(137,dx)),round(338+207*u+min(107,dy)),round(-30+73*u)
 if f<7738:
  x,y=wick(f)[3];u=prog(f,7682,7709)
  return round(1230+(x-1230)*u),round(652+(y+4-652)*u-170*sin(pi*u)),round(43-108*u)
 x,y=pro(f);u=prog(f,7737,7743);t=prog(f,7746,7752)
 return round(668+(x-145-668)*u+446*t),round(177+(y+16-177)*u-410*t),round(-65+118*u-104*t)
def profile(b,f):
 grating(b,f)
 if 7726<=f<=7750:measure(b,f)
 if f<=7652:
  z=layer();t=prog(f,7627,7652)
  for j in range(16):
   for i in range(27):
    k=1-((i-13)/13)**2-((j-8)/8)**2
    if k>0:dot(z,88+9*i+round(60*t),235+j*9-round(38*t),round(1+k*2),F)
  soften(b,z,sin(pi*t)*.75)
 under=b.crop(hem.ROI)
 t=prog(f,7626,7639)
 a=float(np.interp(f,[7626,7638,7641,7645,7649],[31.8*prog(7626,7606,7638),31.8,36,30,31.8]))
 if a==31.8:put(b,rest(),X,Y0)
 else:
  z=layer();put(z,portrait(),X,Y0);soften(b,z,t)
  put(b,deform(a,0)[0],X,Y0)
 hem.release(b,under)
 if f>=7639:short(b,f)

 if 7726<=f<=7765:
  q=prog(f,7726,7732)-prog(f,7762,7765)
  z=layer();box(z,384,585,512,65,PAPER,N,2);ln(z,[389,643,891,643],U,2)
  if f<=7745:
   tx(z,640,617,'DOUBLE-CHECK MEMORY',29,J)
   for i in [413,867]:dot(z,i,617,15,G,N,2);dot(z,i,617,9,None,B,2)
  else:
   h=round(54*prog(f,7745,7750));a=I.new('RGB',(500,54),N)
   tx(a,250,27,'NO_CORRECTION',56,W)
   put(z,a.resize((500,h),L),390,617-h//2)
  soften(b,z,q)
 arrow(b,*hairtip(f))






