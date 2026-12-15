"""A violet-stained writing table, brass shoe and a raking band of late light.
Coordinates are relative to the plate, before the pan towards the dish.
"""
import pull6 as job
from pursuit import *
out=job.D/'06_Desk_R4'
out.mkdir(exist_ok=True)
mid='#87568f';dark='#181732';night='#1e1839';stain='#4d2b5b';brass='#c28756';honey='#ffd17b';gold='#ffe2a1';ice='#efe7fc'
def screw(x,y,r,rotation=-32):
 with tr(x,y,rotation):
  dot(1.3,1.5,r*1.24,a(N,.52))
  dot(0,0,r*1.07,grad(0,-r,0,r,'#4f2945',N,brass),N,1)
  dot(0,0,r*.82,grad(-r,0,r,0,'#844544',G,W,honey,brass,'#5d323d'),N,.85)
  line(-.63*r,0,.63*r,0,K,max(1.4,r*.21))
  line(-.57*r,.13*r,.53*r,.13*r,L,.56)
def fil(x,y,r,co):
 poly([(x-r,y),(x,y-r*1.65),(x+r,y),(x,y+r*1.65)],co)
def brassline(x,y,x2,y2,c=brass,w=1):
 line(x,y+1.8,x2,y2+1.8,a(dark,.8),w*1.7)
 line(x,y,x2,y2,c,w)
def grain(x,y,w,h,seed,k=.45,count=130):
 rng=random.Random(seed)
 with tr(x,y):
  clip(0,0,w,h)
  for j in range(count):
   xx=rng.uniform(0,w);yy=rng.uniform(-h*.6,h*.85);dy=rng.uniform(h*.14,h*1.1)
   u=rng.uniform(-5,6);v=rng.uniform(-5,6)
   p=sk.Path().moveTo(xx,yy).cubicTo(xx+u,yy+dy*.27,xx+v,yy+dy*.63,xx+v*.28,yy+dy)
   co=gold if j%3==0 else dark
   path(p,None,a(co,k*rng.uniform(.17,.84)),rng.uniform(.35,1.36))
  for j in range(3):
   xx,yy=rng.uniform(5,w-6),rng.uniform(0,h)
   for i in range(5):
    wx=2+i*1.65;dy=wx*(4+.14*i)
    p=sk.Path().moveTo(xx-1,yy-dy*1.43).cubicTo(xx+wx,yy-dy*.5,xx+wx,yy+dy*.5,xx,yy+dy)
    p.cubicTo(xx-wx,yy+dy*.4,xx-wx,yy-dy*.2,xx-1,yy-dy*1.43)
    path(p,None,a('#48243d',k*.82),.85)
def platform():
 # Back wall and floor share the plum colour of the chronometer. The luminous shape crosses both bays.
 box(-380,-500,2970,1800,rad(538,327,726,'#ae60b2','#744091','#432463','#211d49',night))
 with tr(640,434,-4):
  for i in range(-18,36):
   xx=51*i+20
   poly([(xx-4,-138),(xx+13,-138),(xx+175,-508),(xx+167,-508)],a('#e2a3ad',.054 if i<12 else .15))
   line(xx-12,-138,xx+149,-508,a(gold,.16),.76)
  box(-1200,-173,3100,52,grad(0,-173,0,-121,a(N,.36),a(stain,.4),a(dark,.79)))
  for y in [-172,-167,-131,-124]:line(-1250,y,1920,y,a(brass,.43),1.3)
  box(-1170,-120,3160,1140,grad(0,-120,0,301,'#492a5d','#724076','#693d76','#362450','#1e1a39','#191737'))
  box(-1170,-120,3160,1140,rad(-112,-89,622,a('#e59aba',.43),a('#a966b2',.18),a(dark,.4),a(dark,.64)))
  # Projected window on polished boards. The rhythm of the panes replaces the bottom line of type.
  def upper(x):return 75-.008*x
  def lower(x):return 222-.012*x
  cols=grad(-560,89,629,106,'#ece8fa','#fff9ef','#fbeadc','#ffdb9d','#ffe4af','#ffd389',stops=[0,.28,.485,.564,.89,1.])
  for offset,cl in [(28,a('#ffbfac',.06)),(10,a('#ffefce',.13)),(3,a('#fff4d5',.28))]:
   poly([(-605-offset,upper(-605)-offset),(1460,upper(1460)-offset),(1530,lower(1530)+offset),(-637-offset,lower(-637)+offset)],cl)
  poly([(-605,upper(-605)),(1460,upper(1460)),(1530,lower(1530)),(-637,lower(-637))],cols)
  for j,(x,w,alpha) in enumerate([(-529,32,.9),(-402,27,.82),(-276,34,.94),(-143,15,.52),(-55,35,.89),(55,10,.37),(191,17,.36),(330,29,.74),(462,18,.33),(595,33,.77),(753,16,.29),(915,35,.68),(1070,15,.29),(1230,35,.62)]):
   d=x*.052-4
   for k,t in [(5,.13),(0,alpha)]:
    poly([(x-k,upper(x)-1),(x+w+k,upper(x)-1),(x+w+d+k,lower(x)+1),(x+d-k,lower(x)+1)],grad(x,upper(x),x+d,lower(x),a('#402350',t*.81),a('#302045',t),a('#261a3e',t*.87)))
   line(x+w+3,upper(x),x+w+d+3,lower(x),a(ice,.67),1.4)
  # Extend the amber light through the camera move into the next cut.
  poly([(583,66),(1880,-360),(1880,492),(612,215)],grad(583,0,1185,0,a(honey,0),a(honey,.22),a('#ffda95',.68)))
  for i in range(-15,50,3):
   x=-1540+i*135;line(-280+i*25,-120,x,660,grad(0,-120,0,207,a('#301c3b',.12),a('#301c3b',.55)),1.83)
   line(-277+i*25,-120,x+3,660,grad(0,-120,0,207,a(gold,.06),a(gold,.31)),.98)
  for i,y in enumerate([-111,-89,-63,-26,29,101,201,338,521]):
   line(-1180,y,1940,y,a(night,.76 if i<4 else .46),1.89)
   line(-1180,y+2.2,1940,y+2.2,a(ice,.45),1.03)
  rng=random.Random(451)
  for i in range(1050):
   x=rng.uniform(-862,1620);y=rng.uniform(-120,352);w=rng.uniform(5,91)
   line(x,y,x+w,y-.18,a(brass if i%2 else dark,rng.uniform(.06,.31)),.78)
  box(-1140,-120,2900,195,rad(-105,-30,524,a('#b05bac',.15),a('#442185',.06),a('#21154a',.49)))
  # An elliptical inlay in the floor, echoing the dial on the shoe.
  for r,cl,w in [(349,a(dark,.25),5),(349,a(brass,.52),1.45),(356,a(gold,.51),.85),(406,a(dark,.47),3),(406,a(gold,.59),1.18)]:
   oval(6,-12,r,r*.229,None,cl,w)
  for i in range(60):
   t=radians(i*6)
   line(6+360*cos(t),-12+360*sin(t)*.229,6+371*cos(t),-12+371*sin(t)*.229,a(gold,.47),1)
  for j in range(2,49,5):
   t=radians(j*6);x=6+385*cos(t);y=-12+385*sin(t)*.229
   poly([(x-10,y),(x,y-3.5),(x+10,y),(x,y+3.5)],a(brass,.62),a(dark,.5),.72)
def rearfoot(x,y,scale):
 with tr(x,y,-5,scale):
  poly([(-70,0),(-94,-975),(85,-975),(58,0)],grad(-85,0,72,0,dark,'#483059','#39244b','#251b40'),N,6)
  for dx in [-58,-45,31,44]:line(dx,0,dx*1.39,-960,a('#b278a3',.5),2.2)
  box(-72,-106,136,105,grad(-70,0,70,0,dark,stain,dark),N,3)
  for v in [-109,-87,-10]:line(-72,v,63,v,a(honey,.47),4)
  dot(0,-52,30,None,a(brass,.46),3);dot(0,-52,20,None,a(brass,.42),2)
def support(dx=0):
 for i,(x,y,s) in enumerate([(66,347,.49),(335,322,.43),(895,284,.44),(1474,269,.43)]):
  oval(x-25,y+1,92,7,a(dark,.42))
  rearfoot(x,y,s)
 # Long apron with a shallow elliptical cut and a gilded rolled edge.
 with tr(640,51+dx,-3.8):
  box(-1120,-346,2680,358,grad(0,-100,0,16,dark,'#392454','#291d43'),N,4)
  with tr(-1100,8,-90):grain(0,0,130,2550,29,.27,140)
  for y,c,w in [(-35,dark,6),(-28,brass,1),(-23,brass,.8),(1,N,3),(8,a(honey,.59),1.7)]:line(-1110,y,1455,y,c,w)
  for x in range(-930,1520,66):
   dot(x,-10,3.7,N);dot(x,-11,2.1,brass)
  for s in (-1,1):
   with tr(0,0,0,s,1):
    draw('M 134 0 L 501 0 C 307 43 251 56 163 198 Z',grad(190,0,400,88,'#40234b','#472b52',dark),N,3.4)
    for j in (0,7,18):
     with tr(-j,0):
      draw('M 171 168 C 248 47 312 44 458 3',None,a(brass,.56),1.25)
    for dx2 in range(10):
     line(194+dx2*12,12,194+dx2*12,83-6*dx2,a(dark,.76),1.4)
    screw(212,40,12)
    fil(261,28,4,a(gold,.55))


def shoe(f,d):
 # Violet-stained walnut post, fluting, and an enamel collar around the original inlay.
 with tr(640,346+d,-7):
  # outer face and bevel of the upright
  poly([(132,-708),(274,-635),(238,32),(143,74)],grad(145,0,244,0,'#301938','#4c2843','#301936','#221835'),N,3)
  with project(97,641,[(153,-592),(272,-575),(238,32),(142,77)]):
   grain(0,0,97,641,99,.26,82)
   for x in (9,17,70,80):
    box(x,0,3.2,640,a(N,.43));line(x,0,x,640,a(brass,.67),1.3)
  with project(300,760,[(-178,-677),(162,-677),(148,81),(-149,81)]):
   box(0,0,300,760,grad(0,0,300,0,'#40224e','#733f79','#934f93','#774080','#5e3161','#42234d'),N,5)
   box(2,0,296,760,grad(0,303,-28,657,a(night,.91),a(stain,.28),a('#c56a74',.04),a('#be789a',.38)))
   for xx in (18,54,90,126,162,198,234,270):
    box(xx-6,240,26,392,grad(xx-6,0,xx+20,0,a('#ffb177',.21),a(night,.33),a(stain,.12),a(gold,.19)),a(dark,.65),1,11)
    line(xx-4,287,xx-4,587,a(brass,.61),1)
    line(xx+17,287,xx+17,583,a(dark,.54),1.4)
   grain(0,100,300,640,7,.39,168)
   box(0,206,299,143,grad(0,247,0,349,a(dark,.9),a(dark,0)))
   line(4,124,4,716,a(gold,.74),3.6)
   line(295,123,295,712,a(honey,.43),2.1)
   for y in (394,407,543,552):
    brassline(2,y,298,y,brass,1.32)
   for xx in range(14,297,16):line(xx,397,xx,403,a(gold,.58),1.3)
   # Framed lozenge and a shell engraving cut into the central panel.
   with tr(150,472):
    for w,h,c in [(61,65,dark),(57,61,brass),(52,56,a(dark,.6))]:
     poly([(-w,0),(0,-h),(w,0),(0,h)],a(stain,.58) if w==61 else None,c,1.6)
    for k in [-1,1]:
     with tr(0,0,0,k,1):
      for j in range(5):
       p=sk.Path().moveTo(0,40).cubicTo(2+11*j,3+3*j,3+j*7,-5,0,-42+j*9)
       path(p,None,a(honey,.59),1)
      line(61,0,126,0,brass,1.3);fil(96,0,4,brass)
    fil(0,0,6,honey)
  # side of the collar
  poly([(142,-103),(244,-154),(244,35),(145,85)],grad(144,0,254,0,'#1a1535','#4b285a',dark),N,4)
  for j in range(18):
   xx=151+5*j
   line(xx,-99-(xx-151)*.5,xx,78-(xx-151)*.5,a(brass,.27),1)
  for y,w in [(-104,7),(-85,2),(62,2),(75,7)]:
   line(147,y,243,y-49,N,w+3);line(147,y,243,y-49,grad(147,0,243,0,brass,honey,'#905150'),w)
  for j in (0,1):screw(195,-68+j*87,8)
  # front of the enamel shoe
  box(-158,-113,316,199,grad(-158,0,158,0,'#382344','#9c5792','#88489c','#462969','#552e70','#723b7e','#3a1e54'),N,4,5)
  for j in range(103):
   xx=-153+3*j
   line(xx,-105,xx,73,a(ice,.14) if j%4==0 else a(dark,.29),.76)
  for y,h in [(-112,10),(-94,3),(62,3),(72,10)]:
   box(-161,y,322,h,metal(-161,y,322,0),dark,1.66,1.2)
   if h>6:line(-160,y+2,160,y+2,a(ice,.74),1.2)
  box(-149,-85,298,144,None,a(gold,.64),1.48,6)
  for s in (-1,1):
   with tr(0,0,0,s,1):
    for j in range(2):
     z=6*j
     p=sk.Path().moveTo(11,-75+z).cubicTo(73,-75+z,70,-10,138-z,-10)
     path(p,None,a(gold,.86),1.4)
     p=sk.Path().moveTo(44,51-z).cubicTo(90,27-z,82,1+z,135,1+z)
     path(p,None,a(honey,.76),1.2)
    for i in range(7):
     line(73+i*6,-72,73+i*6,-68+i*3,a(gold,.66),1)
    for y in [-56,28]:screw(125,y,11,-27*s)
    fil(91,-6,5,gold)
  for v,col in [(72,dark),(69,metal(-56,-63,109,133)),(63,night),(59,'#473055'),(52,honey),(50,dark)]:
   dot(0,0,v,col)
  tick(0,0,62,60,6,gold,1.25,5,8.9)
  for j in range(0,360,90):dot(*pol(0,0,58,j),2.8,ice)
  dot(0,0,47,rad(1,0,57,'#442358','#281c46',night),a(brass,.88),1.1)
def hoop(side,parallax):
 # Bent side supports follow the paths of the brass sights in the preceding exposure.
 if side==0:
  cx,cy,rr=1203,-28,1060
  path_start=116;length=79;w=52
 else:
  cx,cy,rr=150,817,1115
  path_start=-57;length=75;w=37
 with tr(parallax,0):
  for dr,col,sz in [(0,N,w+7),(0,'#502f44',w),(0,'#34213e',w-6),(-w*.37,brass,2.2),(w*.37,honey,2.45),(-w*.25,a(brass,.64),1.5),(w*.26,brass,1.2),(0,a(honey,.14),5)]:
   arc(cx,cy,rr+dr,path_start,length,col,sz)
  for j in range(-13,27):
   t=(171 if not side else -45)+j*(1.58 if not side else 2)
   x,y=pol(cx,cy,rr,t)
   if j%5==0:screw(x,y,w*.21,t+19)
   else:
    with tr(x,y,t):fil(0,0,2.35,brass)
def leg(f):
 d=fall(f);dx,dy,mag,ang=track(f)
 with tr(640+dx,346+dy,ang,mag):
  with tr(-640,-346):
   platform()
   support(d*.48)
   with tr(640,441,-5):
    for extent,al in [(1.18,.15),(1.04,.21),(.94,.36)]:
     oval(13,0,(199-d*.7)*extent,(23-d*.3)*extent,a(dark,al))
    poly([(-142,4),(-536,47),(-345,53),(148,5),(236,-33)],a(dark,.27))
    oval(3,1,155,7,a(dark,.48+d*.012))
   shoe(f,d)
   hoop(0,-128*q(f,5520,5535));hoop(1,-54*q(f,5520,5535))
 if 5513<=f<5525:
  t=q(f,5512,5525)
  for i in range(6):
   xx=640+dx+(i-2.5)*(34+107*t)
   yy=449-(xx-640-dx)*.082-24*4*t*(1-t)*(.4+abs(cos(i)))
   dot(xx,yy,4*(1-t),sun,N,.7)
job.pu.leg=leg
if __name__=='__main__':
 for f in [5509,5515,5528,5534]:
  z=job.pu.composite(f)
  job.I.fromarray(z).save(out/f'foot{f}.png')
  print(f,flush=True)
