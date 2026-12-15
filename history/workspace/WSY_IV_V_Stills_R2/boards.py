# WSY • private discussion stills. Uses the existing VI press primitives.
import sys,os
from pathlib import Path
out=Path(__file__).resolve().parent
base=out.parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(base/'WSY_VI_Climax_R2/src'))
from press import *
import press as ps
from key import wheel,metal,rack,lever
from PIL import Image,ImageDraw,ImageFont
import json
from functools import lru_cache
ivory='#fff0c9';coal='#14192d';teal='#59b9ab';mint='#b7e8ce';oil='#174654';ind='#23264e';red='#c94130';hot='#fc7147';gold='#d58a32';umber='#72332c';plum='#4a2e64';violet='#79549a';sky='#aac5db';milk='#fff9ed';sand='#eed6a7'
shots=[
('IV-i','三轨检索',4113,4246,[4116,4141,4169,4196,4228,4246],'中轨换旧稿，副轨追物件。最像她的一张多停半拍，整台检索舱缩入阵列。'),
('IV-j','最后一张退件',4247,4554,[4301,4424,4434,4466,4502,4550],'代理挤向同一出口。限流后纸片继续飞，最后一张背朝上，箭尖还没翻开就被收走。'),
('V-a','又一次假设',4555,4643,[4559,4575,4596,4606,4618,4630],'一个字位撑开整台打字机。他把第三幕的牛排当作 piece，熟练地填上去。'),
('V-b','失言',4644,4692,[4646,4654,4662,4666,4674,4689],'三个词依次敲下，四字母一起落纸。封条慢一步砸下，牛排震飞，慢表滚出。'),
('V-c','五个抢答者',4693,4765,[4699,4713,4726,4736,4751,4765],'五根字杆轮流抢到最前，箭头扑空两次。最后只好去按切换键。'),
('V-d','切换三次',4766,4848,[4770,4785,4798,4809,4819,4844],'第一次退格，第二次压歪键帽，第三次把自己弹飞。空槽吐出旧纸带。'),
('V-e','背过的词',4849,4909,[4854,4862,4870,4877,4889,4907],'旧记录卷过读头，again 触发倒转，字被抽走，留下四个等宽印位。'),
('V-f','把问号拉长',4910,4971,[4914,4924,4934,4947,4961,4970],'金规合拢，他从问号借力。拖音撑开风箱，纸边从最末一节露出来。'),
('V-g','留一下',4972,5057,[4977,4995,5014,5025,5039,5055],'一秒一格，慢表带着卷轴往回收。他抓紧纸边，stay 被拉出一道折痕。'),
('V-h','七折回忆',5058,5112,[5062,5069,5078,5085,5092,5107],'折缝依次漏出桌脚、茄子、猫爪、蘑菇、花苞、掌纹和乱发。最后一折翻白。'),
('V-i','知道答案',5113,5167,[5116,5124,5131,5142,5152,5167],'旧记录已有答案。箭尖快要点下时绕开，沿着纸面退回空行。'),
('V-j','再问一次',5168,5197,[5169,5173,5178,5183,5190,5197],'只退一次格。空行慢慢变成回忆的取景框，问话压低，等她出现。'),
('V-P1','反扣便签',5198,5275,[5208,5223,5236,5247,5257,5268],'沿用 A21 的回忆 #0005。她把提示反扣，留给他自己回答。'),
('V-k','自己想',5276,5320,[5277,5283,5290,5296,5306,5319],'呼应反扣便签。箭头将抢答的字杆推到纸外，二、四位仍保持定位。'),
('VI-S1','换两个字母',5321,5381,[5323,5331,5341,5352,5363,5376],'O、E 原位不动，D、P 翻成 L、V。问号落下，回车后打开揭名的夜色。')]
def foil(x,y,w,h):
 return grad(x,y,x+w,y+h,'#804423','#de9f48','#fff4b6','#dfa44a','#b9722a','#fae2a1','#9c5127')
def shade(x,y,w,h,r=6):
 for dx,dy,op in [(8,14,.20),(4,8,.28),(2,4,.38)]:box(x+dx,y+dy,w,h,a(K,op),None,1,r)
def hatch(x,y,w,h,step=6,col=a(N,.23),k=1,flip=1):
 with tr(x,y):
  clip(0,0,w,h)
  p=sk.Path()
  for i in range(-int(h),int(w+h),step):p.moveTo(i,0);p.lineTo(i+h*flip,h)
  path(p,None,col,k)
def plate(x,y,w,h,c=oil,r=9):
 shade(x,y,w,h,r)
 box(x,y,w,h,foil(x,y,w,h),K,2,r)
 box(x+5,y+5,w-10,h-10,c,coal,1,r*.6)
 box(x+9,y+9,w-18,h-18,None,a(ivory,.55),.8,r*.45)
 for xx in (x+15,x+w-15):
  for yy in (y+15,y+h-15):bolt(xx,yy,4.7)
def foilbar(x,y,w,h):
 box(x,y,w,h,metal(x,y,0,h),K,1.4,2)
 line(x+2,y+h*.27,x+w-2,y+h*.27,ivory,1)
 for i in range(4,int(w),8):line(x+i,y+h*.73,x+i,y+h-1,a(K,.5),.8)
def beam(x,y,X,Y,w=23):
 with tr(x,y,degrees(atan2(Y-y,X-x))):
  t=hypot(X-x,Y-y)
  box(-w*.5,-w*.5,t+w,w,metal(0,-w*.5,0,w),K,2,w*.47)
  line(2,0,t-2,0,K,w*.24)
  for u in (0,t):bolt(u,0,w*.36)
def burst(x,y,n,r,c=ivory,k=1):
 rng=random.Random(188)
 for i in range(n):
  ang=rng.uniform(0,360)
  with tr(x,y,ang):
   d=r*rng.uniform(.77,1.1)
   poly([(d,-k),(d+r*rng.uniform(.07,.64),0),(d,2*k)],c)
def lit(s,x,y,w,h,c=ivory,font='g',o=N,d=4):
 word(s,x+d+1,y+d*1.6,w,h,N,font,N,4)
 word(s,x+d,y+d,w,h,red if c==ivory else umber,font,o,2.3)
 word(s,x,y,w,h,c,font,o,1.7)
def stripe(x,y,w,h,c=hot,cl=N):
 box(x,y,w,h,cl)
 hatch(x,y,w,h,28,c,11)
def silver(x,y,w,h):return grad(x,y,x+w,y+h,'#4d5a77','#95b3c1',W,'#61768c','#dbe5ea','#334663')
def night(f,col=oil):
 box(-150,-150,1600,1040,rad(600,332,760,col,ind,N))
 for i in range(0,1280,5):line(i,0,i,720,a(A,.085),.7)
 for i in range(0,720,40):line(0,i,1280,i,a(A,.105),.7)
 for side in [0,1]:
  x=45+1190*side
  dial(x,350,300,f*.1,a(mint,.15))
  for j in range(3):oval(x,350,255+j*20,435-j*20,None,a(mint,.13),.8)
 for i in [-1,1]:
  with tr(640,360,0,i,1):
   for j in [0,1]:
    with tr(0,0,0,1,[1,-1][j]):
     box(387,312,220,2,a(L,.65));line(604,310,604,118,a(L,.65),1)
     cross(604,312,10,G)
def paper(x,y,w,h,col=ivory):
 shade(x,y,w,h,2)
 box(x,y,w,h,grad(x,y,x+w*.88,y+h,sand,col,milk,col,sand),umber,1.2)
 for yy in (y+9,y+h-9):
  line(x+5,yy,x+w-5,yy,a(umber,.5),.8)
  for i in range(14,int(w-9),16):box(x+i,yy-2,6,4,a(umber,.36))
def sheet(f):
 box(0,0,1280,720,rad(640,310,795,milk,'#f8efd9','#dec69c'))
 for x in (32,1248):
  line(x,36,x,684,umber,1);line(x+4,36,x+4,684,a(umber,.4),.8)
  for h in range(46,676,7):line(x,h,x+(-1 if x>640 else 1)*(16 if h%35==11 else 7),h,a(umber,.6),.75)
 for y in (39,681):
  for j in range(15):
   p=[(i,y+sin(i*.018+j*.19)*8+sin(i*.059+j*.17)*6) for i in range(56,1226,3)]
   ln(p,a(plum,.43),.6)
  for x in (32,1248):star(x,y,17)
 dial(640,363,282,-f*.12,a(umber,.12))
def watch(x,y,r,t):
 with tr(x,y,t*.14,r/100):
  dot(6,11,104,a(N,.5));dot(0,-119,15,None,N,10);dot(0,-119,15,None,G,6)
  rack(26,20,-13,-117)
  for rr,c in [(105,N),(102,foil(-91,-53,181,106)),(95,N),(90,gold),(88,ivory)]:dot(0,0,rr,c)
  tick(0,0,85,60,0,N,1.5,5,15)
  for i in range(12):
   xx,yy=pol(0,0,58,i*30-90);tag(str(i or 12),xx,yy,13,umber,'g')
  dot(0,0,43,None,gold,1);dial(0,21,17,t,umber)
  with tr(0,0,t):
   poly([(-5,4),(0,-81),(5,4),(0,18)],red,N,1.2)
  with tr(0,0,-54):poly([(-4,1),(0,-46),(4,1)],N)
  bolt(0,0,7);arc(0,0,97,208,77,W,2)
  star(-76,-62,9)
def nail(x,y,r=14):
 dot(x,y,r,N);dot(x,y,r-2,foil(x-r,y-r,r*2,r*2));bolt(x,y,r*.53)
def motif(i,x,y,s=1):
 with tr(x,y,0,s):
  if i==0:
   poly([(-45,-46),(44,-46),(44,-23),(-45,-23)],gold,N,3)
   poly([(-13,-22),(17,-22),(12,37),(-20,37)],umber,N,3)
   for t in [-8,0,8]:line(t,-20,t-6,34,sand,1)
   box(-23,31,39,12,plum,N,2);star(-5,37,7)
  if i==1:
   draw('M27 -30 C3 -32 15 -5 -32 2 C-79 16 -36 62 4 35 Q43 17 27 -30Z',plum,N,3)
   draw('M-39 14 Q-30 37 12 16',None,H,3)
   draw('M19 -33 Q35 -52 49 -45 L34 -32 L43 -11 L26 -18 L9 -8Z',teal,N,3)
  if i==2:
   for j in range(4):
    with tr(-39+26*j,-13-17*(j in [1,2]),-39+26*j):oval(0,0,10,15,plum,N,2)
   draw('M-29 13 Q0 -22 29 13 Q52 53 3 38 Q-55 54 -29 13Z',plum,N,2)
  if i==3:
   with tr(0,0,-24):
    draw('M-48 -5 Q-38 -65 14 -51 Q45 -46 48 -5Z',hot,N,3)
    oval(0,-5,48,12,sand,N,2)
    draw('M-12 -10 L-18 38 Q0 53 18 38 L12 -10Z',ivory,N,3)
    for xx in [-20,0,17]:dot(xx,-26-10*(xx==0),5,W)
  if i==4:
   draw('M0 48 Q-1 12 3 0 M0 31 Q-25 -8 -42 17 Q-25 37 0 31 M1 22 Q28 -14 44 2 Q33 28 1 22',teal,N,3)
   draw('M0 14 Q-53 -22 0 -59 Q53 -22 0 14Z',violet,N,3)
   draw('M0 -56 Q-14 -23 0 12 Q20 -24 0 -56',None,H,2)
  if i==5:
   draw('M-19 43 L-48 -8 Q-53 -22 -42 -18 L-23 -3 L-29 -40 Q-28 -50 -19 -44 L-9 -12 L-9 -51 Q-3 -62 3 -52 L6 -12 L15 -48 Q26 -53 26 -42 L20 -9 L34 -31 Q44 -37 45 -26 L31 21 L18 43Z',sand,N,3)
   draw('M-22 -4 Q11 -2 1 28 M-13 -9 Q1 6 24 1',None,red,2)
  if i==6:
   draw('M-49 41 Q-22 -10 -3 20 C-62 -63 69 -81 31 -21 C47 -62 -41 -44 3 16 Q20 -15 49 41Z',plum,N,3);star(26,7,22)
@cache(None)
def old(i):
 p=base/'Argon_Style_01'/'I-P1_0001'/('I-P1_0001_turn_v0%d.png'%[1,6,7,8][i%4])
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy(p.read_bytes()))
def card(x,y,ang,s,i=0,back=False):
 with tr(x,y,ang,s):
  paper(-164,-115,328,230)
  if back:
   box(-150,-99,300,197,None,umber,1)
   for j in range(11):line(-125,-72+j*15,0,-72+j*15,a(umber,.42),.85)
   dot(80,-31,46,None,red,3);dot(80,-31,41,None,red)
   with tr(78,-30,-15):word('429',0,0,97,43,red,'i')
   for k in range(34):box(23+3*k,48,1+k%3,22,umber)
  else:
   pic(old(i),-151,-98,302,170)
   tag('PROOF   /   %02d'%[1,6,7,8][i%4],-88,87,12,plum)
   for j,c in enumerate([teal,plum,hot,G]):box(71+19*j,82,16,11,c)
  poly([(139,115),(164,91),(164,115)],gold,umber)


def lock():
 with tr(1169,77,4,.79):
  arc(0,-24,37,180,180,N,19);arc(0,-24,37,180,180,G,12)
  plate(-77,-27,154,89,oil)
  tag('36.8 C',0,-1,21,ivory,'g')
  tag('DO_NOT_EVICT',0,35,11,L)
def archive(f,j):
 night(f)
 if f==4246 or f>=4247:
  count=[8,40,40,40,40,40][j] if f>=4247 else 1
  stop=min(4430,f)
  with tr(640,360,-3 if f<4430 else 0):
   if f<4521:
    for t in range(count):
     y=-226+114*(t//8);x=-527+150*(t%8)
     with tr(x,y,0,1.27):
      pic('m%d%d'%((t+t//8)%4,(stop//3+t)%4),-52,-40)
      if t%4==1 or count==1:card(0,5,0,.25,t%4)
      for u in [-51,51]:bolt(u,0,5)
     if t%8!=7:
      foilbar(x+60,y-9,28,18)
    for k in range(1 if count<=8 else 5):
     yy=-225+114*(k%5)
     p=[(-660,yy),(200,yy),(476,0),(660,0)]
     for co,w in [(N,21),(G,16),(ivory,11)]:ln(p,co,w)
     for i in range(8):box(-640+i*112+stop%112,yy-3,7,6,N)
    tag('AGENTS   /   %02d'%count,-438,-322,20,ivory)
    tag('DIRECTIVE   //   NEVER STOP',232,-322,15,ivory)
    if count<=8:
     for n in range(8,40):
      xx=-527+150*(n%8);yy=-226+114*(n//8)
      box(xx-67,yy-48,134,96,None,a(mint,.28),1)
      cross(xx,yy,9,a(G,.55))
     plate(-360,-120,720,302,ind)
     if count==1:
      card(-162,34,-7,.96,3)
      word('RETRY',163,-14,251,94,ivory,'i')
      cursor(182,50,-22,1.35)
     else:
      for ii in range(4):card(-219+152*ii,28,-14+8*ii,.67,ii)
      word('x 8',0,140,87,36,mint,'i')
    if count>1 and f<4430:
     for l in range(2 if count==8 else 13):
      card(-410+83*l,(-148 if count==8 else -182+l*32)+43*sin(l*8),-29+53*sin(l*17),.29+.028*l,l%4)
     if count==40:
      cursor(361,181,-23,1.4)
      plate(-603,267,581,66,oil)
      tag('REQ 36,411   /   MSG 487   /   AUDITOR',-311,298,15,ivory)
   if f<4430:return
   if f<4521:
    box(-730,-430,1460,910,a(N,.63))
    with tr(0,0,-8 if j<3 else -4):
     for yy in [-117,88]:
      stripe(-840,yy,1700,32,G)
     plate(-518,-94,1036,188,grad(0,-90,0,90,red,umber),4)
     word('ERR_429',-177,-5,576,116,ivory,'i')
     word('RATE  LIMIT',304,-23,262,55,ivory,'i')
     tag('LOCKED',301,35,22,ivory)
    for t in range(13 if j==2 else 6 if j==3 else 0):
     card(-620+t*106,(-230 if t%2 else 240)+96*sin(t*36)+(j-2)*190,(-42+t*23)*.79,.27+(t%4)*.1,t%4)
    if j>=3:
     card(455 if j==3 else 276,107 if j==3 else 148,34 if j==3 else -9,.83 if j==3 else 1.13,0,True)
     cursor(490 if j==3 else 361,246 if j==3 else 180,-32,1.4)
   else:
    dial(0,0,194,5,a(mint,.29))
    for side in [-1,1]:
     with tr(0,0,0,side,1):
      foilbar(65,-4,296,8);wheel(387,0,27,13)
    plate(-64,-70,128,140,N)
    line(0,-26,0,28,ivory,5)
  return
 with tr(640,360,[-4,-2,0,1,3,0][j],[.94,.99,1,1.04,1.11,1][j]):
  for k,x in enumerate([-382,0,382]):
   w=440 if k==1 else 248
   plate(x-w/2,-488,w,976,oil if k==1 else B)
   for edge in [-1,1]:
    xx=x+edge*(w/2-22)
    for yi in range(-460,440,24):box(xx-5,yi+(f*4)%24,10,15,ivory)
    for yy in [-175,174]:wheel(xx,yy,31,f*3)
   with tr(x,0):
    clip(-w/2+32,-478,w-64,950)
    for n in range(-2,3):
     y=n*271+[108,0,-76,4,0,0][j]*(1 if k==1 else 1.46)
     if k==1:card(0,y,0,1.08,(n+[0,0,1,2,3,3][j])%4)
     else:
      paper(-92,y-103,184,206)
      motif((k+n+j)%7,0,y,1.22)
      tag('REF  /  %02d'%((k+n+j)%7+1),0,y+82,10,umber)
  for sign in [-1,1]:
   foilbar(-602,sign*148-6,1204,12)
   for xx in [-584,584]:wheel(xx,sign*148,38,sign*f)
  for xx in [-185,185]:
   for yy in [-112,112]:
    u=1 if xx<0 else -1;v=1 if yy<0 else -1
    ln([(xx+36*u,yy),(xx,yy),(xx,yy+35*v)],mint,5)
  plate(-296,-324,592,100,N);lit('SEARCHING',0,-275,482,57,ivory,'i',N,2)
  plate(-162,201,324,74,red if j==4 else plum)
  word('RETRY   /   0%d'%(j*2+1),0,237,249,33,ivory,'c')
  cursor(78,252,-23,1.23,j%2==0)
def reel(x,y,r,t):
 with tr(x,y,t,r/100):
  for rr,c in [(104,N),(100,foil(-87,-69,165,176)),(94,N),(90,ind)]:dot(0,0,rr,c)
  for k in range(12):dot(0,0,85-2*k,None,a(H,.29),.8)
  for i in range(6):
   with tr(0,0,60*i):
    draw('M-9 -24 L-28 -68 Q0 -84 28 -68 L9 -24Z',oil,gold,2)
    bolt(0,-87,4)
  tick(0,0,94,120,0,ivory,.9,5,8)
  dot(0,0,26,foil(-19,-17,38,36),K,2);dot(0,0,16,N);star(0,0,13)
def slug(x,y,s,w=130,h=69,co=plum,ang=0,sc=1):
 with tr(x,y,ang,sc):
  box(-w/2+2,-h/2+10,w,h,metal(-w/2,0,w,0),N,3,8)
  plate(-w/2,-h/2,w,h,co,8)
  word(s,0,-1,w-46,h*.47,ivory,'c')
def deck(f):
 plate(-620,63,1240,401,grad(0,65,0,450,oil,N,ind),33)
 for side in [1,-1]:
  with tr(0,0,0,side,1):
   reel(472,5,125,side*f*3)
   beam(475,8,535,207,32)
   for i in range(5):foilbar(377,186+i*11,137,5)
   for i in range(7):
    with tr(0,424,21+i*9+(f%18)*.14):
     beam(0,-98,0,-398,14)
     box(-12,-424,24,31,metal(-12,0,24,0),N,1)
 arc(0,437,352,201,138,G,2)
 tick(0,437,345,144,0,L,1,6,18)
 for k in range(2):
  for i,letter in enumerate(['QWERTYUIOP','ASDFGHJKL'][k]):
   x=(i-4.5+.5*k)*92;y=263+k*73+.00018*x*x
   with tr(x,y,0,1,.79):
    dot(0,7,39,N);dot(0,0,37,foil(-26,-30,50,55),N,2)
    dot(0,0,31,ind,ivory,1)
    tag(letter,0,0,24,ivory,'g')
def steak(x,y,ang,s):
 with tr(x,y,ang,s):
  oval(0,40,95,21,a(N,.3))
  draw('M-87 -9 Q-95 -37 -54 -41 L23 -53 Q78 -56 88 -18 L86 16 Q82 36 40 42 L-38 54 Q-86 51 -87 25Z',umber,N,3)
  draw('M-81 -1 Q-29 27 84 -15 L80 17 Q54 40 -51 46 Q-79 44 -81 22Z','#ea8070',ivory,3)
  for i in range(-60,67,10):line(i,15-.23*i,i+12,31-.23*i,a(umber,.5),1)
  draw('M-87 -12 Q-90 -50 21 -56 Q76 -54 88 -22 C92 11 -87 37 -87 -12Z',red,N,3)
  for k in range(6):line(-64+k*22,-30-8*sin(k*.8),-46+k*22,3-k*3,umber,6)
  motif(3,19,-35,.44)
def pressbed(f):
 for side in [1,-1]:
  with tr(0,0,0,side,1):
   foilbar(0,-81,714,44)
   wheel(587,-70,75,f*3)
   beam(567,-78,502,-244,28)
 paper(-493,-422,986,402)
 for x in [-461,461]:
  for i in range(13):
   box(x-7,-410+i*30,14,16,N,None,1,2)
 line(-432,-302,432,-302,red,1.4)
 line(-432,-118,432,-118,red,1)
 tag('C O M P L E X    T A S K S     /     F A I L    1   W O R D',0,-327,13,umber)
def typeintro(f,j,b):
 night(f,plum)
 if not b and j==0:
  dial(640,360,267,4,a(H,.54))
  for u in [-1,1]:
   with tr(640,360,0,u,1):
    foilbar(115,-6,476,12);reel(472,0,85,22);beam(123,0,338,-194)
  plate(522,251,236,218,oil);lit('If',635,349,115,126)
  return
 zoom=[1, .91,1,1.12,1.19,1.15][j] if not b else [1.17,1.21,1.25,1.22,1.19,1.02][j]
 with tr(640,475 if not b else 490,[-3,-2,0,0,2,2][j] if not b else [2,1,-2,-4,4,2][j],zoom):
  deck(f);pressbed(f)
  if not b:
   for ix,(st,x,w) in enumerate([('If',-346,100),("you're",-140,265),('a',45,53),('piece',200,220)]):
    if ix<j:word(st,x,-213 if ix in [1,3] else -220,w,85 if ix!=2 else 55,coal,'g')
   x=[-280,-280,12,97,330,330][j]
   line(x,-263,x,-151,red,4)
   foilbar(-515,-40,1030,17)
   beam(0,161,x,-56,25);nail(x,-56,22)
   if j>=2:
    xx,yy,ss,an=[(450,29,.46,-17),(405,-95,.59,-12),(377,-213,.5,3),(368,-202,.47,0)][j-2]
    steak(xx,yy,an,ss);cursor(xx-13,yy+17,-27,1.15,True)
   if j>=3:watch(424,68,68,f-4600)
  else:
   for ix,(st,x,w) in enumerate([('A',-346,91),('piece',-176,204),('of',0,79)]):
    if ix<=j:word(st,x,-210+(ix==1)*10,w,79,coal,'g')
   for i in range(4):
    x=129+75*i
    box(x-35,-259,70,98,None,umber,1)
    if j>=3:word('SHIT'[i],x,-210,56 if i!=2 else 34,78,red,'i')
    beam((i-1.5)*128,246,x,[-32,-54,-70,-103,42,70][j],21)
    nail(x,[-32,-54,-70,-103,42,70][j],18)
   if j==3:
    with tr(241,-208,0,1.27,.57):burst(0,0,48,156,red,1.3)
   if j>=4:
    with tr(243,-207,-5 if j==4 else -2,.9):
     for x in [-141,141]:rack(22,305,x-11,-372)
     plate(-192,-82,384,164,red)
     for y in [-65,48]:stripe(-175,y,350,17,ivory)
     word('REDACTED',0,-4,312,66,ivory,'i')
   steak([376,392,378,175,-52,-318][j],[-92,-82,-83,-57,-84,41][j],j*27,.52 if j<4 else .71)
   watch([385,382,378,374,271,106][j],[34,33,34,36,58,69][j],72,30+j*16)
   cursor(-169-35*j,80,15 if j>=4 else -20,1.2)
 if b and j>0:cap('PRIOR  //  ILLEGAL ARGUMENTS',640,674,16)


def arms(x,y,j,mode=0):
 labels=['LOGIC','ASSET','OBJECT','MODEL','NULL']
 if mode:labels=['LOGIC','OBJECT','MODEL']
 for k in sorted(range(len(labels)),key=lambda k:-(abs(k-([0,2,4,1,3,2][j] if not mode else 1)))):
  i=k-(len(labels)-1)/2
  if mode:
   u=x+i*295;v=y+abs(i)*14;an=i*4
  else:
   u=x+i*[230,221,218,226,195,171][j]
   v=y+[80,63,38,47,49,123][j]+55*sin(7*k+3*j)
   if k==[0,2,4,1,3,2][j]:v-=113
   an=i*[10,9,8,5,-12,-17][j]+sin(k*3+j)*5
  beam(x+i*116,787,u,v+15,33)
  nail(u,v+39,16)
  slug(u,v,labels[k],249 if mode else 217,90,oil if (k+j)%2 else plum,an)
 if not mode:
  reel(640,795,205,j*19)
def candidate(f,j):
 night(f)
 with tr(640,0,[0,1,-3,3,-4,0][j]):
  for side in [-1,1]:
   with tr(0,0,0,side,1):
    wheel(516,236,176,f*2)
    foilbar(0,127,678,21)
  paper(-487,55,974,189)
  word('You' if j==0 else 'You must be...',-206 if j>=2 else 0,149,217 if j==0 else (487 if j>=2 else 702),74,N,'g')
  if j>=2:word('U-' if j==2 else 'U-Um?',239,151,126 if j==2 else 311,83,red,'g')
 arms(640,411,j)
 if j in [2,4]:
  x=[0,0,610,0,852][j];burst(x,352,15,30,G,2)
 if j<5:cursor([237,567,610,915,852,192][j],[531,437,352,380,352,521][j],[-25,17,-19,17,-15,32][j],1.5,j in [2,4])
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
 with tr(645,357,[-4,-3,-2,0,0,0][j]):
  for x in [-485,485]:
   wheel(x,43,184,19*j);reel(x,-159,76,-26*j)
  plate(-438,-284,876,161,oil)
  s=['What?','What?','What?', "What's","What's it called?","What's it called?"][j]
  lit(s,0,-203,353 if j<4 else 732,83)
  if j==1:cap('HISTORY    /    ^ SHIFT M',0,-78,17)
  if j==2:cap('EMPTY',0,-78,18)
  if j>=4:cap('NULL',0,-78,18)
  plate(-610,235,1220,182,B)
  foilbar(-566,261,1132,25)
  y=[26,133,62,105,13,43][j];tilt=[0,0,-3,-11.5,-11.5,-11.5][j]
  for x in [-180,180]:
   t=y+50+x*sin(radians(tilt))
   rack(52,273-t,x-26,t);spring(x,t,267-t)
   beam(x*2.5,276,x,t,30)
  with tr(0,y,tilt):
   box(-318,-72,636,184,foil(-315,0,630,0),N,4,28)
   box(-311,33,622,61,plum,N,3,12)
   hatch(-305,40,610,44,8,a(H,.47),2)
   plate(-316,-88,632,162,grad(0,-88,0,74,'#655083',ind,N),20)
   word('^',-147,-5,77,44,ivory,'b')
   poly([(-64,0),(0,-55),(64,0),(29,0),(29,39),(-29,39),(-29,0)],ivory)
   word('M',166,-7,103,88,ivory,'b')
   if j==4:burst(245,-67,23,47,G,2)
  cursor([-116,-101,-23,134,320,379][j],[y-100,y-71,y-115,y-88,-112,96][j],[-17,-15,-9,17,69,95][j],1.52,j in [1,3])
  if j==5:
   with tr(0,235,6):paper(-369,-21,738,266);tag('RECITATION   //   RECITATION',0,65,29,red)
def slot(x,y,w,h,t='',hi=False,flip=1):
 with tr(x,y,0,1,flip):
  shade(-w/2,-h/2,w,h,5)
  box(-w/2,-h/2,w,h,foil(-w/2,-h/2,w,h),N,2,6)
  box(-w/2+4,-h/2+4,w-8,h-8,grad(0,-h/2,0,h/2,sand,ivory,milk,sand) if not hi else grad(0,-h/2,0,h/2,oil,'#276674',oil),N,1,4)
  box(-w/2+10,-h/2+10,w-20,h-20,None,teal if hi else gold,1)
  if t:word(t,0,0,w*.67,h*.63,ivory if hi else plum,'g')
  line(-w/2,0,w/2,0,a(K,.33),1.5)
  for u in [-w/2,w/2]:box(u-4,-10,8,20,metal(0,-10,0,20),N,1,2)
def record(f,j):
 night(f,plum)
 with tr(640,356,[5,3,1,-2,-1,0][j]):
  for i in [-1,1]:
   with tr(0,0,0,i,1):
    for y in [-122,44]:foilbar(0,y,628,17)
    wheel(479,-27,149,45*j)
    wheel(595,132,57,-64*j)
    reel(422,283,118,30*j)
  txt=["What's","What's that","What's that word","What's that word again","",""][j]
  if txt:lit(txt,0,-217,min(len(txt)*47,1050),77)
  else:
   tag('R E C A L L    /    0 4',0,-240,15,mint)
   for i in [-1,1]:line(i*173,-240,i*423,-240,L,1)
  with tr(0,-33,-4+j*.7):
   paper(-781,-75,1562,150)
   if j<=3:
    with tr((j-3)*103,0):
     for i in [-1,0,1]:
      word('RECITATION',i*573,-2,459,77,red,'i')
      tag('//',i*573+288,0,31)
   for i in [-1,1]:
    x=i*536
    box(x-31,-94,62,188,silver(x-31,0,62,0),N,2,6)
    for z in [-80,80]:nail(x,z,10)
  plate(-359,96,718,238,ind)
  for i in range(4):
   y=208+max(0,4-j)*38+i*max(0,4-j)*6
   slot(-243+162*i,y,141,180,'',i in [1,3])
  cursor(-340+41*j,172,18,1.24)
def dope(f,j):
 night(f,oil)
 with tr(640,361,[0,-3,-4,-3,-2,0][j]):
  dial(0,0,311,-f*.34,a(L,.49))
  for k in range(3):oval(0,0,568+k*11,271+k*10,None,a(mint,.33),1)
  extra=[0,-36,95,191,287,324][j]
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
  if j>=2:
   lit('-'+'o-'*min(j,4),0,0,extra+4,31 if j==2 else 41,ivory,'g',N,2)
  for i in [-1,1]:
   with tr(i*(345+extra*.5),0):
    box(-17,-155,34,310,metal(-17,0,34,0),N,2,5)
    for y in [112,-107]:nail(0,y,12)
    for k in range(19):line(-12,-87+k*10,-1+(k%4==0)*10,-87+k*10,N,1)
  x=413+extra*.5
  lit('?',x,-7,69,117,ivory,'g')
  if j==5:
   paper(609,-424,180,848);foilbar(607,-33,22,66)
  cursor(x+18,24,-23,1.24,j>=1)
  for xx in [-275,275]:star(xx,-213,21)
  tag('R E C I T A T I O N',0,-211,17,mint)


def drawscene(idx,j):
 f=shots[idx][4][j]
 if idx<2:
  archive(f,j)
  if f<4521:lock()
 elif idx<4:typeintro(f,j,idx==3)
 elif idx==4:candidate(f,j)
 elif idx==5:switch(f,j)
 elif idx==6:record(f,j)
 elif idx==7:dope(f,j)
 else:late(idx,f,j)
def imagefor(idx,j):
 f=shots[idx][4][j]
 if idx in (3,4,21):
  v=cv.VideoCapture(str(base/'Review_07_full/WSY_I-IX_A21_Star_VI-R3.1.mp4')); v.set(1,f);ok,z=v.read();v.release()
  assert ok
  return Image.fromarray(cv.cvtColor(z,cv.COLOR_BGR2RGB))
 if idx<11:
  from act4 import show
  return Image.fromarray(render(lambda _:show(idx,j,f),f))
 return Image.fromarray(render(lambda _:drawscene(idx-9,j),f))
def preview(s,e):
 outim=Image.new('RGB',(6*302,(e-s)*172))
 for i in range(s,e):
  print(i,flush=True)
  for j in range(6):
   im=imagefor(i,j);outim.paste(im.resize((300,169),Image.Resampling.LANCZOS),(j*302,(i-s)*172))
 outim.save(out/('proof%d.jpg'%s),quality=93)


def edges(x):
 with tr(x,0):
  box(-28,-20,56,760,metal(-28,0,56,0),N,2)
  for yy in range(0,720,12):line(-25,yy,-10+(yy%60==0)*9,yy,N,1)
  for y in (106,612):
   rack(44,73,-22,y-37)
   nail(0,y,17)
def stay(f,j):
 sheet(f)
 x=[1008,838,683,551,429,353][j]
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
  watch(-215,361,156,[8,12,18,24,31,40][j])
  for r in [216,238,245]:arc(-213,361,r,87,183,ivory if r==238 else G,1)
  for i in range(29):
   with tr(-213,361,99+5.64*i):
    line(220,0,237 if i%4==0 else 228,0,G,1.5)
 xx=[1222,1192,1168,1164,1140,1103][j]
 if j>1:
  poly([(xx,69),(1280,0),(1280,720),(xx,646),(xx-21,361)],sand,umber,1)
  poly([(xx,69),(xx-41-13*j,301),(xx-21,361)],grad(xx-92,0,xx,0,a(gold,0),a(umber,.35)),None)
  poly([(xx,646),(xx-110,429),(xx-21,361)],grad(xx-99,0,xx,0,a(gold,0),a(umber,.45)))
  line(xx,70,xx-21,361,N,3);line(xx-21,361,xx,646,N,3)
 if j<2:
  lit('If',x+(1280-x)*.5,349,133,142,plum)
 elif j==2:word('If you',913,356,344,106,plum,'g')
 else:
  word('If you could',(x+xx-50)/2,263,xx-x-127,67,plum,'g')
  for k,ch in enumerate('stay'):
   letterx=x+99+(xx-x-211)*k/3
   word(ch,letterx,388+[0,-11,0,17][k],(xx-x-230)/4,91 if k in [0,2] else 118,red,'g')
   line(letterx-44,478,letterx+43,478,red,2)
  for t in [-1,1]:line(xx-61,397+t*51,xx-22,360+t*7,umber,2)
 cursor(xx-22 if j>=2 else xx-64,361 if j>=2 else 509-j*48,-55 if j>=2 else -28,1.48,j>=2)
def fanfold(f,j):
 sheet(f)
 if j==5:
  for t in [203,423,645,863,1087]:
   box(t,57,17,603,grad(t,0,t+17,0,a(umber,0),a(umber,.065),a(milk,.44),a(umber,0)))
  return
 x=319-39*j
 box(0,0,x,720,N)
 wheel(x-111,338,198,f)
 watch(x-115,338,138,44+j*5)
 edges(x)
 n=[1,2,4,5,7][j];step=[181,171,146,145,126][j]
 colors=[sand,'#e8c5a1','#ceb6d0','#c1dfd0','#ead6ad','#eeb595','#cdbbed']
 for i in range(n):
  l=x+23+i*step
  hi=i%2
  top=186+hi*31;top2=217-hi*31
  pts=[(l,top),(l+step,top2),(l+step,605+hi*41),(l,646-hi*41)]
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
 l=x+23+n*step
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
   x=640+i*(530-17*j)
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
   with tr(640,545,-3+j*.4):
    paper(-274,-49,548,98)
    tag('PRIOR   //   LO-O-OVE  x3',0,-1,22,umber)
    for i in [-1,1]:star(i*244,0,14)
  cursor([1005,903,764,726,443,534][j],[542,509,498,580,476,365][j],[-25,-17,-5,22,57,26][j],1.27)
 else:
  x=[228,206,198,193,188,183][j]; y=307+j*6
  w=810-4*j
  plate(x,y,w,115,ivory)
  if j<=1:word('?',625,y+58,42,62,plum,'g')
  if j<5:line([680,681,571,466,299][j],y+28,[680,681,571,466,299][j],y+89,red,3.5)
  if j>=1:
   with tr([0,495,378,294,242,234][j],160+j*5):
    t='Oh,' if j<=2 else 'Oh, what?'
    box(-102,-32,212,64,N);word(t,0,0,83 if j<=2 else 184,36,ivory,'m')
  if j<4:
   for side in [-1,1]:
    with tr(640,360,0,side,1):
     dial(529,0,122,21*j,a(umber,.49))
     reel(536+27*j,0,73,-15*j)
     beam(536+27*j,0,540+28*j,-236,16)
     beam(536+27*j,0,540+28*j,236,16)
   with tr(878+55*j,542+16*j,-9):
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
   with tr(640,360,ang):oval(0,0,666,97,None,a(L,.29),1)
  plate(450,298,380,124,N)
  word('LOVE?',640,360,301,68,ivory,'g')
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
  slot(x,376,140,188,c,i in [1,3],.84 if not k and ((j==1 and i==0) or (j==2 and i==2)) else 1)
 if k:
  text=["What's","What's","What's that word","What's that word again?","What's that word again?",''][j]
  if text:word(text,640,144,min(len(text)*43,904),66,plum,'g')
  if j<4:arms(640+[0,38,234,720][j],558,j,True)
  cursor([273,292,494,967,774,309][j],[550,550,556,552,527,376][j],[-32,-36,-38,-50,-23,-19][j],1.24,j in [1,2,3])
 else:
  if j>=3:lit('?',1020,372,58,97)
  if j>=1:
   text=['','-o-','-o-o-','-o-o-o-','-o-o-o-'][j]; word(text,640,143,len(text)*48,46,red,'g')
  else:tag('R E C A L L',640,144,18,umber)
  slug(905,588+16*(j==4),'ENTER',263,81,plum if j<4 else red)
  cursor([310,354,565,807,896][j],[381,474,536,541,587][j],[-15,-17,-25,-25,-11][j],1.28,j==4)
def late(idx,f,j):
 if idx==8:stay(f,j)
 if idx==9:fanfold(f,j)
 if idx in [10,11]:answer(f,j,idx)
 if idx>=13:finalword(f,j,idx)


from timeline import early
shots=early+shots[2:]
def single(idx):
 code,title,start,end,frames,desc=shots[idx]
 folder=out/'frames'/code;folder.mkdir(exist_ok=True,parents=True)
 page=Image.new('RGB',(3976,1836),'#11182b');p=ImageDraw.Draw(page)
 def txt(x,y,s,sz=33,co=ivory,zh=False):
  font=ImageFont.truetype('./inputs/Windows/Fonts/'+('msyhbd.ttc' if zh else 'consolab.ttf'),sz)
  p.text((x,y),s,co,font,anchor='lm')
 txt(56,86,code,60,G);txt(336,81,title,50,ivory,True)
 txt(1683,85,'WORLD. SEARCH (YOU);     /     STUDY  02',35,sky)
 txt(3240,86,'F%d - F%d   /   30 FPS'%(start,end),33,ivory)
 p.line((55,149,3921,149),fill='#52607c',width=2)
 for j,f in enumerate(frames):
  im=imagefor(idx,j)
  im.save(folder/('F%d.png'%f),compress_level=2)
  im.save(folder/('F%d.jpg'%f),quality=94,subsampling=0)
  x=52+1296*(j%3);y=175+794*(j//3)
  page.paste(im,(x,y))
  txt(x+4,y+751,'0%d     F%d'%(j+1,f),31,G)
  txt(x+1082,y+751,'%02d:%02d:%02d'%(f//1800,f//30%60,f%30),30,sky)
 txt(54,1784,desc,34,ivory,True)
 txt(3450,1784,('A21  /  REFERENCE' if idx in (3,4,21) else 'KEYFRAME  /  %02d'%(idx+1)),29,sky)
 (out/'sheets').mkdir(exist_ok=True)
 page.save(out/'sheets'/('%02d_%s.jpg'%(idx+1,code)),quality=95,subsampling=0)
 return idx
if __name__=='__main__':
 import concurrent.futures
 with concurrent.futures.ProcessPoolExecutor(max_workers=3) as pool:
  for k in pool.map(single,list(map(int,sys.argv[1:])) or list(range(24))):print(shots[k][0],flush=True)

