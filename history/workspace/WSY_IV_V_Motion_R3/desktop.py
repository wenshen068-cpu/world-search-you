from boards import *
import act4 as g, style as st, queue_motion as qm, fifth as v
from bisect import bisect_right
ink0='#1d2439';blue='#334561';chalk='#f5f1e8';sea='#92d4c5';lav='#c4ace0';rust='#9c4538';sl='#8d9fba';gray='#d8d7cf'
def tx(t,x,y,h=16,c=N,w=998,align=0,font='m'):
 if not t or not t.strip():return
 b0=typepath(t,font,0)[1]
 wid=min(w,h*b0.width()/b0.height(),len(t)*h*1.12)
 word(t,x+align*wid/2,y,wid,h,c,font)
def panel(x,y,w,h,t,bg=chalk,head=ink0,edge=N,fg=W):
 box(x+6,y+7,w,h,a(N,.22));box(x+3,y+4,w,h,a(N,.28))
 box(x,y,w,h,bg,edge,2)
 box(x+3,y+3,w-6,h-6,None,a(sl,.75),1)
 box(x,y,w,33,head,edge,1)
 tx(t,x+12,y+16,15,fg,w-98,1)
 for i in range(3):
  u=x+w-75+i*24
  box(u,y+7,19,19,None,fg,.9)
  if i==0:line(u+4,y+21,u+15,y+21,fg,1)
  if i==1:box(u+4,y+11,11,11,None,fg,1)
  if i==2:
   for z in (-1,1):line(u+10+z*5,y+11,u+10-z*5,y+22,fg,1.2)
def key(t,x,y,w,h=46,pressed=False,co=chalk):
 box(x+3,y+5,w,h,N)
 y+=4*pressed
 box(x,y,w,h,grad(x,y,x,y+h,co,gray if co==chalk else co),N,2)
 line(x+3,y+3,x+w-4,y+3,a(W,.9),1.8);line(x+4,y+h-4,x+w-3,y+h-4,a(N,.41),2)
 tx(t,x+w/2,y+h/2,h*.405,N,w-16)
def meter(x,y,w,value,tint=plum,co=sl,n=32):
 box(x-4,y-4,w+6,24,None,co,1)
 step=w/n
 for i in range(n):box(x+step*i,y,step-2,16,tint if i<value*n else a(co,.34))
def trace(x,y,w,h,f,col=plum):
 for k in range(5):line(x,y+h*k*.25,x+w,y+h*k*.25,a(sl,.58),.9)
 for k in range(15):line(x+w*k/14,y,x+w*k/14,y+h,a(sl,.54),.9)
 ln([(x+i*w/130,y+h*(.5+.21*sin(.11*i+f*.054)+.076*cos(i*.37-f*.21)+.10*sin(i*.20+f*.31))) for i in range(131)],col,2)
def papergrid(f):
 st.matte(f)
 for x in [49,1231]:
  for y in [49,566]:cross(x,y,10,blue)
def lux(f):
 x,y=957,92
 panel(x,y,247,440,'LUX  /  01')
 level=seq(f,3299,.07,3320,.07,3363,.89,3370,.77,3394,.77,3434,.26,3458,.78,3477,.46,3490,.74)
 dot(x+119,226,79,W,ink0,2);tick(x+119,226,71,60,0,ink0,1,6,13)
 with tr(x+119,226,-120+240*level):
  line(0,12,0,-61,rust,4);st.screw(0,0,6)
 for s in (-1,1):tx(str(50+50*s),x+119+51*s,258,13)
 tx('%02d %%'%round(level*100),x+119,274,15,rust)
 trace(x+18,327,212,59,f)
 meter(x+25,414,200,level,plum)
 box(x+25,467,199,5,blue)
 xp=x+25+199*level
 box(xp-9,452,18,34,st.steelbar(xp-8,0,16,0),N,2)
 tx('LIGHT   /   MANUAL',x+119,506,13,blue)
 return xp,468
def bloom(f,j,idx):
 papergrid(f)
 if idx==2:
  g.window(f,j,idx)
  return
 u=q(f,3298,3320)
 x=460
 line(x,42,x,523,a(N,1-u),2)
 if f<3301:
  for sign in [-1,1]:g.etched(460,502,46,55*sign,oil,teal,.7)
 else:
  with tr(460,535,0,max(u,.05),1):
   box(-398,0,820,18,st.steelbar(0,0,0,20),N,1.5)
   for k in range(99):line(k*8-389,17,k*8-389,12-6*(k%5==0),blue,.8)
  with tr(460,325,0,max(u,.01)):
   for r in (188,197,207):arc(0,0,r,164,212,a(blue,.54),.9)
   for k in range(59):line(*pol(0,0,207,164+k*3.65),*pol(0,0,197-7*(k%5==0),164+k*3.65),a(blue,.68),1)
  bend=seq(f,3301,0,3322,-8,3340,55,3366,109,3384,94,3410,78,3434,-108,3441,-96,3454,33,3465,23,3478,-92,3487,-73,3502,0)
  height=seq(f,3301,35,3320,117,3358,185,3378,212,3413,215,3434,162,3454,219,3478,183,3498,203)
  g.flower(x,524-104*u,height,bend)
  g.planter(460,535,max(u,.03))
 if f>3299:
  with tr(0,0):
   clip(0,0,1280,604)
   with tr(341*(1-u),0):px,py=lux(f)
 if idx==0:
  st.lyric(g.ly(f,[3296,3302,3308,3315,3358,3364],'If you turn into a flower'),0,644)
  cursor(seq(f,3292,985,3300,985,3320,996) if f<=3320 else px,seq(f,3292,175,3300,175,3320,471),-22,1.09,3321<=f<3368)
  if f>=3364:
   line(620,172,699,116,blue,1.5);line(699,116,874,116,blue,1.5);tx('BUD  /  DETECTED',785,96,15,blue)
 else:
  st.lyric(g.ly(f,[3402,3409,3416,3422,3428,3453,3473],'You must be the most delicate ever'),0,644)
  z=seq(f,3395,0,3408,1,3419,1,3436,.135,3450,.82,3462,1,3477,.18,3494,.85)
  if z>.01:
   with project(320,367,[(583,114),(583+320*z,114+52*(1-z)),(583+320*z,481-52*(1-z)),(583,481)]):
    panel(0,0,320,367,'DELICATE_INDEX')
    box(23,61,272,279,None,blue,1.4);box(32,70,254,260,None,sl,1)
    for k in (88,288):box(-6,k,17,38,st.steelbar(-6,0,17,0),N,1)
    dot(245,159,26,ink0,sl,2)
    with tr(245,159,seq(f,3413,0,3425,-29,3443,0,3460,0,3474,-24,3489,0)):beam(0,0,-87,0,16)
    meter(65,249,186,1-z*.75,plum)
    tx('LOAD  /  %02d g'%round(1+24*(1-z)),159,297,18)
    if 3415<=f<=3424 or 3459<=f<=3467:box(297,6,20,21,a(rust,.85));tx('X',307,16,13,W)
  cursor(seq(f,3395,1135,3415,891,3419,891,3437,643,3460,889,3464,889,3479,649,3497,804),seq(f,3395,468,3415,132,3421,132,3436,187,3459,132,3467,132,3477,195,3496,139),-23,1.1,3416<=f<3421 or 3460<=f<3466)
def bed(f,mode,bright):
 papergrid(f)
 cx=612 if mode==0 else 514
 for x in (cx-267,cx+267):
  for y in (86,565):cross(x,y,9,sl)
 for r in (228,241,258):dot(cx,339,r,None,a(sl,.58),1.25)
 tick(cx,339,258,120,0,blue,.85,5,13)
 ln([(cx-299,340),(cx+300,340)],a(blue,.32),1)
 if mode==1:
  panel(36,108,214,316,'PROFILE')
  for i,t in enumerate(['THERMAL','HAIR','ANGLE','TRACE']):
   tx(t,62,176+60*i,14,blue,156,1)
   meter(61,193+60*i,166,.38+.2*i+.075*sin(f*.12+i),plum if i==2 else '#478576')
  if f<4090:
   panel(822,115,361,389,'MEASURE  /  HAIR')
   trace(867,350,271,105,f)
   if f<4010:tx('ANGLE  /  DEG',1001,477,15)
   if f>=4071:
    trace(857,197,288,119,f);tx('TRACKING...',999,347,15,plum)
 else:
  if f<3805:
   panel(70,125,242,312,'CHANNELS')
   for i in range(5):
    tx('%02d'%(i+1),99,189+i*52,15)
    meter(132,181+i*52,154,q(f,3718+i*5,3780+i*5),teal)
  panel(901,105,319,420,'MEMORY  /  06')
  tx('WARMTH',1060,176,18,rust)
  with tr(1060,289,0,.436):
   with tr(-622,-340):pic(palm(),396,116)
  tx('36.8°C',1060,420,38,rust)
  key('[ SAVE ]',980,459,160,45,f>=3862,sea if f>=3862 else chalk)
  if f>=3837:
   with tr(1155,189,0,.59):lockSmall()
  if 3821<=f<3875:
   u=q(f,3821,3857)
   with tr(1060-438*u,289+51*u,0,.436+.564*u):
    pic(palm(),-226,-224,alpha=.45,tint=rust)
    dot(0,0,242,None,a(rust,.63),2)
@cache(None)
def palm():return g.sprite(g.h.palm())
def lockSmall():
 arc(0,-9,33,180,180,N,22);arc(0,-9,33,180,180,G,15)
 box(-74,-14,148,45,st.brass(-71,-12,145,45),N,3,6)
 tx('DO_NOT_EVICT',0,8,13,N,133)
def earlywatch(x,y,r,t):
 if x<960:g.realwatch(x,y,r,t)
g.realwatch=g.watch
g.watch=earlywatch
g.rig=qm.rig=bed


def archive(f):
 # Same continuous film transport as the OS file selection.
 papergrid(f)
 grow=q(f,4140,4150);r=q(f,4170,4196)
 loc=seq(f,4140,-1,4152,0,4158,1,4166,3,4172,4,4178,4,4192,6,4199,6,4214,9,4223,10)
 sel=max(0,round(loc))
 for k in (0,2,1):
  if not grow and k!=1:continue
  x=mix(500,[202,592,975][k],grow)+[6,-16,-14][k]*r
  wd=[296,452,272][k]-[71,2,48][k]*r
  left=x-wd/2
  if r<1:panel(left,53,wd,513,['ASSET_BROWSER','PREVIEW  //  ARGON','ROUTE_TRACE'][k],chalk if k!=1 else gray)
  if r:
   with tr():
    clip(left,570-519*r,wd,520*r)
    box(left,51,wd,520,blue,N,2)
  with tr(x,320):
   clip(-wd/2+7,-232-26*r,wd-14,470+32*r)
   if k==0:
    for i in range(sel-3,sel+4):
     if i<0 or i>11:continue
     y=(i-loc)*(89+49*r)
     if r<.9:
      box(-wd/2+13,y-40,wd-44,78,lav if i==sel else chalk,blue,1)
      tx('ARGON_%02d'%(i+1),37,y-8,16,N,wd-146)
      tx('0'+g.portraits[i][0]+'   /   PNG',37,y+15,11,blue,wd-148)
     g.proofcard(i,-wd/2+65+r*52,y,.193+.158*r,4*r*sin(i))
   elif k==1:
    for i in range(max(-1,round(loc)-1),min(12,round(loc)+2)):
     g.proofcard(i,0,(i-loc)*(431-70*r),.987,1.65*r*sin(i*4))
   else:
    for i in range(sel-3,sel+4):
     y=(i-loc)*(103+51*r)
     if r<.92:box(-wd/2+12,y-47,wd-36,94,sea if i==sel else chalk,N,1)
     with tr(0,y,3*r*sin(i+1)):
      pic(qm.obj((i+9)%9),-94,-51,147+34*r)
      if r<.7:tx('%02d'%(i%9+1),85,0,17,blue)
   if r<.8:
    box(wd/2-21,-232,12,478,None,N,1)
    box(wd/2-20,-230+loc*34,10,61,plum)
   if r>.04:
    for side in (-1,1):
     for z in range(-262,255,19):box(side*(wd/2-15)-4,z+(-loc*361)%19,8,12*r,W,N,.6)
  if k==1 and r<.35:
   box(left+6,503,wd-12,56,gray)
   tx('MATCH : NONE',x,529,20,rust)
 if r>.01:
  for y in [68,536]:
   with tr(574,y,0,r,1):
    foilbar(-543,0,1087,15)
    for u in [-521,521]:wheel(u,7,32,loc*116)
  for n in range(3):
   u=q(f,4192+n*4,4209+n*4)
   if u>0:
    y=167+n*127
    g.ribbon([(1068,y),(1068+u*82,y+sin(.35*f)*26),(1068+127*u,y+u*87),(1068+238*u,y-32*u)],24)
  for n in range(4):
   u=q(f,4199+4*n,4213+4*n)
   if u>0:g.proofcard([0,3,9,11][n],1023+n*54*u,478-n*61*u,.32*u,-26+17*n*u)
 if f!=4224:lock()
 xx=seq(f,4141,994,4154,839,4178,752);yy=seq(f,4141,438,4154,634)
 key('RETRY   /   %02d'%(sel+1),xx-137,yy-31,274,62,f%7<3,lav)
 cursor(xx+63,yy+4+6*sin(f),-22,1.2,f%7<3)
 if f<4151:st.lyric("I'm searching",0,642)
qm.railset0=qm.railset
def rails(f):
 if f<4141:qm.railset0(f)
 else:archive(f)
qm.railset=rails
def storm(f):
 if 4141<=f<4460:
  count=min(10,1+int(max(0,f-4141)/11))
  box(359,675,617,43,ink0)
  for k in range(count):
   w=605/count
   box(365+w*k,681,w-5,29,lav if k==count-1 else chalk,sl,1)
   tx(('SEARCH  /  ' if count<5 else '')+'%02d'%(k+1),362+w*(k+.5),695,13,N,w-14)
  if f>4295:box(361,680,615,33,ink0);meter(368,686,599,q(f,4295,4380),rust,sl,62)
 if 4224<=f<4247:
  with tr(30,35,0,1220/1280,634/720):lock()
 if 4247<=f<4429:
  with tr(30,35,0,1220/1280,634/720):
   u=q(f,4322,4397)
   top=seq(f,4247,68,4292,68,4313,4)
   ln([(20,top+1),(183,top-9*u),(681,top),(989,top+6*u)],blue,2)
   for i in range(3):
    x=917+26*i;y=top+1
    box(x,y,21,21,st.steelbar(x,y,19,18),N,1)
    tx(['-','+','x'][i],x+10,y+10,11,N)
   if f<4306:
    panel(77,513,758,140,'PRINT_SPOOL  //  01')
    tx('PENDING   /   %04d'%int(q(f,4247,4306)*721),107,578,19,blue,395,1)
    meter(106,606,696,q(f,4248,4296),plum)
 if 4356<=f<4451:
  u=q(f,4356,4429);dt=max(0,f-4430);drop=dt**2*2.1
  for k in range(3):
   x0=[210,689,916][k];sg=[1,-1,1][k]
   v=q(f,4356+12*k,4422+3*k)
   if v<.02:continue
   pts=[(x0,699+drop)]
   for i in range(1,8):
    pts.append((x0+v*(sg*i*30+51*sin(f*.26+i*2))+sg*dt*i*2,695-v*(i*16+(-1)**i*57+11*sin(i+f*.2))+drop-11*dt))
   g.ribbon(pts,19+k*4)
  if dt==0:
   pts=[(930,55)]
   for k in range(8):
    pts.append((925+u*(k*18+48*cos(f*.23+k*3)),55+u*(24*k+33*sin(f*.35+k*2))))
   g.ribbon(pts,21)
   for i in range(3):
    with tr(906+i*47,47-37*u+10*sin(i+f*.39),u*(i-1)*34):
     box(-12,-11,24,23,st.steelbar(-9,-9,20,20),N,1);tx(['-','+','x'][i],0,0,13)
def nightdesk(f):
 box(0,0,1280,720,rad(640,311,735,'#28344f',N,'#10162b'))
 for i in range(0,1281,30):line(i,0,i,674,a(sl,.115),1)
 for i in range(0,675,30):line(0,i,1280,i,a(sl,.115),1)
 for x in [32,1248]:
  line(x,53,x,644,a(sl,.71),1)
  for y in [53,644]:cross(x,y,10,sl)
 for y in [53,644]:
  for i in range(7):
   ln([(x,y+5*sin(i*.4+x*.031)+4*sin(i*.5+x*.092)) for x in range(52,1235,5)],a(sl,.51),.7)
def reboot(f):
 nightdesk(f)
 if f<4543:
  t=q(f,4520,4543)
  with tr(640,360,0,1-.97*t,1-.999*t):
   with tr(-640,-360):
    clip(0,0,1280,720)
    qm.matrix(f)
 if f>=4535:
  u=q(f,4535,4554)
  line(640-433*u,297,640+433*u,297,sea,2)
  if f>=4541:tx('PROFILE: COMPLEX_TASKS   //   FAIL: 1_WORD',640,260,18,chalk)
  if f>=4544:box(629,334,22,49,None,W,2)
 with tr(30,35,0,1220/1280,634/720):lock()

