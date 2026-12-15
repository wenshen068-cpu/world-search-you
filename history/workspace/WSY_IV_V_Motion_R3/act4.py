from boards import *
from importlib.util import spec_from_file_location,module_from_spec
pr=Path(r'./inputs/MV\world. search (you);\production')
src=pr/'preview_v4_1/92'
sys.path.insert(0,str(src))
spec=spec_from_file_location('iv92',src/'render.py');h=module_from_spec(spec);spec.loader.exec_module(h)
from io import BytesIO
def sprite(im):
 b=BytesIO();im.save(b,'PNG',compress_level=1)
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy(b.getvalue()))
@cache(None)
def artpath(p):
 return sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy(Path(p).read_bytes()))
def paintim(im,x,y,w=None):
 pic(sprite(im),x,y,w)
def title(s,x,y,maxw=830,h=41,co=plum,font='g'):
 if not s:return
 _,bb=typepath(s,font,0);w=min(maxw,h*bb.width()/bb.height())
 word(s,x,y,w,h,co,font)
def basepaper(f,t=0):
 box(0,0,1280,720,rad(560,307,790,milk,'#f3e6ce','#dbc69f'))
 if t:box(0,0,1280,720,a(gold,t*.13))
 for i in range(0,1280,22):line(i,0,i,720,a(umber,.085),.63)
 for i in range(0,720,22):line(0,i,1280,i,a(umber,.086),.6)
 for s in [-1,1]:
  with tr(640,360,0,s,1):
   for x in (602,608,619):line(x,-335,x,335,umber if x==608 else gold,1)
   for i in range(-275,280,6):line(600,i,594-11*(i%30==-5),i,umber,.8)
   for u in [-1,1]:
    with tr(0,0,0,1,u):
     ln([(391,332),(552,332),(607,273)],umber,1)
     ln([(405,327),(550,327),(601,275)],gold,2)
     star(581,307,13)
     arc(608,332,43,180,90,umber,2)
     cross(608,332,8,plum)
def basement(x,y,w,co):
 plate(x,y,w,59,co)
 for i in range(6,int(w-16),9):line(x+i,y+49,x+i,y+43-(i%3==0)*4,L,.75)
def etched(x,y,r,ang,pc=plum,light=H,wide=1):
 with tr(x,y,ang,r/100*wide,r/100):
  shape=svg('M0 0 C-45 -15 -41 -71 0 -100 C33 -85 57 -23 0 0Z')
  path(shape,grad(-37,-36,38,-71,pc,light,pc),N,1.7)
  with tr():
   crop(shape)
   for k in range(-14,15):
    p=sk.Path();p.moveTo(1,1);p.cubicTo(4*k,-21,2.6*k,-82,0,-104)
    path(p,None,a(milk,.68) if k%3==1 else a(N,.53),.82)
  draw('M0 -1 Q9 -60 0 -100',None,a(ivory,.91),1.1)
def flower(x,y,hgt,bend,opening=0,scale=1):
 with tr(x,y,0,scale):
  p=sk.Path();p.moveTo(0,0);p.cubicTo(-48,-71,bend*.44+53,-hgt*.82,bend,-hgt)
  path(p,None,N,10);path(p,None,teal,6);path(p,None,oil,2)
  for t,q0,sz in [(0.22,-64,98),(.45,49,90),(.65,-57,68)]:
   xx=-144*t*(1-t)**2+(bend*.44+53)*3*t*t*(1-t)+bend*t**3
   yy=-213*t*(1-t)**2-hgt*(.82*3*t*t*(1-t)+t**3)
   etched(xx,yy,sz*min(1,hgt/145),q0+bend/7,oil,teal,.69)
  if hgt>76:
   for i in [-2,2,-1,1,0]:
    etched(bend,-hgt,(98-abs(i)*9)*min(1,hgt/176),i*(14+opening*43)+bend*.36,plum,'#c890ee',.93)
   if opening>.6:
    for i in range(14):dot(*pol(bend,-hgt,19,i*360/14),4,G,N,1)
    dot(bend,-hgt,13,gold,N,2)
def planter(x,y,sc=1):
 with tr(x,y,0,sc):
  oval(5,-3,116,12,a(umber,.23));oval(0,-1,91,8,umber,N,2)
  poly([(-94,-106),(94,-106),(63,-3),(-63,-3)],grad(-94,0,94,0,umber,'#dd835a',sand,'#d68350',umber),N,2.5)
  for yy,ww in [(-83,87),(-78,86),(-32,74),(-25,71),(-21,69),(-9,66)]:line(-ww,yy,ww,yy,umber,1.6)
  for i in range(-3,4):
   with tr(i*21,-55):poly([(0,-19),(9,0),(0,19),(-9,0)],oil,N,1.4);star(0,0,7)
  box(-104,-120,208,26,grad(-104,0,104,0,umber,'#da9767',umber),K,2,3)
  line(-101,-112,100,-112,ivory,1)
  for x in range(-94,100,4):line(x,-104,x,-97,umber,.8)
def frameglass(x,y,w,ht):
 shade(x,y,w,ht)
 box(x,y,w,ht,grad(x,y,x+w,y+ht,a('#f7ebd9',.89),a(mint,.32),a(milk,.87),a(sand,.91)),N,2)
 box(x+6,y+6,w-12,ht-12,None,R,1)
 for i in [x+9,x+w-9]:
  for u in [y+9,y+ht-9]:bolt(i,u,5)
def ly(f,ts,txt):
 return ' '.join(t for i,t in enumerate(txt.split()) if f>=ts[i])
def window(f,j,idx):
 import desktop as d
 basepaper(f)
 grow=seq(f,3299,.0,3309,.25,3338,1) if idx==0 else 1
 # The closing slit at the end of III becomes the line of the window frame.
 x=460
 line(x,seq(f,3292,49,3319,125),x,519,a(N,1-grow),2.5)
 with tr(0,0,0,max(.01,grow),1):
  if grow>.04:
   for xx in [172,975]:
    box(xx-18,0,36,557,grad(xx-19,0,xx+18,0,sand,milk,sand),N,1.5)
    for z in range(-15,16,5):line(xx+z,0,xx+z,555,a(umber,.38),1)
   for rr in [301,308,354]:arc(573,392,rr,180,180,a(umber,.44),1)
   for k in range(31):
    xx,yy=pol(573,392,354,180+k*6)
    line(xx,yy,*pol(573,392,309,180+k*6),a(umber,.36),1)
   dial(460,326,196,f*.18,a(umber,.22))
   oval(199,280,30,56,oil,N,2);oval(199,280,22,48,None,G,2)
   beam(199,280,261,280-74*(1-grow),16)
   for y in [241,319]:bolt(199,y,6)
 if grow>.01:
  with tr(460,540,0,grow,1):
   box(-560,0,1430,39,grad(0,0,0,39,ivory,sand,'#bf996a',ivory),N,2)
   hatch(-557,13,1424,17,5,a(umber,.43))
   foilbar(-585,32,1460,10)
  with tr(1127,323,0,grow):
   plate(-72,-208,144,416,'#485976',3)
   dot(0,-107,55,ivory,N,2);tick(0,-107,51,60,0,umber,1,5,12)
   with tr(0,-107,24*sin(f*.09)):
    line(0,-2,0,-42,red,3);bolt(0,0,6)
   tag('LUX',0,-23,16,ivory)
   for i in range(24):box(-39,4+i*6,78,4,teal if i>6+4*sin(f*.12) else milk)
   tag(str(round(70+6*sin(f*.12)))+'%',0,172,17,ivory)
 if idx==0 and f<=3301:
  for u in [-1,1]:etched(460,502,46,55*u,oil,teal,.7)
  cursor(985,186,-23)
 else:
  bend=seq(f,3298,0,3310,-16,3324,8,3336,-8,3360,0,3414,0,3435,-126,3443,-114,3451,20,3459,-3,3466,0,3478,-92,3486,-79,3506,0)
  ht=(seq(f,3297,33,3320,139,3355,185,3368,227,3376,224) if idx==0 else 224-abs(bend)*.46)
  flower(460,540-110*grow,ht,bend,0 if idx!=2 else q(f,3522,3550))
  if grow>.001:planter(460,540,grow)
 if idx==0:
  if j:cursor(985-345*q(f,3317,3397),166+26*q(f,3324,3397),-23,1.12)
  text=['If','If you turn','If you turn into','If you turn into','If you turn into a','If you turn into a flower'][j]
  if j>=4:
   for u in [-1,1]:
    with tr(460,317,0,u,1):
     ln([(140,-212),(177,-212),(177,-178)],plum,3)
     ln([(140,208),(177,208),(177,173)],plum,3)
  title(ly(f,[3296,3302,3308,3315,3358,3364],'If you turn into a flower'),642,635,963,53)
 elif idx==1:
  text=['You','You must be the','You must be the most','You must be the most delicate','You must be the most delicate ever',''][j]
  if j in [1,2,4,5]:
   w=seq(f,3412,44,3422,360,3436,410,3444,181,3465,126,3484,114);xx=477+bend-10;yy=430-ht-75
   u=xx-41;v=yy-113
   frameglass(u,v,w,113)
   if w>150:
    tag('MEASURE',u+w*.5,v+33,20,plum)
    for i in range(33):line(u+26+i*10,v+60,u+26+i*10,v+75+(i%4==0)*10,umber,1)
   else:slug(u+w*.5,v+53,'1 g',108,77,plum)
   if j!=5:cursor(u+w-15,v+25,-25,1)
  else:cursor(641,188,-30,1)
  if j==5:slug(773,466,'BLOOM LOG',274,80,oil);cursor(832,469,-13,1.1)
  title(ly(f,[3402,3409,3416,3422,3428,3453,3473],'You must be the most delicate ever'),638,635,1122,48)
 elif idx==2:
  d.papergrid(f)
  d.lux(f)
  foilbar(62,535,820,18)
  flower(460,420,seq(f,3498,212,3531,180,3551,228),-25, q(f,3522,3550))
  planter(460,535)
  t=seq(f,3497,.12,3516,.82,3523,.76,3553,1,3588,1,3598,1.08)
  if 3525<=f<=3589:
   for i in range(6):
    etched(336,285,(114+i*7)*max(.01,q(f,3525,3545)),-38-15*i,plum,'#ce9ff3')
  with tr(648,321,0,t):
   plate(-357,-212,714,420,oil)
   paper(-337,-144,674,329)
   tag('BLOOM LOG    /    0.04%',0,-178,24,ivory)
   for m in range(7):
    y=-103+m*37
    if m==j and j>2:box(-310,y-15,615,32,oil)
    co=ivory if m==j and j>2 else umber
    tag(('%04d    /    '%(1224+j*4+m))+('IN BLOOM' if m==j and j>2 else 'DORMANT '),-124,y,17,co)
    for l in range(30):box(58+8*l,y-9,3 if (l*j+3*m)%7 else 6,18,co)
   if j>=3:
    for i in range(5):
     x=-258+i*129
     box(x-56,40,112,125,ivory,plum,2)
     with tr(x,130,0,.39):flower(0,20,101,0,i/4)
     if i==round(seq(f,3563,4,3588,0)):
      box(x-58,38,116,129,None,red,6);cursor(x+37,119,-14,1.2)
  if j<3:cursor(832+17*q(f,3498,3525),469-123*q(f,3498,3525),-20)
  title(ly(f,[3506,3518,3524,3531,3551,3560],"Even if you bloom just occasionally"),637,634,1122,49)


def rig(f,mode,bright):
 basepaper(f,.9)
 # The lens slowly gains an enamel backing; the registration marks remain on paper.
 bright*=.27
 cx=612 if mode==0 else 514
 cy=342
 for sign in (-1,1):
  with tr(640,343,0,sign,1):
   for y in [-197,216]:
    foilbar(251,y,338,17)
    beam(479,y+9,530,0,25)
   wheel(524,0,78,3*f);wheel(567,-92,33,-5*f)
 for rr,c in [(272,N),(270,foil(cx-214,62,428,592)),(261,N),(259,ivory)]:dot(cx,cy,rr,c)
 dot(cx,cy,245,grad(cx,110,cx,586,a(oil,bright),a(ind,bright),a(plum,bright)))
 tick(cx,cy,252,180,f*.17,N,1.3,5,22)
 dial(cx,cy,215,-.16*f,a(umber,.54) if bright<.5 else a(ivory,.54))
 for i in range(3):
  with tr(cx,cy,60*i+f*.13):oval(0,0,243,91,None,a(umber if bright<.5 else L,.25),1)
 for i in range(12):bolt(*pol(cx,cy,266,30*i),4)
def palmview(idx,f,j):
 stage=0 if idx==5 else 1
 if not stage and j==0:
  basepaper(f)
  for xx in (150,991):
   for off in range(0,42,5):line(xx+off,0,xx+off,483,umber,.82)
  beam(159,246,222,246,17)
  flower(382,448,158,-3);planter(382,552,.92)
  line(0,553,1280,553,N,3)
  oval(641,555,82,14,None,umber,1.2);etched(524,535,76,59)
  star(765,196,15);return
 rig(f,0,.08+.34*q(f,3707,3805) if not stage else .42)
 if not stage and j<=2:
  if j==2:paintim(h.palm(),396,116)
  for i in range(5):
   if j==1:
    t=q(f,3708,3721)
    etched(525+(74+40*sin(i*1.2))*t,535+(-58+15*i)*t,72+(155+22*i)*t,59+(-141+i*40)*t,plum if i%2 else oil,H if i%2 else mint,.63)
   else:
    px,py=h.project(*h.tips[i]);etched(621,529,hypot(px-674,py-583),degrees(atan2(py-583,px-674))+90,plum if i%2 else oil,H if i%2 else mint,max(.01,.18*(1-q(f,3723,3737))))
 else:
  with tr(-53,-54):
   paintim(h.palm(),449,170)
   for i,p0 in enumerate(h.channels()):
    ln(p0,umber,3.3);ln(p0,ivory,1.1)
    t=seq(f,3758,0,3803,.16,3849,.85,3868,1)
    if t>=.018:
     p=p0[:int(t*len(p0))]
     ln(p,red,6);ln(p,L,3);dot(*p[-1],6,G,N,1)
   nail(674,583,13)
 if not stage:
  title(ly(f,[3709,3715,3720,3727,3769,3776],"If you turn into a human"),640,649,990,51)
  watch(996,340,119,42+f*.18)
  cursor(320+38*q(f,3740,3804),439-151*q(f,3752,3805),-13,1.23)
 else:
  plate(116,98,151,461,oil)
  for yy in range(152,513,6):line(139,yy,152+(yy%30==2)*12,yy,L,1)
  box(183,146,17,358,N,ivory,1.3,8)
  top=seq(f,3805,489,3864,155)
  box(186,top,11,505-top,hot)
  dot(191,504,18,red,ivory,2)
  tag('-185.85',191,128,15,ivory)
  tag('36.8',191,539,17,L)
  watch(987,338,114,219+j*28)
  tip=(seq(f,3813,358,3847,526,3869,563,3887,490,3906,786),seq(f,3813,288,3847,153,3869,168,3887,221,3906,210))
  cursor(*tip,-76,1.18)
  if j>=4:
   frameglass(403,122,426,156)
   box(413,132,406,136,oil)
   tag('THERMAL  LOCK',615,164,20,ivory)
   word('36.8°C',615,221,253,56,L,'g')
   if j==5:mist(408,118,round(411*q(f,3894,3906)),155)
  if j>=3:cap('PRIOR  //  GIFTED: WARMTH, BREATH, HAIR',630,574,13)
  title(ly(f,[3812,3819,3825,3832,3839,3864,3877,3884,3892],"I'd like all the warmth coming from your hands"),640,652,1132,46)
def mist(x,y,w0,h0):
 for m in range(0,h0,7):
  for n in range(0,w0,7):
   rr=3.9*(.72+.27*cos(m/34+n/66))
   dot(x+n,y+m,rr,a(milk,.83))
def portrait(f,x,y,ww):
 a0=h.angle(f)
 if a0==31.8:paintim(h.rest(),x,y,ww)
 else:
  z,_=h.crown(f,510,245,a0,h.angle(f-2)-a0)
  paintim(h.portrait(),x,y,ww);paintim(z,x,y,ww)
def gauge(x,y,ang,sz=1):
 with tr(x,y,0,sz):
  for rr,c,w in [(153,N,22),(153,foil(-144,-73,298,100),17),(142,N,2),(119,umber,1.3)]:
   arc(0,0,rr,180,180,c,w)
  for i in range(91):
   line(*pol(0,0,159,180+2*i),*pol(0,0,143-9*(i%5==0),180+2*i),N,1 if i%5 else 2)
  for i in range(2):
   r=[84,109][i];dot(0,0,r,None,umber if i else gold,1)
   for n in range(8):bolt(*pol(0,0,r,n*45+13),4)
  beam(0,0,*pol(0,0,154,180+ang),12);line(0,0,*pol(0,0,151,180+ang),G,4);bolt(0,0,6)
def human(idx,f,j):
 phase=idx==8
 rig(f,1,.7 if not phase else .86)
 x,y,ww=290,144,429
 if phase:
  pos=seq(f,4062,1000,4076,469)
  gauge(pos,seq(f,4062,318,4076,174),h.angle(f),seq(f,4062,1,4076,.91))
 if phase or j>=1:
  with tr():
   clip(0,0,1280,574)
   portrait(f,x,y+seq(f,3921,435,3946,-6,3951,0),ww)
 foilbar(240,567,541,23)
 for xx in (251,764):nail(xx,577,15)
 if not phase:
  if j<3:
   y0=seq(f,3907,133,3930,336,3955,437,3962,691)
   with tr():
    clip(0,0,1280,586)
    frameglass(287,y0,469,152)
    box(297,y0+10,449,132,oil)
    word('36.8°C',522,y0+74,291,66,ivory,'g')
    mist(297,y0+10,449,130)
  if j>=2:gauge(1000,318,31.8)
  elif f>=3907:gauge(1000,318,0)
  else:watch(1000,337,107,49)
  if j>=3:
   xx=seq(f,3962,1188,3985,707,4008,534)
   yy=seq(f,3962,35,3985,89,4009,108)
   for i in range(23):
    u=xx-174+16*i
    poly([(u,yy),(u+12,yy),(u+6,yy+42)],silver(u,yy,10,30),N,1.7)
   foilbar(xx-190,yy-19,380,26)
   for dx in [-171,171]:nail(xx+dx,yy-6,11)
  cursor(seq(f,3907,786,3949,808,3964,899,4009,558),seq(f,3907,210,3949,501,3964,130,4009,184),-30,1.18)
  text=['Bit','Bit of stinky','Bit of stinky breath,','with',"with hair that's unruly","with hair that's unruly"][j]
 else:
  if j==0:
   foilbar(341,112,366,24)
   for i in range(22):box(346+16*i,135,6,34,sky,N,1.3)
  plate(851,376,302,96,oil)
  word(('%0.2f'%h.angle(f))+'°',1002,423,217,49,ivory,'c')
  if j>=4:tag('SHELL  /  2-8-8',971,333,14,plum)
  if j>=5:
   with tr(978,237,-2):
    plate(-207,-50,414,100,N);word('MATCH: NONE',0,0,348,45,ivory,'m')
  cursor(seq(f,4010,558,4027,452,4035,408,4041,468,4047,425,4051,448,4062,871,4076,350,4096,410,4103,410,4105,404,4107,413,4109,404,4112,410),seq(f,4010,184,4027,158,4035,137,4044,176,4062,264,4076,106,4090,149),seq(f,4050,21,4062,-20,4076,17),1.21,j in (1,2,4))
  text=["You're","You're the only","You're the only perfect","You're the only perfect","You're the only perfect human","You're the only perfect human for me"][j]
 text=ly(f,[4020,4026,4032,4043,4070,4090,4101],"You're the only perfect human for me") if phase else (ly(f,[3916,3923,3929,3942],"Bit of stinky breath,") if f<3962 else ly(f,[3962,3968,3975,3982],"with hair that's unruly"))
 title(text,637,650,1128,46)
def show(idx,j,f):
 if idx<=2:window(f,j,idx)
 elif idx in [5,6]:palmview(idx,f,j)
 elif idx in [7,8]:human(idx,f,j)
 else:queue(idx,f,j)


fill=pr/'art_fill_v4_1'
portraits=[
 ('01',base/'Argon_Style_01/I-P1_0001/I-P1_0001_turn_v01.png','早期终端转身'),
 ('02',base/'Argon_Style_01/II-P1_0002/II-P1_0002_hook_v01.png','茄子回钩初稿'),
 ('03',fill/'19_DIFF/keys/0003_flick.png','平底锅挑菇'),
 ('03',fill/'A20_hands_NAI_R1/03_redraw01/raw.png','托腮拈菇试稿'),
 ('04',pr/'art_NAI_batch08/0004/pose.png','花苞与星盘'),
 ('04',fill/'19_DIFF/keys/0004_shift.png','窗台回望'),
 ('05',fill/'19_DIFF/keys/0005_listen.png','举手听答'),
 ('06',fill/'22_0006/0006_pose_v001.png','早期星盘像'),
 ('07',fill/'19_DIFF/keys/0007_down.png','敲桶底'),
 ('08',fill/'19_DIFF/keys/0008_smile.png','正面微笑'),
 ('08',fill/'A20_hands_NAI_R1/08_full01/raw.png','按键试稿'),
 ('09',fill/'31_0009/0009_pose_v001.png','怀抱小狗')]
def proofcard(i,x,y,s,theta=0):
 with tr(x,y,theta,s):
  paper(-193,-177,386,354)
  box(-181,-160,362,284,N)
  if i==-1:
   box(-178,-157,356,278,oil);paintim(h.rest(),-139,-157,278)
  else:
   im=artpath(portraits[i][1])
   factor=min(355/im.width(),278/im.height())
   w=im.width()*factor;ht=im.height()*factor
   box(-178,-157,356,278,'#eee9df' if i not in [0,6,7] else N)
   pic(im,-w/2,-18-ht/2,w,ht)
  tag('PROOF    /    '+('%02d'%(i+1) if i!=-1 else '00'),-82,145,17,plum)
  for k,c in enumerate([teal,gold,plum,red]):box(88+21*k,137,18,15,c)
  for xx in [-175,175]:bolt(xx,-152,6)
def tape(x,y,a0,l,w=28,ink=plum):
 with tr(x,y,a0):
  box(4,-w*.5+5,l,w,a(N,.38))
  box(0,-w*.5,l,w,grad(0,-w*.5,0,w*.5,sand,milk,ivory,sand),K,1.4)
  for k in range(6,int(l-3),11):
   for yy in [-w*.5+5,w*.5-5]:box(k,yy-1.3,5,2.6,ink)
  for k in range(5,int(l-12),22):line(k,-2,k+15,-2,ink,1.4);line(k,2,k+11,2,ink,.8)
def ribbon(pts,w=30):
 for (x,y),(u,v) in zip(pts,pts[1:]):
  tape(x,y,degrees(atan2(v-y,u-x)),hypot(u-x,v-y)+6,w)
def queue(idx,f,j):
 if idx==9:
  rig(f,1,.86)
  if j==0:
   gauge(469,174,31.8,.91)
   portrait(4112,290,144,429);foilbar(240,567,541,23)
   for xx in (251,764):nail(xx,577,15)
   for side in [-1,1]:
    for k in [-1,1]:
     with tr(514,346,0,side,k):
      ln([(151,187),(206,187),(206,131)],ivory,4)
   with tr(978,237,-5):
    plate(-207,-50,414,100,N);word('MATCH: NONE',0,0,348,45,ivory,'m')
   slug(993,436,'RETRY',301,84,oil)
   title("I'm",640,650,273,45)
   cursor(414,153,17,1.2);return
  if j==1:
   for u in [-1,1]:
    with tr(514,341,0,u,1):
     foilbar(216,-150,201,20);foilbar(216,103,201,20)
     wheel(391,-29,72,13)
   proofcard(-1,514,335,1.14,-3)
   slug(995,427,'RETRY',303,94,oil);cursor(1064,442,-28,1.2)
   title("I'm searching",640,647,741,52)
   lock();return
  # Collection carriage: inner surfaces darken while the surrounding paper survives.
  if j==5:
   basepaper(f)
   for k in range(40):
    x=103+129*(k%8);y=155+102*(k//8)
    box(x-51,y-41,105,81,None,a(umber,.36),1)
    cross(x,y,11,a(umber,.47))
   for i in range(5):
    ribbon([(92,155+i*102),(962,155+i*102),(1134,353)],13)
   with tr(151,169,-4,.32):
    plate(-304,-212,608,424,oil)
    proofcard(4,0,0,.94)
    for k in [-1,1]:
     pic(sprite(h.card(k+1)),k*224-68,-46,136)
   title('01    /    08',480,71,336,35,plum,'c');lock()
   slug(1060,626,'RETRY',213,63,plum);cursor(1085,638,-14,1)
   return
  for k,x in enumerate(([238,536,835],[222,566,910],[196,564,934])[j-2]):
   w=(393 if j==2 else 453) if k==1 else (169 if j==2 else 224)
   plate(x-w/2,41,w,535,oil if k==1 else ind)
   with tr(x,306):
    clip(-w/2+15,-248,w-30,501)
    for side in [-1,1]:
     for t in range(-252,275,19):box(side*(w/2-21)-4,t+f%19,9,11,ivory)
    if k==1:
     for m in [-1,0,1]:
      proofcard(([2,6,8][j-2]+m)%12,0,m*353+[27,-18,0][j-2],.85 if j==2 else .96,m*3)
    else:
     for t in [-1,0,1]:
      id0=([0,1,2,3,4,5,6,7,8][(t+1+k*3+(j-2)*2)%9])
      im=sprite(h.card(id0));r=w-53
      with tr(0,t*157+24*sin(f*.07+k),(-1)**t*4):pic(im,-r*.5,-r*.33,r)
  for yy in [66,539]:
   foilbar(80,yy,976,14)
   for xx in [100,1044]:wheel(xx,yy+8,31,f*.8)
  if j>=3:
   for n in range(1 if j==3 else 3):
    ribbon([(1037,178+139*n),(1114,165+178*n),(1146,302+108*n),(1232,317)],21)
  if j==4:
   for n in range(4):proofcard([0,3,9,10][n],950+n*61,502-n*60,.32,-26+17*n)
  slug(819,623,'RETRY  /  0%d'%[1,1,1,4,9][j],339,74,plum)
  cursor(954,617,-21,1.12,True);lock()
  return
 if j==5:archive(f,j);return
 if j<=1:
  basepaper(f)
  if j==1:
   box(0,0,1280,720,a(N,.23));plate(19,73,983,548,ind)
 else:night(f)
 for k in range(40):
  x=101+(k%8)*127;y=140+107*(k//8)
  if j==0 and k>=8:
   box(x-53,y-44,106,88,None,a(umber,.3),1);cross(x,y,9,a(umber,.5))
  else:
   pic('m%d%d'%(k%4,(k+j)%4),x-60,y-47,120)
   if k%4==2:proofcard((k//4+1)%12,x,y+6,.17)
 for k in range(1 if j==0 else 5):
  yy=140+107*k
  ribbon([(54,yy),(952,yy),(1112,357),(1290,357)],22)
 if j==0:
  for k in range(4):
   proofcard([1,4,6,9][k],203+k*239,379+44*sin(k*2),.6,k*9-17)
   ribbon([(160+k*249,172),(205+k*237,222),(206+k*238,300)],16)
  title('AGENTS     08   /   40',459,65,611,34,plum,'c')
  cursor(1068,501,-21,1.1);lock();return
 plate(46,21,907,66,oil)
 tag('AGENTS  40      /      DIRECTIVE   NEVER STOP',495,53,19,ivory)
 # A long folded perforated strip compresses at the choke point, then uncoils.
 if j in (1,2):
  # Stamped one-character throat, forced apart on impact.
  for side in [-1,1]:
   with tr(1166,354,side*16*(j==2),1,side):
    yy=23+79*(j==2)
    rack(42,145,1,yy+18)
    for b0 in range(8):line(-5,yy+29+14*b0,51,yy+22+14*b0,N,5)
    plate(-48,yy,134,78,red)
    stripe(-36,yy+14,109,16,G)
    nail(21,yy+53,12)
 if j==1:
  for k in range(12):
   proofcard(k,130+k*66,361+86*sin(k*1.74),.36+(.11 if k%3==0 else 0),-19+7*(k%6))
  for i in range(3):
   pts=[(689,306+i*61)]
   for t in range(10):
    pts.append((710+37*t+26*sin(t*4+i),348+(-1)**(t+i)*(50+14*t+40*sin(t*1.8+i))+i*12))
   pts.extend([(1134,352),(1276,354)])
   ribbon(pts,23+3*i)
  plate(152,600,749,73,oil);tag('REQ  36,411     /    MSG  487     /    AUDITOR',524,636,18,ivory)
  cursor(1022,572,-18,1.2)
 elif j==2:
  burst(1048,354,60,130,ivory,1.7)
  for i in range(11):
   ang=90+19*i
   p=[(1081,349)]
   for k in range(1,6):
    p.append(pol(1081,349,(89+i%4*47)*k,ang+(-1)**k*(26/k)))
   ribbon(p,24+i%4*5)
  for i in range(8):
   proofcard([11,2,4,10,7,6,0,8][i],124+i*133,368+223*sin(i*7),.39+i%3*.11,-54+i*23)
  with tr(601,63,-4):
   stripe(-790,-36,1580,28,G);stripe(-790,60,1580,26,G)
   plate(-402,-23,804,86,red);word('ERR_429',0,17,457,55,ivory,'i')
 else:
  box(0,0,1280,720,a(N,.62))
  for n in range(5 if j==3 else 3):
   basey=(96 if j==3 else 535)+82*n
   ribbon([(1203,362),(1092,basey-30),(821+41*n,basey+98*sin(n*2)),(558,basey+203),(255,basey+64*cos(n*7)),(-35,basey+148)],25)
  with tr(638,329,-7):
   for yy in [-116,88]:stripe(-828,yy,1656,30,G)
   plate(-518,-94,1036,188,grad(0,-90,0,90,red,umber),4)
   word('ERR_429',-177,-5,576,116,ivory,'i')
   word('RATE  LIMIT',304,-23,262,55,ivory,'i');tag('LOCKED',301,35,22,ivory)
  if j==3:
   for i in range(5):proofcard([10,8,5,3,0][i],127+178*i,562+54*sin(i*7),.42,18*i-32)
  card(1036 if j==3 else 866,479 if j==3 else 539,24 if j==3 else -9,.78 if j==3 else 1.05,0,True)
  cursor(1148 if j==3 else 957,612 if j==3 else 583,-23,1.3)
 lock()

