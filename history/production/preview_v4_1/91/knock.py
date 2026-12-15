from common import *
# All articulation below is in the native R49 coordinate system.
S=579;X=328;Y=95
cx,cy=(760-X)*724/S,(580-Y)*724/S
def pts(x,y,ang,u,v):
 a=radians(ang)
 return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
def place(b,z,src,dst,r,scale):
 c,s=cos(radians(r))/scale,sin(radians(r))/scale
 x,y=dst;u,v=src
 b.alpha_composite(z.transform(b.size,I.Transform.AFFINE,(c,s,u-c*x-s*y,-s,c,v+s*x-c*y),I.Resampling.BICUBIC))
def path(b,p,c,k):ln(b,curve(p),c,k)
ink='#130d24'
@lru_cache(None)
def torso(k):
 z=art('r1_5').copy()
 # Back hair exposed when the pail clears her ear. Preserve the locking tuft in front.
 alpha=np.array(z.getchannel('A'))
 cv.fillPoly(alpha,[np.array([(525,175),(520,211),(477,227),(470,298),(451,332),(450,411),(431,413),(431,514),(500,542),(545,547),(598,489),(600,440),(720,425),(720,170)],np.int32)],0)
 alpha[231:288,485:542]=0;alpha[675:713,344:403]=0;z.putalpha(I.fromarray(alpha))
 b=I.new('RGBA',z.size)
 lock=art('p1').crop((25,271,244,695)).transpose(I.Transpose.FLIP_LEFT_RIGHT)
 b.alpha_composite(lock,(422,271))
 for i in range(36):
  path(b,[(447+i*.34,241),(453+i*.77,287),(470+i*.77,344),(502+i*.6,394),(543,422)],ink if i in [0,35] else ['#4c205e','#a642be','#d178ea'][i%3],3)
 path(b,[(463,243),(478,258),(493,287),(489,298)],ink,3)
 # Rebuild occluded interior only.
 poly(b,[(361,231),(471,261),(485,406),(562,485),(534,642),(302,666)],ink)
 b.alpha_composite(z)
 if k>=3:
  h=art('r'+str(k)+'_5').copy()
  mask=I.new('L',h.size)
  poly(mask,[(213,0),(523,0),(523,207),(469,237),(456,306),(425,367),(386,382),(334,404),(280,389),(247,355),(212,280)],255)
  h.putalpha(I.fromarray(cv.bitwise_and(np.array(mask),np.array(h.getchannel('A')))))
  b.paste(h.crop((211,0,524,163)),(211,0));b.alpha_composite(h)
  # Re-ink neck seam under jaw
  poly(b,[(302,349),(329,368),(357,359),(354,383),(336,396),(304,379)],'#ffe0bc')
  path(b,[(298,344),(330,366),(361,358)],ink,2)
  for i in range(7):ln(b,[305+3*i,356+i*2,319+i*2,374+i],'#d2a48b')
 # Complete the small curl formerly occluded by the pail.
 for i in range(10):
  path(b,[(469,224-i),(495,218-i),(508,227-i),(504,238-i*.35),(492,242)],ink if i in [0,9] else ['#6b377b','#be73d7'][i%2],3)
 for i in range(17):
  path(b,[(461+i*.48,236),(468+i,267),(481+i,316),(508+i*.4,362),(524,370)],ink if i in [0,16] else ['#792397','#c76ae2'][i%2],3)
 # Curls behind shoulder and front lock revealed as the hand leaves the rim.
 for path0,w,shade in [([(461,305),(470,376),(505,444),(537,517),(489,617),(520,657)],34,0), ([(453,272),(450,352),(471,411),(445,501),(419,567),(460,623),(442,686)],24,1)]:
  t=curve(path0,98);r=np.gradient(np.asarray(t),axis=0)
  norm=np.stack((-r[:,1],r[:,0]),axis=1)/np.linalg.norm(r,axis=1)[:,None]
  for j in range(0,2*w+1):
   d=(j-w)*np.sin(np.linspace(.02,pi-.02,len(t)))**.65
   c=ink if j<3 or j>2*w-3 else (['#52246d','#42245a','#251636','#301c41'] if not shade else ['#b765d5','#e59af6','#ae58cc','#d98af3'])[j%4]
   ln(b,list(map(tuple,t+norm*d[:,None])),c,3)
  path(b,[(456,301),(466,356),(473,385)],ink,2)
 # Tunic and piping where the listening forearm used to rest
 poly(b,[(350,569),(386,549),(440,484),(442,511),(413,572),(430,649),(418,681),(332,681)],'#17122c')
 path(b,[(435,505),(396,582),(408,629),(395,680)],'#bd8443',2)
 path(b,[(414,541),(379,571),(361,629),(360,681)],'#432460',3)
 # Back curls sweep to the existing right-hand hair tips.
 path(b,[(469,268),(483,361),(524,410),(565,444),(634,454),(655,419)],ink,4)
 for i in range(16):
  path(b,[(466,269),(480+i*.52,368),(520+i*.7,435),(588,476-i*1.8),(641,452-i*.43),(647,425+i*.3)],['#391854','#8340a5','#c979eb','#b566dc'][i%4],3)
 # Under-sleeve left and right, with the original shoulder rosette.
 a=art('r1_3').crop((245,516,341,598));b.alpha_composite(a,(245,516))
 return b
def bucket(b,x,y,t):
 # Tilting a circular base toward camera shortens its projected axis.
 a=7-38*t;r=85;h=17+58*t
 height=164*sqrt((1-(h/r)**2)/(1-(17/r)**2))
 z=I.new('RGBA',(260,440));u=130;v=306;top=v-height
 def ring(y,r,h,c,o=None,w=1):oval(z,u,y,r,h,c,o,w)
 for j in range(-85,86):
  q=j/85
  l=round(161+36*exp(-((q+.16)/.24)**2)+15*exp(-((q-.62)/.16)**2)-27*q*q+6*sin(.32*j))
  ln(z,[u+j,top,u+j,v],(l+19,l+6,l-7),1)
 for j in range(0,round(height),3):
  offset=top+j
  ln(z,[(u+i,offset+h*sqrt(1-(i/r)**2)) for i in range(-85,86,2)],'#b9ada1' if j%2 else '#96877d')
 for i in (-r,r):ln(z,[u+i,top,u+i,v],ink,3)
 for t0 in [top+height*.39,top+height*.73,v-4]:
  for dy,col,w in [(0,ink,5),(0,'#d6c8b5',3),(-1,W,1)]:
   ln(z,[(u+i,t0+dy+h*sqrt(1-(i/r)**2)) for i in range(-85,86)],col,w)
 # Rear rim is hidden behind the wall, reveal only the convex silhouette.
 for j in range(-85,86):
  q=j/85;l=round(161+36*exp(-((q+.16)/.24)**2)+15*exp(-((q-.62)/.16)**2)-27*q*q+6*sin(.32*j))
  ln(z,[u+j,top-h*sqrt(1-q*q),u+j,top],(l+19,l+6,l-7),1)
 for dy,col,w0 in [(0,ink,6),(1,W,3),(5,'#6c5856',2)]:
  ln(z,[(u+i,top+dy-h*sqrt(1-(i/r)**2)) for i in range(-85,86)],col,w0)
 for d,col in [(0,ink),(3,'#b5a28e'),(5,W),(7,'#655451'),(9,'#cbbdaf')]:ring(v,r-d,max(2,h-d),col)
 if h>22:
  for j in range(16):
   w=(r-13)*sqrt(1-(j/16)**2)
   yy=v+j*(h-14)/16;ln(z,[u-w*.82,yy,u-w*.46,yy],'#b6a595')
  ID.Draw(z).arc((u-r+12,v-h+12,u+r-12,v+h-12),185,248,'#f2e5d5',2)
 place(b,z,(u,v),(x,y),-a,1)
def sleeve(b,elbow,wrist,width):
 ex,ey=elbow;wx,wy=wrist;a=degrees(atan2(wy-ey,wx-ex));length=hypot(wy-ey,wx-ex)
 def p(d,n):return pts(ex,ey,a,d,n)
 for j,c in [(0,ink),(3,'#2c1c4d'),(6,'#1c1235')]:
  dot(b,ex,ey,width-j,c)
  poly(b,[p(0,j-width),p(length, j-25),p(length,25-j),p(0,width-j)],c)
 for j in range(9):
  path(b,[p(-8,-24+j*3),p(length*.41,-14+j),p(length-5,-17+j)],'#36215c' if j<4 else '#271647',2)
 for j in [0,9,18]:
  path(b,[p(j-2,-width+12),p(j+12,1),p(j+13,width-13)],'#39255b',2)
 for d,col,w in [(-2,ink,10),(-1,'#e8b457',4),(2,ink,2)]:
  path(b,[p(length+d,-24),p(length-4+d,0),p(length+d,24)],col,w)
def state(f):
 n=max(0,min(5,f-6591))
 t=[0,.135,.41,.699,.926,1][n]
 x,y=566+(cx-566)*t+28*sin(pi*t),394+(cy-394)*t
 # Early release then progressively unfurl the index. Second stroke has a shorter run-up.
 k=1 if n<2 else 3 if f<6607 else 4
 lift={6597:5,6598:8,6599:9,6600:9,6601:9,6602:14,6603:24,6604:36,6605:44}.get(f,0)
 tip=[(499,299),(487,316),(473,374),(478,461),(506,547),(cx-lift*.52,cy-lift)][n]
 return n,t,x,y,k,tip,lift
@lru_cache(22)
def plate(n,t,x,y,k,tip,lift):
 if not n:return art('p1')
 b=torso(k).copy()
 # The far elbow is planted and the wrist follows the rolling rim.
 grip=(x+83-16*t,y-70-13*t)
 scale=.88-.12*t
 # Tilt the grasp to the outside of the vessel.
 ang=-24*t
 wrist=pts(*grip,ang,-68*scale,134*scale)
 sleeve(b,(495+47*t,641+7*t),wrist,43)
 bucket(b,x,y,t)
 place(b,art('r3_1'),(604,387),grip,ang,scale)
 for wid,col in [(44,ink),(40,'#39205b'),(29,'#190f2b')]:
  path(b,[wrist,(wrist[0]-9,wrist[1]+23),(wrist[0]-51,wrist[1]+29)],col,wid);dot(b,wrist[0]-51,wrist[1]+29,wid//2,col)
 path(b,[(wrist[0]-19,wrist[1]-4),(wrist[0],wrist[1]+2),(wrist[0]+17,wrist[1]-5)],'#e8b457',4)
 # Far cuff overlaps the wrist but never crosses the barrel.
 # The near upper arm rolls forward. Anatomical elbow end is shared by both sleeve segments.
 elbow=(355-45*t,650+2*t)
 path(b,[(301,566),(307,613),elbow],ink,92)
 path(b,[(301,566),(307,613),elbow],'#211638',84)
 b.alpha_composite(art('r1_3').crop((249,530,342,595)),(249,530))
 path(b,[(275,604),(302,596),(335,600)],'#291844',14)
 for i in range(5):path(b,[(266,584+i*7),(301,583+i*6),(337,581+i*7)],['#1a1131','#362055'][i%2],6)
 if n==1:
  joint=(455,496)
  place(b,art('r1_2'),(499,299),tip,-5,.95)
 else:
  theta=[0,0,8,24,35,43][n]-lift*.14
  scale=[1,1,.84,.82,.80,.79][n]
  joint=pts(*tip,theta,-132*scale,148*scale)
  hand=art('r3_2').copy();box(hand,385,536,37,29,(0,0,0,0));place(b,hand,(484,420),tip,theta,scale)
 sleeve(b,elbow,joint,43)
 return b
def actor(f):return plate(*state(f)).resize((S,S),L)


