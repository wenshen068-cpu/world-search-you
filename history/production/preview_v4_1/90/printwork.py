from ui import *
parts=json.loads(Path('parts/map.json').read_text())
@lru_cache(None)
def group(which):
 layers={'finger':['left_cuff','index'],'cradle':['right_cuff_R37','cradle'],'sleeper':['behind_leg','tail_under','curl','ear_far_V','ear_near_V','nose_V','folded_V'],'paw':['loose','heart_toes','front_V'],'over':['fingertips']}
 a=I.new('RGBA',(1774,887))
 for n in layers[which]:
  x,y,*_=parts[n];a.alpha_composite(I.open('parts/'+n+'.png').convert('RGBA'),(x,y))
 x,y,u,v=a.getbbox()
 return a.crop((x,y,u,v)),x-727,y-454
def printpart(b,name,x,y,s,dx=0,dy=0,rot=0,trim=0):
 z,u,v=group(name)
 if trim:
  z=z.crop((0,0,trim,z.height))
  a=np.asarray(z).copy();yy,xx=np.mgrid[:z.height,:z.width]
  a[:,:,3]*=(xx<trim-65)|(((xx-trim+65)/64)**2+((yy-86)/54)**2<1)
  z=I.fromarray(a)
 if rot:
  z=z.crop((0,0,z.width,413))
 w,h=round(z.width*s),round(z.height*s)
 if not rot:
  x0=round(x+dx+u*s);y0=round(y+dy+v*s)
  if y0>=b.height or y0+h<0:return
  b.alpha_composite(z.resize((w,h),L),(x0,y0))
 else:
  c=cos(radians(rot))*s;d=sin(radians(rot))*s
  mat=np.array([[c,-d,x+dx+c*u-d*v],[d,c,y+dy+d*u+c*v]])
  b.alpha_composite(I.fromarray(cv.warpAffine(np.asarray(z),mat,b.size,flags=cv.INTER_CUBIC)))
def curve(p,n=40):
 a,b,c,d=np.array(p,float)
 return [tuple(np.rint(a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3).astype(int)) for t in np.linspace(0,1,n)]
@lru_cache(None)
def foreleg():
 # The lower 112 source rows retain the original heart, pads and fur. The
 # proximal contour continues across a curved overlap rather than a butt joint.
 z,dx,dy=group('paw');b=I.new('RGBA',(350,540));ink='#153678'
 left=curve([(75,439),(94,349),(144,206),(156,-4)],160)
 right=curve([(144,439),(187,346),(259,131),(272,-4)],160)
 poly(b,left+right[::-1],'#f5f3ee')
 for t in range(7,95,4):
  pts=[]
  for i in range(161):
   r=i/160;v=431-int(436*r)
   ids=[min(p,key=lambda a:abs(a[1]-v))[0] for p in (left,right)]
   a=int(ids[0]+(ids[1]-ids[0])*t/100+sin(r*17+t*.12)*2)
   if (i+t)%29<22 and (t<28 or t>68 or i%58<12):pts.append((a,v))
   elif pts:
    ln(b,pts,'#a3acbf' if t%3 else '#879abb');pts=[]
 ln(b,left,ink,2);ln(b,right,ink,2)
 # Cut inside the fur at variable heights, retaining a continuous outer silhouette.
 a=np.array(z);yy,xx=np.mgrid[:z.height,:z.width]
 a[:,:,3]*=yy>=np.rint(35+2*np.sin(xx*.25)+2*np.cos(xx*.36))
 b.alpha_composite(I.fromarray(a),(99+dx,539+dy))
 for x in [75,144]:
  ln(b,[(x+(6 if x==75 else 12),413),(x+2,433),(x,439)],ink,2)
 for j in range(10):
  u=82+j*6
  ln(b,curve([(u,431-j%4),(u+2,420),(u+4,416),(u+9,411-j%3*7)]),'#8497bd')
 return b
@lru_cache(24)
def zoomarm(k):
 z=foreleg()
 return z.resize((round(350*k),round(540*k)),L)
def imprint(b,x,y,k):
 z=zoomarm(k)
 b.alpha_composite(z,(round(x-99*k),y-z.height+1))
def approach(b,f):
 t=prog(f,5776,5798);k=1140/1774+(1.48-1140/1774)*t
 b=I.blend(b,I.new('RGB',b.size,PAPER),min(1,t*2))
 x=640;y=380;left=round(95-170*t);bottom=round(570+275*t)
 top=round(79-180*t)
 box(b,left,top,1280-2*left,bottom-top,PAPER,N,3)
 if f<=5792:
  for j,l in enumerate('TRANSFORMING'):
   u=round(160+82*j+1110*prog(f,5776,5792));h=round(22*sin(j*1.65+(f-5741)*.18))
   poly(b,[(u,185+h),(u+82,185-h),(u+82,297-h),(u,297+h)],J if j%2 else U)
   tx(b,u+41,240,l,90,W)
 a=I.new('RGBA',b.size)
 v=prog(f,5778,5797);dx=round(156*v);dy=-round(548*v)
 hand=prog(f,5776,5790)
 printpart(a,'finger',x,y,k,-round(91*hand),round(404*hand))
 printpart(a,'cradle',x,y,k,dx,dy)
 if f>=5780:
  arm=I.new('RGBA',b.size)
  imprint(arm,x,y,k)
  # The shoulder starts inside the curled body. Its top stays hidden until
  # the sleeping cat and supporting hand pass beyond the gate.
  cut=max(0,round(y+dy-152*k))
  arm.paste((0,0,0,0),(0,0,1280,cut))
  a.alpha_composite(arm)
 printpart(a,'sleeper',x,y,k,dx,dy)
 if f<=5784:printpart(a,'paw',x,y,k)
 printpart(a,'over',x,y,k,dx,dy)
 r=(max(0,left+2),max(0,top+2),min(1280,1278-left),min(720,bottom))
 put(b,a.crop(r),r[0],r[1])
 if bottom<720:rail(b,left-1,bottom,1282-2*left,13)
 dot(b,x+round(69+45*t),y+round(37+18*t),round(4+t),N)
 return b
def sleeve(b,stations,radii):
 a,c,d,e=np.array(stations,float);t=np.linspace(0,1,65)[:,None]
 p=(1-t)**3*a+3*t*(1-t)**2*c+3*t*t*(1-t)*d+t**3*e
 n=np.gradient(p,axis=0);n=np.stack((-n[:,1],n[:,0]),1)/np.maximum(.001,np.linalg.norm(n,axis=1))[:,None]
 r=np.interp(np.linspace(0,1,len(p)),[0,.45,.72,1],radii)
 def edge(t):return [tuple(q) for q in np.rint(p+n*(t*r)[:,None]).astype(int)]
 poly(b,edge(-1)+edge(1)[::-1],'#121d39',N,2)
 for t in [-.84,-.71,-.55,-.46,-.31,.44,.52,.77]:
  ln(b,edge(t),'#3c4169' if t<0 else '#26315a',1)
 for i in (23,27,46,50,53):
  ln(b,[edge(-.87)[i],edge(.45)[min(i+8,64)]],'#525679')
def limbs(b):
 # Shoulders at (399,202)/(485,200), elbows on the tabletop.
 sleeve(b,[(399,199),(371,230),(321,269),(279,292)],[20,24,24,22])
 sleeve(b,[(481,198),(521,238),(590,247),(653,274)],[20,24,22,20])
 for x,y in [(279,292),(653,274)]:dot(b,x,y,22,'#16203e',N,2)
 sleeve(b,[(276,291),(292,308),(311,315),(346,318)],[22,23,22,17])
 sleeve(b,[(655,273),(640,277),(621,280),(602,282)],[21,21,19,16])
 for x,y,j in [(397,199,-1),(487,200,1)]:
  dot(b,x,y,18,'#ffe1bd',N)
  a=[(x-21,y-1),(x-13,y+3),(x-8,y-3),(x+1,y+5),(x+11,y-2),(x+21,y+1),(x+16,y+16),(x-14,y+17)]
  poly(b,a,'#d1c9ed',N)
  for i in range(4):ln(b,[x-12+8*i,y+4,x-10+8*i,y+12],U)
  ln(b,[x-14,y+15,x+16,y+14],'#877ea5',3)
 printpart(b,'finger',460,280,476/1774,rot=30)
 printpart(b,'cradle',460,280,476/1774,trim=728)
def kitty(b):
 for n in ['sleeper','paw','over']:printpart(b,n,460,280,476/1774)
 dot(b,481,290,2,N)

@lru_cache(None)
def egg():
 z=I.open('../74/cache/plate2x.png').convert('RGBA').resize((278,130),L)
 # Register the fine scratch to the painted face of the II-1 fruit.
 mark=I.open('../74/cache/hook.png').convert('RGBA').crop((582,694,610,713)).resize((19,13),L)
 z.alpha_composite(mark,(201,42))
 return z
def spoon(b,x,y,u,v,r,h):
 dx,dy=u-x,v-y;length=hypot(dx,dy);nx=-dy/length;ny=dx/length
 def pos(a,d):return (round(x+dx*a+nx*d),round(y+dy*a+ny*d))
 for w,c in [(21,N),(17,J),(11,F),(8,B),(3,W)]:ln(b,[pos(.04,0),pos(1,0)],c,w)
 for j in range(7,41):
  t=j/43
  ln(b,[pos(t,-8),pos(t+.012,-4)],N if j%3 else W)
 for j in range(4):ln(b,[pos(.882+j*.012,-8),pos(.882+j*.012,8)],T,2)
 dot(b,u,v,11,B,N,2);dot(b,u,v,5,PAPER,N,2)
 oval(b,x+2,y+3,r,h,U);oval(b,x,y,r,h,F,N,3)
 for j in range(4,h-1,3):
  ID.Draw(b).arc((x-r+j*2,y-h+j,x+r-j*2,y+h-j),7,172,B)
  ID.Draw(b).arc((x-r+j*2,y-h+j,x+r-j*2,y+h-j),208,325,W)
 for j in range(-6,8):ln(b,[x+j*4,y-3,x+j*4-6,y+2],J)
def planter(b,a):
 x=920+a
 for j in range(7):
  r=radians(194+j*23);u,v=polar(x,340,86,194+j*23)
  for w,c in [(6,N),(4,C),(1,G)]:ln(b,[x,340,u,v],c,w)
  def pos(t,k):
   q=45*t-12;h=20*max(0,sin(t*pi))**.72*k
   return (round(u+q*cos(r)-h*sin(r)),round(v+q*sin(r)+h*cos(r)))
  ts=np.linspace(0,1,25)
  poly(b,[pos(t,1) for t in ts]+[pos(t,-1) for t in ts[::-1]],C,N,2)
  for k in range(-4,5):ln(b,[pos(t,k/5) for t in ts[1:-1]],G if k in (-3,-2,0) else B)
 z=I.new('RGBA',(180,98))
 poly(z,[(23,10),(157,10),(140,92),(40,92)],'#af7365',N,3)
 for i in range(30,157,3):ln(z,[i,17,90+(i-90)*.76,88],B if i>107 else '#e7bfa6')
 for j in [30,36,71,78]:ln(z,[22+j*.21,j,158-j*.21,j],N if j%2 else W,2)
 box(z,16,5,148,18,A,N,3);oval(z,90,6,72,5,N);ln(z,[25,13,155,13],T,2)
 for i in range(5):poly(z,[(48+i*21,54),(55+i*21,42),(62+i*21,54),(55+i*21,66)],B,W)
 put(b,z.resize((205,116),L),x-102,326)
