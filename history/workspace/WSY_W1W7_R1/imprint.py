from wbase import *
RANGES=[(84,145),(2656,2673),(3216,3282),(3839,3881),(7553,7604)]
K='#191d33';G='#f9bd48';B='#96552d';V='#693e95';P='#c995eb';Br='#e2ad83';Paper='#fff3d9';Red='#923e3e'
def title(f,rgb):
 # First tiny proof mark, before the form settles on "you".
 d=q(f,84,112);u=q(f,105,119);a=q(f,84,96)*(1-q(f,131,146))
 x=490+150*d
 p=Pen(550,94,4,0,0)
 w=17+39*u
 l=x-390
 p.l([(60,24),(375,24)],B,.8)
 for j in range(41):
  t=100+j*6
  p.l([(t,24),(t,20 if j%5 else 14)],B,1.1)
 for s in [-1,1]:
  t=l+s*w
  p.l([(t,10),(t,23),(t-s*12,23)],K,4.8)
  p.l([(t,10),(t,23),(t-s*12,23)],G,2.8)
  p.dot(t,23,3,Paper,B,1.4)
 p.r(l-9,19,18,9,G,K,1.2,2)
 p.poly([(l-6,18),(l,10),(l+6,18)],V,K,.8)
 p.l([(l-4,23),(l+4,23)],B,1.2)
 composite(rgb,p.done(),390,379,a)
 # The two letterforms stay intact.
 sub=rgb[310:382,584:694]
 m=np.clip((106-sub[:,:,0].astype('float32'))/72,0,1)[:,:,None]*a*u
 sub[:]=sub*(1-m)+np.array([68,45,104])*m
def blue(f,rgb):
 roi=rgb[39:121,115:1172];c=roi.astype(np.float32)
 yy,xx=np.indices(c.shape[:2],dtype='float32')
 k=q(f,2655,2659)*(1-q(f,2669,2674))
 # The darker upper letter plate receives the blue ink from one side, leaving
 # the real violet registration error from the spot-colour test untouched.
 level=12+18*q(f,2657,2665)-np.maximum(0,(xx-1010*q(f,2656,2667))*.25)
 alpha=np.clip((92-c[:,:,0])/45,0,1)*np.clip((level-yy)*2.,0,1)
 half=((xx+yy)%7<2)&(yy>=level-8)
 v=np.where(half[:,:,None],np.array([38.,61.,110.]),np.array([62.,113.,199.]))
 m=alpha[:,:,None]*k
 roi[:]=roi*(1-m)+v*m
 pts=[(141,66),(380,66),(625,66),(880,66),(1128,66)]
 for i,(x,y) in enumerate(pts):
  p=Pen(58,42,3,29,21);d=q(f,2656+2*i,2659+2*i)
  if i==2:
   # White split registration cross in the negative space of P.
   continue
  # Precise blue diamond bites on the shoulders of the type.
  sub=rgb[y-24:y+13,x-9:x+10]
  xx,yy=np.meshgrid(np.arange(-9,10),np.arange(-24,13))
  mask=(np.abs(xx)*1.4+np.abs(yy+13)<9)&(sub[:,:,0]<100)&(sub[:,:,2]>100)
  sub[mask]=sub[mask]*(1-k*d)+np.array([109,185,228])*k*d
def pos(t,x,y,rx,ry):return x+rx*cos(t),y+ry*sin(t)
def specimen(f,rgb):
 # Leave the gauge, the original pointer and the square of meat under the mouse on top.
 k=q(f,3215,3225)*(1-q(f,3276,3283))
 if k<=0:return
 sub=rgb[202:422,394:690]
 p=Pen(296,220,3,148,153)
 temp=q(f,3218,3247)
 # Contours of the sample are locked to the hole punched in its centre.
 for s in [-1,1]:
  for j in range(3):
   y=(j-1)*17
   p.l([(s*50,y),(s*103,y),(s*111,y-7),(s*120,y-7)],K,4.2)
   p.l([(s*50,y),(s*103,y),(s*111,y-7),(s*120,y-7)],Br,1.9)
   p.dot(s*120,y-7,4,Paper,K,1)
   p.dot(s*120,y-7,2,Red if j<3*temp else K)
  p.l([(s*98,-24),(s*98,-54),(s*80,-72),(s*42,-72)],B,1.2)
  p.dot(s*98,-54,3,Paper,K)
 for j,(r,co) in enumerate([(1,K),(.97,'#995550'),(.906,K),(.872,'#dfa16e'),(.80,'#844046'),(.73,'#ffcc98'),(.68,'#9b4442'),(.62,'#ce6463'),(.52,'#eea5a2')]):
  pts=[pos(t,0,0,103*r*(1+.037*sin(3*t+.7)),58*r*(1-.04*cos(t*4))) for t in np.arange(0,2*pi,.045)]
  p.poly(pts,co if j<2+temp*9 else ['#f5ddbc','#ead5b5','#96554d'][j%3])
 for j in range(68):
  t=j*pi/34
  p.l([pos(t,0,0,98,54),pos(t-.04,0,0,89,49)],K if j%3 else Paper,1)
 for s in [-1,1]:
  for j in range(7):
   xx=s*(33+j*6)
   y=28*sqrt(max(0,1-(xx/80)**2))
   p.l([(xx+6*s,-y),(xx-6*s,y)],Red,1.15)
  for j in range(9):
   t=(j-4)*.226
   px,py=pos(t,0,0,75*s,39)
   p.dot(px,py,2,G if (j-f//2)%10<4 else '#ffddd3',K,.65)
 p.r(-27,-27,54,54,'#d3988b',K,2,2)
 p.r(-24,-24,48,48,'#eadfca',K,1.2)
 for s in [-1,1]:
  for j in [-1,1]:p.dot(s*25,j*25,1.6,K)
 # upper arc carries a six-leaf mechanical readout only on "inside".
 for j,c in enumerate('INSIDE'):
  a=(j-2.5)*.218
  x,y=pos(a-pi/2,0,0,110,95)
  z=q(f,3254+j*.75,3259+j*.75)
  ph=abs(cos(z*pi))
  pane=Pen(34,50,3,17,25)
  pane.r(-11,-15,22,30,K,K,1,2)
  pane.r(-9,-13,18,26,Red if z>.5 else '#e9d4b5',Br,.9,2)
  if z>.5:pane.text(0,-1,c,Paper,23)
  else:
   for h in range(3):pane.l([(-5,-5+5*h),(5,-5+5*h)],B,1.5)
  im=pane.im.resize((102,max(3,round(150*ph))),I.Resampling.LANCZOS).rotate(-a*180/pi,I.Resampling.BICUBIC,expand=True)
  p.im.alpha_composite(im,(round(3*(148+x)-im.width/2),round(3*(153+y)-im.height/2)))
 im=np.array(p.done())
 match=(sub[:,:,0]>198)&(sub[:,:,1]>188)&(sub[:,:,2]>161)&(sub[:,:,2]<226)
 match=cv.erode(match.astype('uint8'),np.ones((3,3),np.uint8))
 im[:,:,3]*=match
 composite(rgb,I.fromarray(im),394,202,k)
@cache(1)
def hand():
 folder=ROOT/'art'
 return np.array(I.open(folder/'palm.png').convert('RGBA'))[:,:,3],json.loads((folder/'channel.json').read_text())
def warmth(f,rgb,second):
 alpha,routes=hand()
 if second:
  l,t=449-9*(1-q(f,7576,7592)),170;sx=sy=1
  k=q(f,7553,7562)*(1-q(f,7595,7605));time=q(f,7555,7590)
 else:
  sx=1220/1280;sy=634/720
  l,t=30+(449-53)*sx,35+(170+2)*sy
  k=q(f,3839,3847)*(1-q(f,3871,3882));time=q(f,3839,3869)
 w,h=round(460*sx),round(460*sy)
 x,y=round(l),round(t)
 roi=rgb[y:y+h,x:x+w]
 mask=cv.resize(alpha,(w,h))
 mask=cv.erode(mask,np.ones((4,4),np.uint8))
 a=mask.astype('float32')/255
 yy,xx=np.indices((h,w),dtype='float32')
 # Warmth follows the existing drawn palm, leaving the metal tracery and cursor untouched.
 screen=np.clip((roi[:,:,0].astype('float32')-170)/55,0,1)*np.clip((249-roi[:,:,2].astype('float32'))/34,0,1)
 phase=yy/sy+.14*xx/sx
 level=438-435*time
 t1=np.clip((phase-level)*.18,0,1)
 t2=np.clip((phase-level-58)*.15,0,1)
 dots=((xx+yy*2)%7<2)&((yy-xx*.5)%5<3)
 pigment=np.array([253,171,32] if second else [137,61,154])
 m=(a*screen*k*(t1*.36-t2*.25)*(1+dots*1.4))[:,:,None]
 roi[:]=roi*(1-m)+pigment*m
 p=Pen(460,460,2,-449,-170)
 for j,route in enumerate(routes):
  frac=q(f,7556+j,7577+j*2) if second else q(f,3840+j,3866+j*.75)
  point=round(126*frac)
  if 0<point<127:
   p.l(route[max(0,point-14):point+1],Paper,2.2)
   px,py=route[point]
   p.dot(px,py,3,Paper,B,1)
  if frac>=.85:
   px,py=route[-1];s=cl((frac-.85)/.15)
   if j==1 and not second:continue
   if j==1 and second and f>7584:continue
   p.dot(px,py,6*s,None,B,1.4)
   p.dot(px,py,4*s,G if second else '#efbd80',B)
   p.dot(px,py,2.2*s,Paper)
 im=p.done().resize((w,h),I.Resampling.LANCZOS)
 aux=np.array(im)
 aux[:,:,3]=np.minimum(aux[:,:,3],mask)
 aux[:,:,3][(roi.min(2)>231)|(roi.max(2)<66)]=0
 composite(rgb,I.fromarray(aux),x,y,k)
def apply(f,rgb):
 if f<=145:title(f,rgb)
 elif f<=2673:blue(f,rgb)
 elif f<=3282:specimen(f,rgb)
 else:warmth(f,rgb,f>7000)
 return rgb


