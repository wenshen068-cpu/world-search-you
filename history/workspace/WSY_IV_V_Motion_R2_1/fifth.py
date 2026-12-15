from boards import *
from act4 import ly
def motion(f,*vs):
 return seq(f,*[q0 for z in zip(keys,vs) for q0 in z])
def go(f,i,j):
 global keys
 keys=shots[i][4]
 if i in (11,12):typeintro(f,j,i==12)
 elif i==13:candidate(f,j)
 elif i==14:switch(f,j)
 elif i==15:record(f,j)
 elif i==16:dope(f,j)
 elif i==17:stay(f,j)
 elif i==18:fanfold(f,j)
 elif i in (19,20):answer(f,j,i-9)
 elif i>=22:finalword(f,j,i-9)
def typeintro(f,j,b):
 night(f,plum)
 if not b and j==0:
  dial(640,360,267,4,a(H,.54))
  for u in [-1,1]:
   with tr(640,360,0,u,1):
    foilbar(115,-6,476,12);reel(472,0,85,22+3*f);beam(123,0,338,-194*q(f,4555,4572))
  with tr(640,360,0,seq(f,4555,.55,4561,1.09,4565,1,4572,1.25)):
   plate(-118,-109,236,218,oil)
   if f>=4559:lit('If',-5,-11,115,126)
  return
 zoom=motion(f,1,.91,1,1.12,1.19,1.15) if not b else motion(f,1.17,1.21,1.25,1.22,1.19,1.02)
 with tr(640,475 if not b else 490,motion(f,-3,-2,0,0,2,2) if not b else motion(f,2,1,-2,-4,4,2),zoom):
  deck(f);pressbed(f)
  if not b:
   for ix,(st,x,w) in enumerate([('If',-358,88),("you're",-153,252),('a',38,43),('piece',205,203)]):
    if ix<j:word(st,x,-206 if ix in [1,3] else (-212 if ix==2 else -220),w,65 if ix!=2 else 41,coal,'m')
   x=seq(f,4592,-280,4596,12,4599,12,4602,97,4606,97,4609,330)
   line(x,-263,x,-151,red,4)
   foilbar(-515,-40,1030,17)
   y=-56-52*max(0,1-min(abs(f-t) for t in (4574,4596,4602,4609))/3)
   beam(0,161,x,y,25);nail(x,y,22)
   if f>=4581:
    xx,yy,ss,an=seq(f,4581,701,4596,450,4609,369),seq(f,4595,29,4609,-216,4613,-196,4618,-202),seq(f,4596,.52,4609,.45),seq(f,4594,-17,4609,3,4617,0)
    steak(xx,yy,an,ss);cursor(xx-13,yy+17,-27,1.15,True)
   if j>=3:watch(424,68,68,f-4600)
  else:
   for ix,(st,x,w) in enumerate([('A',-346,91),('piece',-176,204),('of',0,79)]):
    if ix<=j:word(st,x,-210+(ix==1)*9,w if ix!=0 else 55,62 if ix!=1 else 66,coal,'m')
   for i in range(4):
    x=129+75*i
    box(x-35,-259,70,98,None,umber,1)
    if j>=3:word('SHIT'[i],x,-210,56 if i!=2 else 34,78,red,'i')
    beam((i-1.5)*128,246,x,seq(f,4646,-32,4651,-54,4660,-70,4665,-113,4670,30,4682,70),21)
    nail(x,seq(f,4646,-32,4651,-54,4660,-70,4665,-113,4670,30,4682,70),18)
   if j==3:
    with tr(241,-208,0,1.27,.57):burst(0,0,48,156,red,1.3)
   if f>=4670:
    with tr(243,seq(f,4670,-565,4674,-191,4677,-215,4681,-207),seq(f,4670,-9,4675,-5,4682,-2),.9):
     for x in [-141,141]:rack(22,305,x-11,-372)
     plate(-192,-82,384,164,red)
     for y in [-65,48]:stripe(-175,y,350,17,ivory)
     word('REDACTED',0,-4,310,54,ivory,'m')
   dt=max(0,f-4665)
   steak(376-29*dt,-86-10*dt+.67*dt*dt,dt*13,.52+.19*q(f,4665,4677))
   watch(seq(f,4665,385,4692,5),seq(f,4665,36,4677,67,4681,57,4688,70),72,30+dt*7)
   cursor(seq(f,4664,-169,4686,-347),80,seq(f,4665,-20,4679,15),1.2)
 if b and 4655<=f<=4690:cap('PRIOR  //  ILLEGAL ARGUMENTS',640,674,16)


def arms(x,y,j,mode=0,f=0):
 labels=['LOGIC','ASSET','OBJECT','MODEL','NULL']
 if mode:labels=['LOGIC','OBJECT','MODEL']
 for k in sorted(range(len(labels)),key=lambda k:-(abs(k-([0,2,4,1,3,2][j] if not mode else 1)))):
  i=k-(len(labels)-1)/2
  if mode:
   u=x+i*295;v=y+abs(i)*14;an=i*4
  else:
   u=x+i*motion(f,230,221,218,226,195,171)
   v=y+motion(f,*[v0+55*sin(7*k+3*jj)-113*(k==[0,2,4,1,3,2][jj]) for jj,v0 in enumerate([80,63,38,47,49,123])])+310*(1-q(f,4694+k*2,4702+k*2))
   an=i*motion(f,10,9,8,5,-12,-17)+sin(k*3+f*.22)*5
  beam(x+i*116,787,u,v+15,33)
  nail(u,v+39,16)
  slug(u,v,labels[k],249 if mode else 217,90,oil if k%2 else plum,an)
 if not mode:
  reel(640,795,205,(f-4693)*1.5)
def candidate(f,j):
 night(f)
 with tr(640,0,motion(f,0,1,-3,3,-4,0)):
  for side in [-1,1]:
   with tr(0,0,0,side,1):
    wheel(516,236,176,f*2)
    foilbar(0,127,678,21)
  paper(-487,55,974,189)
  s=ly(f,[4699,4706,4712],'You must be...')
  if s:word(s,-206*q(f,4718,4726),149,min(len(s)*56,702-215*q(f,4718,4726)),74,N,'g')
  if j>=2:word('U-' if j==2 else 'U-Um?',239,151,126 if j==2 else 311,83,red,'g')
 arms(640,411,j,f=f)
 if 4726<=f<=4730 or 4749<=f<=4753:
  x=[0,0,610,0,852][j];burst(x,352,15,30,G,2)
 if j<5:cursor(motion(f,237,567,610,915,852,183),motion(f,531,437,352,380,352,582),motion(f,-25,17,-19,17,-15,-26),1.5,j in [2,4])
 if j==5:
  slug(146,611,'^ M',213,93,plum,-12)
  cursor(183,582,-26,1.38)
def spring(x,y,h):
 for i in range(8):
  t=y+i*h/8
  for cl,w in [(K,10),(sky,6),(W,1.3)]:line(x-44,t,x+44,t+h/8,cl,w)
  line(x+44,t+h/8,x-44,t+h/8,N,6)
def switch(f,j):
 night(f)
 with tr(645,357,motion(f,-4,-3,-2,0,0,0)):
  for x in [-485,485]:
   wheel(x,43,184,(f-4766)*1.4);reel(x,-159,76,-(f-4766)*1.8)
  plate(-438,-284,876,161,oil)
  s='What?' if f<4804 else ly(f,[4804,4810,4816],"What's it called?")
  if f>=4770:lit(s,0,-203,min(732,len(s)*70),83)
  if j==1:cap('HISTORY    /    ^ SHIFT M',0,-78,17)
  if j==2:cap('EMPTY',0,-78,18)
  if j>=4:cap('NULL',0,-78,18)
  plate(-610,235,1220,182,B)
  foilbar(-566,261,1132,25)
  y=seq(f,4774,26,4781,128,4787,19,4794,57,4800,31,4806,124,4810,28,4813,125,4819,-6,4825,64,4830,39,4834,43);tilt=seq(f,4805,0,4809,-11.5)
  for x in [-180,180]:
   t=y+50+x*sin(radians(tilt))
   rack(52,273-t,x-26,t);spring(x,t,267-t)
   beam(x*2.5,276,x,t,30)
  with tr(0,y,tilt):
   box(-318,-72,636,184,grad(-315,0,315,0,'#6c4b33','#d8a349',ivory,'#ba8043','#85502e'),N,4,28)
   box(-311,33,622,61,plum,N,3,12)
   hatch(-305,40,610,44,8,a(H,.47),2)
   plate(-316,-88,632,162,grad(0,-88,0,74,'#655083',ind,N),20)
   word('^',-147,-5,77,44,ivory,'b')
   poly([(-64,0),(0,-55),(64,0),(29,0),(29,39),(-29,39),(-29,0)],ivory)
   word('M',166,-7,103,88,ivory,'b')
   if 4816<=f<=4821:burst(245,-67,23,47,G,2)
  cursor(motion(f,-116,-101,-23,134,320,379),y-83 if f<=4815 else seq(f,4815,0,4825,-163,4843,96),motion(f,-17,-15,-9,17,69,95),1.52,j in [1,3])
  if j==5:
   with tr(0,seq(f,4835,427,4847,212),6):paper(-369,-21,738,266);tag('RECITATION   //   RECITATION',0,65,29,red)
def slot(x,y,w,h,t='',hi=False,flip=1):
 with tr(x,y,0,1,flip):
  shade(-w/2,-h/2,w,h,5)
  box(-w/2,-h/2,w,h,foil(-w/2,-h/2,w,h),N,2,6)
  box(-w/2+4,-h/2+4,w-8,h-8,grad(0,-h/2,0,h/2,sand,ivory,milk,sand) if not hi else grad(0,-h/2,0,h/2,oil,'#276674',oil),N,1,4)
  box(-w/2+10,-h/2+10,w-20,h-20,None,teal if hi else gold,1)
  if t:word(t,0,0,w*.60,h*.59,ivory if hi else plum,'m')
  line(-w/2,0,w/2,0,a(K,.33),1.5)
  for u in [-w/2,w/2]:box(u-4,-10,8,20,metal(0,-10,0,20),N,1,2)
def record(f,j):
 night(f,plum)
 with tr(640,356,motion(f,5,3,1,-2,-1,0)):
  for i in [-1,1]:
   with tr(0,0,0,i,1):
    for y in [-122,44]:foilbar(0,y,628,17)
    wheel(479,-27,149,(f-4849)*3)
    wheel(595,132,57,-(f-4849)*4)
    reel(422,283,118,(f-4849)*2)
  txt=["What's","What's that","What's that word","What's that word again","",""][j]
  if 4879<f<=4895:txt="What\'s that word again"
  if txt:lit(txt,0,-217,min(len(txt)*47,1050),77)
  else:
   tag('R E C A L L    /    0 4',0,-240,15,mint)
   for i in [-1,1]:line(i*173,-240,i*423,-240,L,1)
  with tr(0,-33,-4+(f-4849)*.069):
   paper(-781,-75,1562,150)
   if j<=3:
    with tr(seq(f,4849,-520,4874,15,4880,-945),0):
     for i in [-1,0,1]:
      word('RECITATION',i*573,-2,459,77,red,'i')
      tag('//',i*573+288,0,31)
   for i in [-1,1]:
    x=i*536
    box(x-31,-94,62,188,silver(x-31,0,62,0),N,2,6)
    for z in [-80,80]:nail(x,z,10)
  plate(-359,96,718,238,ind)
  for i in range(4):
   y=208+(1-q(f,4853+i*3,4892+i*3))*(162+22*i)
   slot(-243+162*i,y,141,180,'',i in [1,3])
  cursor(-340+205*q(f,4850,4907),172,18,1.24)
def dope(f,j):
 night(f,oil)
 with tr(640,361,motion(f,0,-3,-4,-3,-2,0)):
  dial(0,0,311,-f*.34,a(L,.49))
  for k in range(3):oval(0,0,568+k*11,271+k*10,None,a(mint,.33),1)
  extra=seq(f,4914,0,4923,-32,4930,72,4939,158,4951,234,4964,317,4971,324)
  for side in [-1,1]:
   with tr(0,0,0,side,1):
    for y in [-118,103]:foilbar(0,y,713,22)
    wheel(494,223,115,f*2)
    wheel(549,-191,75,-f*2)
    beam(484,228,360+extra*.5,12)
  if extra>0:
   for k in range(18):
    x=-extra/2+extra*k/18
    poly([(x,-83),(x+extra/18,-97),(x+extra/18,97),(x,83)],grad(x,0,x+extra/18,0,plum,violet if k%2 else N),N,.8)
  for i,s in enumerate('DOPE'):
   x=(i-1.5)*155+(-extra/2 if i<=1 else extra/2)
   slot(x,0,133,186,s,i in [1,3])
  if f>=4927:
   lit('-'+'o-'*sum(f>=o for o in (4926,4934,4947,4960)),0,0,extra+4,31 if j==2 else 41,ivory,'g',N,2)
  for i in [-1,1]:
   with tr(i*(345+extra*.5),0):
    box(-17,-155,34,310,grad(-17,0,17,0,umber,gold,ivory,G,umber),N,2,5)
    for y in [112,-107]:nail(0,y,12)
    for k in range(19):line(-12,-87+k*10,-1+(k%4==0)*10,-87+k*10,N,1)
  x=413+extra*.5
  lit('?',x,-7,69,117,ivory,'g')
  if f>=4963:
   u=seq(f,4963,673,4971,604);paper(u,-424,180,848);foilbar(u-2,-33,22,66)
  cursor(x+18,24,-23,1.24,j>=1)
  for xx in [-275,275]:star(xx,-213,21)
  tag('R E C I T A T I O N',0,-211,17,mint)


def edges(x):
 with tr(x,0):
  box(-28,-20,56,760,metal(-28,0,56,0),N,2)
  for yy in range(0,720,12):line(-25,yy,-10+(yy%60==0)*9,yy,N,1)
  for y in (106,612):
   rack(44,73,-22,y-37)
   nail(0,y,17)
def stay(f,j):
 sheet(f)
 x=seq(f,4972,1223,4977,1014,4996,834,5014,686,5025,538,5032,579,5040,433,5046,464,5057,327)
 with tr(x,0):
  box(-1220,-50,1220,820,rad(-183,308,619,oil,ind,N))
  hatch(-1010,0,1002,720,6,a(mint,.13),.8,-1)
  for y in (74,652):
   foilbar(-1014,y,1011,26);wheel(-79,y,67,f*2)
  for xx in (-590,-828):reel(xx,356,202,f*2)
  for i in [-1,1]:
   beam(-487,354+i*165,-56,358+i*253,34)
  edges(0)
  wheel(-213,361,195,-f*.8)
  wheel(-414,203,62,f*1.8)
  watch(-215,361,156,7+6*int((f-4972)/14)+5*q((f-4972)%14,11,14))
  for r in [216,238,245]:arc(-213,361,r,87,183,ivory if r==238 else G,1)
  for i in range(29):
   with tr(-213,361,99+5.64*i):
    line(220,0,237 if i%4==0 else 228,0,G,1.5)
 xx=motion(f,1222,1192,1168,1164,1140,1103)
 if j>1:
  poly([(xx,69),(1280,0),(1280,720),(xx,646),(xx-21,361)],sand,umber,1)
  poly([(xx,69),(xx-41-13*j,301),(xx-21,361)],grad(xx-92,0,xx,0,a(gold,0),a(umber,.35)),None)
  poly([(xx,646),(xx-110,429),(xx-21,361)],grad(xx-99,0,xx,0,a(gold,0),a(umber,.45)))
  line(xx,70,xx-21,361,N,3);line(xx-21,361,xx,646,N,3)
 if j<2 and f>=4976:
  lit('If',x+(1280-x)*.5,349,133,142,plum)
 elif j==2:title0=ly(f,[4976,5012,5018],'If you could');word(title0,(x+xx-16)/2,356,min(xx-x-117,len(title0)*53),79,plum,'g')
 elif j>=3:
  word('If you could',(x+xx-50)/2,263,xx-x-127,67,plum,'g')
  for k,ch in enumerate('stay'):
   letterx=x+99+(xx-x-211)*k/3
   word(ch,letterx,388+[0,-11,0,17][k],(xx-x-230)/4,81 if k in [0,2] else 105,red,'m')
   line(letterx-44,478,letterx+43,478,red,2)
  for t in [-1,1]:line(xx-61,397+t*51,xx-22,360+t*7,umber,2)
 cursor(xx-64+42*q(f,4992,5013),509-148*q(f,4981,5014),-28-27*q(f,4992,5013),1.48,j>=2)
def fanfold(f,j):
 sheet(f)
 if j==5:
  for t in [203,423,645,863,1087]:
   box(t,57,17,603,grad(t,0,t+17,0,a(umber,0),a(umber,.065),a(milk,.44),a(umber,0)))
  return
 x=seq(f,5058,321,5089,163,5095,120,5099,9)
 box(0,0,x,720,N)
 wheel(x-111,338,198,f)
 watch(x-115,338,138,44+(f-5058)*.64)
 edges(x)
 n=min(7,1+(f-5058)//5);step=seq(f,5058,178,5076,146,5090,126,5099,116)
 colors=[sand,'#e8c5a1','#ceb6d0','#c1dfd0','#ead6ad','#eeb595','#cdbbed']
 for i in range(n):
  l=x+23+i*step
  newstep=step*max(.03,q(f,5057+i*5,5062+i*5))
  hi=i%2
  top=186+hi*31;top2=217-hi*31
  pts=[(l,top),(l+newstep,top2),(l+newstep,605+hi*41),(l,646-hi*41)]
  with project(157,430,pts):
   box(0,0,157,430,grad(0,0,157,0,colors[i],milk,colors[i]),umber,1.5)
   hatch(0,0,157,430,6,a(umber,.18),.6,1 if hi else -1)
   for y in (48,382):line(13,y,144,y,umber,1)
   oval(78,212,71,130,ivory,umber,1.5)
   oval(78,212,66,124,None,gold,1)
   motif(i,78,214,1.13)
   for y in [70,355]:star(78,y,12)
   tag('0%d'%(i+1),78,29,14,umber)
   box(0,0,157,430,grad(0,0,157,0,a(N,.25 if not hi else 0),a(N,0 if not hi else .29)))
 l=x+23+(n-1)*step+newstep
 with project(300,430,[(l,186+31*(n%2)),(1160,153),(1115,628),(l,646-41*(n%2))]):
  box(0,0,300,430,grad(0,0,300,0,sand,milk,ivory),umber,1)
  box(13,17,274,396,None,gold,.8)
 cursor(1134,368,-57,1.44,True)
 txt=['Stay','Stay there','Stay there where','Stay there where you','Stay there where you are'][j]
 word(txt,(x+1238)/2,98,min(1154-x,len(txt)*56),67,plum,'g')
def answer(f,j,idx):
 sheet(f)
 if idx==10:
  for xx in (177,1103):
   for u in [195,220,224,232]:arc(xx,361,u,205 if xx<640 else -25,134,a(umber,.51),.9)
   for i in range(4):
    with tr(xx,360,34+38*i):oval(0,0,246,64,None,a(umber,.19),.9)
  for i in [-1,1]:
   x=640+i*(530-85*q(f,5113,5167))
   dial(x,359,159,f*.8,a(umber,.36))
   wheel(x,361,78,f)
   for y in [172,546]:beam(x,361,x+i*60,y,13)
  if j<2:
   paper(193,307,894,111)
   for i in range(4-j*3):line(316+i*212,313,316+i*212,410,umber,2)
  else:
   plate(234,304,812,117,ivory)
   word('?',637,364,43,60,plum,'g')
   line(685,328,685,396,red,3)
  txt=['So','So again...','So again...','So again... U-','So again... U-Um?','So again... U-Um?'][j]
  word(txt,636,181,min(770,len(txt)*50),71,plum,'g')
  if j>0:
   with tr(640,seq(f,5121,712,5126,538,5129,545),-3+2*q(f,5121,5164)):
    paper(-274,-49,548,98)
    tag('PRIOR   //   LO-O-OVE  x3',0,-1,22,umber)
    for i in [-1,1]:star(i*244,0,14)
  cursor(motion(f,1005,903,764,726,443,534),motion(f,542,510,593,614,506,365),motion(f,-25,-17,-5,22,57,26),1.27)
 else:
  x=motion(f,228,206,198,193,188,183); y=307+30*q(f,5168,5197)
  w=810-20*q(f,5168,5197)
  plate(x,y,w,115,ivory)
  if j<=1:word('?',625,y+58,42,62,plum,'g')
  if j<5:line(seq(f,5174,682,5193,293),y+28,seq(f,5174,682,5193,293),y+89,red,3.5)
  if j>=1:
   with tr(motion(f,576,495,378,294,242,234),160+25*q(f,5169,5197)):
    t='Oh,' if j<=2 else 'Oh, what?'
    box(-102,-32,212,64,N);word(t,0,0,83 if j<=2 else 184,36,ivory,'m')
  if j<4:
   for side in [-1,1]:
    with tr(640,360,0,side,1):
     dial(529,0,122,21*j,a(umber,.49))
     reel(536+97*q(f,5168,5188),0,73,-15*j)
     beam(536+97*q(f,5168,5188),0,540+99*q(f,5168,5188),-236,16)
     beam(536+97*q(f,5168,5188),0,540+99*q(f,5168,5188),236,16)
   with tr(878+182*q(f,5168,5188),542+55*q(f,5168,5188),-9):
    slug(0,0,'< BACK',224,91,red if j==1 else plum)
    cursor(-21,-25,-17,1.22,j==1)
  if j>=3:
   u=(j-2)/3
   box(79,55,1120,566,None,a(N,.76*u),2)
   line(80,615,1201,615,a(umber,.78*u),5)
   for i in range(37):line(85+i*30,581,117+i*30,612,a(umber,.35*u),1)
def finalword(f,j,idx):
 k=idx==13
 sheet(f)
 if not k and j==5:
  night(f,plum)
  dial(640,360,324,57,a(G,.61))
  for ang in range(0,180,30):
   with tr(640,360,ang+(f-5370)*1.5):oval(0,0,666,97,None,a(L,.29),1)
  plate(450,298,380,124,N)
  word('LOVE?',640,360,301,68,ivory,'g');box(0,0,1280,720,a(N,q(f,5377,5381)))
  return
 for side in [-1,1]:
  with tr(640,360,0,side,1):
   for y in [-107,129]:foilbar(292,y,467,21)
   wheel(565,20,145,f*1.5)
   reel(500,-160,57,-f*2)
   beam(563,19,477,-148,26)
   beam(564,21,474,187,27)
   nail(470,192,24)
 plate(174,233,932,284,grad(174,230,1106,515,oil,N,ind),18)
 for i,x in enumerate([400,560,720,880]):
  c='' if k else ['DOPE','LOPE','LOVE','LOVE','LOVE','LOVE'][j][i]
  slot(x,376,140,188,c,i in [1,3],max(.035,abs(cos(pi*q(f,5324+4*i,5332+4*i)))) if not k and i in (0,2) else 1)
 if k:
  text=["What's","What's","What's that word","What's that word again?","What's that word again?",''][j]
  if text:
   text=ly(f,[5270,5278,5284,5291],"What's that word again?")
   word(text,640,144,min(len(text)*43,904),66,plum,'g')
  if j<4:arms(640+1210*q(f,5280,5301),558+205*(1-q(f,5275,5279)),j,True)
  cursor(seq(f,5277,273,5280,292,5296,1232,5319,309),motion(f,550,550,556,552,527,376),motion(f,-32,-36,-38,-50,-23,-19),1.24,j in [1,2,3])
 else:
  if j>=3:lit('?',1020,372,58,97)
  if j>=1:
   text=['','-o-','-o-o-','-o-o-o-','-o-o-o-'][j]; word(text,640,143,len(text)*48,46,red,'g')
  else:tag('R E C A L L',640,144,18,umber)
  slug(905,588+16*(j==4),'ENTER',263,81,plum if j<4 else red)
  cursor(motion(f,310,354,565,807,896),motion(f,381,474,536,541,587),motion(f,-15,-17,-25,-25,-11),1.28,j==4)
