from desktop import *
from fifth import spring
from act4 import ly
def darkwin(x,y,w,h,t):
 panel(x,y,w,h,t,ink0,st.steelbar(x,y,w,h*.42),sl,N)
 for i in [x+10,x+w-10]:
  for j in [y+46,y+h-12]:cross(i,j,3,sl)
def status(f,n):
 st.strip(f,n,True)
 box(358,677,620,40,ink0)
 if f<4972:
  tx('[ ROUTE_TRACE ]',373,696,14,W,170,1)
  tx('RECOVERY',691,696,15,sea)
  meter(789,688,178,q(f,4555,4972),sea,sl,25)
def history(f):
 v1=q(f,4556,4573)
 ky=seq(f,4555,356,4573,350,4644,310)
 left=seq(f,4555,640,4573,91,4644,139)
 width=seq(f,4555,1,4573,818,4644,842)
 if f<4561:
  tx('PROFILE: COMPLEX_TASKS   //   FAIL: 1_WORD',640,260,18,chalk)
  line(207,297,1073,297,sea,2)
 if f<4561:
  box(629,334,22,49,None,W,2)
  if f>=4559:tx('If',587,359,32,W)
 if f>=4561:
  with tr():
   clip(left-9,84,width+19,535)
   darkwin(left,ky-159,width,315,'INPUT  //  LAST_SESSION')
   tx('PROFILE: COMPLEX_TASKS   //   FAIL: 1_WORD',left+36,ky-82,17,sea,width-78,1)
   box(left+31,ky-35,width-62,111,blue,sl,1)
   if width>75:box(left+38,ky-28,width-76,97,N,sl,1)
   tx('> INSERT',left+52,ky+112,14,lav,150,1)
   if width>280:meter(left+width-253,ky+104,208,.44+.29*sin(f*.19),sea,sl)
  x=seq(f,4561,587,4573,160,4644,205)
  if f<4644:
   t=ly(f,[4559,4596,4602,4609],"If you're a piece")
   if t:word(t,x+len(t)*15,ky+20,30*len(t),45,W,'m')
   box(x+len(t)*30+9,ky-10,4,60,sea)
  else:
   t=ly(f,[4644,4651,4659],"A piece of")
   word(t,x+len(t)*16,ky+20,32*len(t),51,W,'m')
   for i,c in enumerate('SHIT'):
    xx=613+i*79
    box(xx-35,ky-21,70,83,rust if f>=4665 else blue,sl,1)
    if f>=4665:tx(c,xx,ky+20,58,W,59)
    if f>=4657:
     yy=seq(f,4657+i,619,4664+i*.3,ky+62,4674,618)
     with tr():
      clip(554,ky+61,381,259)
      beam(744+(i-1.5)*32,677,xx,yy,17)
      nail(xx,yy,13)
   if f>=4665:
    tx('PRIOR   //   ILLEGAL ARGUMENTS',491,555,17,lav)
   if f>=4670:
    with tr(735,seq(f,4670,-72,4674,341,4677,315,4681,333),seq(f,4670,-8,4675,4,4681,-2)):
     panel(-187,-72,374,144,'FILTER  //  04',chalk,rust)
     stripe(-177,-32,354,12,rust)
     word('REDACTED',0,17,313,46,rust,'i')
     stripe(-177,50,354,12,rust)
 if f>=4571:
  x=seq(f,4571,1324,4586,922,4644,998)
  darkwin(x,173,244,311,'HISTORY')
  for i in range(2):
   box(x+16,223+i*114,212,96,blue if i==0 else N,sl,1)
   tx('0'+str(i+1),x+44,247+i*114,16,W)
  watch(x+130,386,41,f*1.04)
  if f>4590:box(x+16,223,212,96,None,lav,3)
  dx=seq(f,4593,x+130,4610,797,4627,786,4644,1128,4662,1128,4671,930,4692,1334) if f>=4593 else x+130
  dy=seq(f,4593,271,4611,365,4627,357,4644,266,4663,266,4671,321,4678,163,4692,726)
  steak(dx,dy,-17+max(0,f-4669)*14,.57+.15*q(f,4598,4609))
  cursor(seq(f,4571,494,4593,1069,4611,808,4630,803,4641,974,4661,900,4673,1053,4689,627),seq(f,4571,565,4593,281,4611,384,4630,372,4641,210,4661,357,4673,489,4689,426),-17,1.22,f in range(4593,4614))
 if f<4635:
  with tr(30,35-193*q(f,4616,4634),0,1220/1280,634/720):lock()
def inputs(f):
 side=seq(f,4693,958,4708,794,4722,706,4732,428,4740,841,4749,684,4756,848,4765,823,4777,847,4800,827,4815,874,4836,844)
 yy=seq(f,4693,178,4710,133,4729,154,4737,114,4751,175,4764,88,4810,96,4830,110)
 model=bisect_right([4780,4805,4814],f)
 darkwin(71,96,772,453,'INPUT   /   '+['PREDICT','MODEL_02','MODEL_03','NULL'][model])
 box(103,177,703,116,blue,sl,1)
 s=ly(f,[4699,4706,4712],'You must be...') if f<4766 else ('What?' if f<4804 else ly(f,[4804,4810,4816],"What's it called?"))
 if f<4770 and f>=4766:s=''
 if 4726<=f<4766:s+=(' U-' if f<4735 else ' U-Um?')
 if s:
  ww=min(590,len(s)*30)
  word(s,141+ww*.5,235,ww,46,W,'m')
  box(149+ww,204,4,61,sea)
 trace(116,334,654,113,f,sea)
 tx('FOCUS / 0%d'%(1+model),122,492,17,lav,240,1)
 meter(367,483,373,.43+.38*cos(f*.21),sea)
 if f<4729:
  with tr(346,seq(f,4693,377,4703,392,4714,506,4728,763),-3):
   key('[ REDACTED ]',-169,-34,338,68,False,lav)
 labels=['LOGIC','ASSET','OBJECT','MODEL','NULL']
 selected=bisect_right([4705,4714,4721,4732,4740,4748,4759,4780,4805,4814],f)
 orders=[0,2,1,4,3,1,0,2,3,0,4]
 hot=orders[selected]
 darkwin(side,yy,361,476,'PREDICTIVE   /  05')
 for k in sorted(range(5),key=lambda i:i==hot):
  order=(k-hot)%5
  y=yy+77+76*order
  z=max(0,1-(f-[4693,4705,4714,4721,4732,4740,4748,4759,4780,4805,4814][selected])/8)
  x=side+16-(57+47*sin(k*4)**2)*z*(order==0)
  with tr(x,y,(1 if k%2 else -1)*7*z*(order==0)):
   box(4,-24,326,65,ink0,N,2)
   box(0,-29,323,63,grad(0,0,323,0,sea,lav) if order==0 else blue,sl,2)
   tx('0%d'%(k+1),35,2,17,N if order==0 else W)
   tx(labels[k],181,2,28,N if order==0 else W)
   if order==0:tx('<',299,1,20,plum)
 meter(side+28,yy+434,301,.47+.46*sin(f*.26),lav)
 if f<4766:
  key('^ SHIFT M',66,571,244,55,f>=4763,lav)
  cursor(seq(f,4693,627,4708,863,4723,704,4730,633,4743,939,4754,693,4765,219),seq(f,4693,426,4708,272,4726,237,4736,121,4750,295,4765,590),-21,1.3,4725<=f<=4729 or f>=4763)
 else:
  y=seq(f,4766,571,4774,382,4781,469,4787,383,4795,406,4806,464,4810,375,4814,470,4819,344,4825,391,4835,387)
  x=seq(f,4766,188,4775,425)
  if f>=4772:
   for sign in [-1,1]:
    spring(x+sign*126,y+28,587-y)
    foilbar(x+sign*126-61,610,122,15)
  with tr(x,y,seq(f,4803,0,4809,-6,4815,6,4824,0)):
   w=seq(f,4766,246,4776,523)
   key('^ SHIFT M',-w/2,-55,w,114,False,lav)
  cursor(seq(f,4766,219,4778,392,4813,560,4824,675,4836,625),y-27-183*sin(pi*q(f,4814,4834)),seq(f,4814,-21,4824,94,4840,4),1.4)
  if f>=4834:
   with tr(626,seq(f,4834,752,4848,365),-4):paper(-566,-60,1132,122);tx('RECITATION   //   RECITATION',0,0,46,rust)
def recall(f):
 darkwin(100,92,1080,493,'HISTORY   /   RECALL')
 if f<4910:
  t=ly(f,[4849,4860,4867,4874],"What's that word again?")
  if f<4896:tx(t,640,202,44,W,971)
  else:tx('RECALL   /   04',640,198,20,lav)
  with tr(640,seq(f,4849,364,4881,346,4894,285,4908,220),seq(f,4849,-4,4862,0)):
   with tr():
    clip(-566,-85,1132,170)
    paper(-802,-72,1604,144)
    if f<=4889:
     for k in [-1,0,1]:
      tx('RECITATION',k*574+seq(f,4849,0,4874,478,4890,-1233),0,60,rust,486,0,'i')
   for s in [-1,1]:foilbar(s*536-23,-85,46,170)
  for i in range(4):
   x=391+166*i;y=seq(f,4865+i*4,780,4897+i*3,451,4909,398)
   slot(x,y,139,165,'',i%2)
  cursor(seq(f,4849,625,4863,826,4897,302,4909,364),seq(f,4849,383,4870,308,4897,463,4909,403),-19,1.17)
 else:
  tx('RECITATION   /   04',640,190,18,sea)
  stretch=seq(f,4910,0,4925,-41,4932,65,4945,155,4956,254,4963,301,4968,-20,4971,4)
  mid=640
  w=803+stretch
  box(mid-w/2,249,w,251,N,sl,2)
  meter(229,528,829,.46+stretch/675,lav,sl,80)
  if stretch>6:
   for k in range(14):
    x=mid-stretch/2+stretch*k/14
    box(x,277,stretch/14,190,grad(x,0,x+stretch/14,0,plum,sl if k%2 else N))
   tx('-'+'o-'*sum(f>=o for o in (4926,4934,4947,4960)),mid,372,34,W,stretch-2)
  for i,s in enumerate('DOPE'):
   x=mid+(i-1.5)*156+(-stretch/2 if i<2 else stretch/2)
   if f<4963+2*(3-i):slot(x,382,133,180,s,i%2)
   else:box(x-63,295,126,175,None,blue,1)
  if f<4964:tx('?',mid+w/2-45,381,84,lav)
  else:box(mid+w/2-60-156*(1+(f-4964)//2),291,6,179,lav)
  key('< BACK',864,578,199,52,f>=4963,lav)
  cursor(seq(f,4910,364,4926,965,4952,1167,4963,984),seq(f,4910,403,4934,421,4963,603),-23,1.23,f>=4963)
  if f>=4967:box(1280-69*q(f,4967,4971),40,91,615,chalk,sl,2)
def scene(n,f):
 nightdesk(f)
 if n<13:history(f)
 elif n<15:inputs(f)
 elif n<17:recall(f)
 else:stretch(f,n)
 status(f,n)


def resizearrow(x,y):
 with tr(x,y):
  pts=[(-41,0),(-18,-21),(-18,-8),(18,-8),(18,-21),(41,0),(18,21),(18,8),(-18,8),(-18,21)]
  with tr(3,4):poly(pts,N,N,4)
  poly(pts,W,N,3)
def stretch(f,n):
 # Peel the right hand edge of the recovery screen into the memory fan.
 x=seq(f,4972,1206,4983,812,4997,693,5006,748,5018,397,5025,278,5032,373,5040,244,5046,311,5057,166,5064,184,5092,47,5099,33)
 right=seq(f,4972,1283,4986,1248,5030,1207,5039,1241,5047,1191,5057,1214,5099,1245)
 if f>=5058:
  x=seq(f,5058,166,5065,139,5070,155,5082,80,5086,94,5099,43)
 if f<5100:
  with tr():
   clip(0,30,x,643)
   darkwin(x-1032,108,1064,480,'RECALL   /   TRIM')
   watch(x-202,337,139,15+6*int((f-4972)/14)+6*q((f-4972)%14,11,14))
   tick(x-202,337,172,96,0,sl,1.3,6,13)
   trace(x-771,196,352,235,f,sea)
   tx('LAST_SEEN   //   03:12:44',x-202,548,16,W)
   for y in [168,501]:foilbar(x-930,y,638,18)
 width=right-x
 panel(x,60,width,577,'MEMORY_CARD  //  ARCHIVE' if width>442 else '',chalk,blue)
 with tr():
  clip(x+3,94,width-6,535)
  for xx in range(0,1200,7):line(x+xx,615,x+xx,607-9*(xx%35==0),blue,.8)
  for yy in [122,584]:
   for j in range(5):ln([(x+i,yy+6*sin(i*.038+j*.7)+2*cos(i*.2+j)) for i in range(12,1201,4)],a(sl,.61),.8)
  if n==17:
   dial((x+right)*.5,350,191,f*.1,a(sl,.23))
   if f>=4976:
    t=ly(f,[4976,5012,5018],'If you could')
    tx(t,(x+right)/2,seq(f,5018,341,5024,261),seq(f,4976,102,5011,86,5024,63),plum,width-61)
   if f>=5024:
    for i,ch in enumerate('stay'):
     xx=x+width*(.18+.21*i)
     yy=394+19*sin(i*4+f*.25)
     tx(ch,xx,yy,106 if i!=1 else 132,rust,152)
     line(xx-62,497,xx+62,497,rust,2)
   if f>=4995:
    rr=right-28-39*q(f,5018,5042)
    poly([(right,93),(rr,348),(right,629)],gray,N,1)
    poly([(rr,348),(rr-84,481),(right,629)],grad(rr-83,0,right,0,a(blue,0),a(blue,.38)))
  elif f<5100:
   t=ly(f,[5058,5069,5076,5083,5089],'Stay there where you are')
   tx(t,(x+right)*.5,177,43,plum,width-68)
   margin=x+41
   for i in range(7):
    u=q(f,5058+5*i,5065+5*i)
    if u<.02:continue
    dw=(width-100)/7*u
    l=margin
    k=i%2
    tip=25*(1-u)
    pts=[(l,231+24*k),(l+dw,255-24*k+tip),(l+dw,529+31*k-tip),(l,560-31*k)]
    with project(148,299,pts):
     col=['#e4c6ab','#d8b9dc','#c7ded8','#eab3a4','#d8cae5','#edd8af','#cecde4'][i]
     box(0,0,148,299,grad(0,0,148,0,col,W,col),N,1.7)
     for j in [6,11]:box(j,j,148-2*j,299-2*j,None,a(blue,.66),1)
     hatch(13,17,122,259,5,a(blue,.18),.8,1 if k else -1)
     tx('0%d'%(i+1),74,42,14)
     oval(74,144,58,80,chalk,blue,1.5)
     motif(i,74,144,1.01)
     tx(['TABLE','EGGPLANT','CAT','MUSHROOM','BLOOM','WARMTH','HAIR'][i],74,253,13,N,113)
     box(0,0,148,299,grad(0,0,148,0,a(blue,.26*k),a(blue,.26*(1-k))))
    margin+=dw
   if margin+4<right-24:
    box(margin,234,right-margin-26,320,grad(margin,0,right,0,gray,chalk),sl,1)
  else:
   for i in range(1,7):
    xx=x+width*i/7
    box(xx,104,18,483,grad(xx,0,xx+18,0,a(sl,0),a(sl,.24*(1-q(f,5100,5112))),a(sl,0)))
 if f<5099:
  for xx in (x,right):
   box(xx-4,111,8,479,sl,N,1)
   for yy in (111,345,590):box(xx-6,yy-6,12,12,W,N,1)
  resizearrow(x,346)
def query(n,f):
 pic(st.bg())
 panel(48,52,1184,577,'QUERY  /  ARCHIVE',chalk,blue)
 for y in [111,589]:
  for i in range(8):
   ln([(x,y+6*sin(x*.039+i*.45)+4*cos(x*.062+i*.34)) for x in range(92,1190,3)],a(blue,.5),.7)
 for x in (86,1194):
  foilbar(x-6,146,12,408)
  for y in [146,554]:st.screw(x,y,8)
 if f<5168:
  t=ly(f,[5113,5121,5139,5148],'So again... U- Um?')
  if f>=5148:t='So again... U-Um?'
  tx(t,639,205,47,plum,904)
 else:
  t=ly(f,[5172,5177],'Oh, what?')
  if t:
   box(139,153,281,62,N);tx(t,278,185,32,W)
 x=seq(f,5113,217,5158,217,5197,182);w=1280-2*x
 y=seq(f,5113,299,5167,299,5197,343)
 box(x+4,y+6,w,125,a(N,.23));box(x,y,w,125,gray,N,2)
 box(x+9,y+9,w-18,107,chalk,blue,2)
 if f<5127:
  for i in range(1,4):line(x+w*i/4,y+9,x+w*i/4,y+116,sl,1)
 elif f<5174:tx('?',636,y+62,55,plum)
 xx=seq(f,5174,678,5192,212)
 if f<5194 and (f//11)%2:box(xx,y+24,4,75,rust)
 if 5121<=f<5175:
  with tr(640,seq(f,5121,747,5128,513,5133,520,5164,520,5175,748),-2):
   paper(-258,-39,516,78)
   tx('PRIOR  //  LO-O-OVE  x3',0,0,21,blue)
 if 5168<=f<=5189:key('< BACK',seq(f,5181,867,5189,1290),465,208,57,5173<f<5181,lav)
 if f<5192:cursor(seq(f,5113,995,5123,891,5139,722,5148,439,5167,583,5176,948,5188,1310),seq(f,5113,594,5129,539,5148,510,5167,360,5176,492),-22,1.25)
 st.strip(f,n,False)
 box(358,677,639,39,ink0)
 tx('[ SEARCH_OS ]',473,696,15,sea)

