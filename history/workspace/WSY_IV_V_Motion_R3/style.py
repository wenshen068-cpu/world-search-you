"""R2.1. Print-OS framing and instrument material pass. Native screen coordinates."""
from boards import *
import boards as b, act4 as g, queue_motion as qm, fifth as v
from act4 import sprite
slate='#323d56'; steel='#94adc7'; lilac='#694584'; cyan='#96c8c2'; cream='#f1ede5';brick='#954640'
paperwhite='#f8f4eb'
origword=word
brass=b.foil
originalWatch=b.watch
def handwatch(x,y,r,t):
 originalWatch(x,y,r,t)
 with tr(x,y,t*.14,r/100):
  dot(0,0,99,None,brass(-83,-50,171,119),5);screw(0,0,5);dot(0,0,3,G)
originalPlate=b.plate
names=['BLOOM_LAB','BLOOM_LAB','BLOOM_LOG','PLAYBACK','PLAYBACK','SOMATIC','SOMATIC','CALIBRATE','CALIBRATE','PRINT_QUEUE','PRINT_QUEUE','HISTORY','HISTORY','PREDICT','MODEL','RECALL','RECALL','TRIM','TRIM','QUERY','QUERY','PLAYBACK','INPUT','INPUT']
def steelbar(x,y,w,h):
 return grad(x,y,x+w,y+h,'#465979','#92acc8','#e3ecf0','#91abc7','#748ba7','#d9e4ef','#617697')
def casing(x,y,w,h,c=None,r=2):
 if c is None:c=slate
 box(x+4,y+5,w,h,a(N,.34),None,1,2)
 box(x,y,w,h,steelbar(x,y,w,h*.3),N,2,2)
 box(x+4,y+4,w-8,h-8,c,N,1,1)
 box(x+7,y+7,w-14,h-14,None,a(W,.4),.8,1)
 for xx in (x+11,x+w-11):
  for yy in (y+11,y+h-11):screw(xx,yy,3.4)
def screw(x,y,r):
 dot(x,y,r+1,N);dot(x,y,r*.85,steelbar(x-r,y-r,r*2,r*2),N,.8)
 line(x-r*.51,y+r*.51,x+r*.51,y-r*.51,N,max(.85,r*.21))
def drive(x,y,r,t):
 with tr(x,y,t,r/100):
  for j in range(24):
   with tr(0,0,j*15):box(-7,-102,14,12,steel,N,1.2,1)
  for rr,c in [(94,N),(91,steelbar(-100,0,200,0)),(84,N),(81,slate),(74,N)]:dot(0,0,rr,c)
  for j in range(6):
   with tr(0,0,60*j):
    box(-6,-81,12,74,steelbar(-6,0,12,0),N,1)
    screw(0,-87,4)
  tick(0,0,78,96,0,cream,1,4,8)
  dot(0,0,31,steelbar(-30,0,60,0),N,2);dot(0,0,23,slate,N,1.5);screw(0,0,14);dot(0,0,24,None,brass(-22,-16,55,33),3.2)
def foilrail(x,y,w,h):
 box(x,y,w,h,steelbar(x,y,w,0),N,1.7)
 line(x+2,y+2,x+w-2,y+2,paperwhite,1)
 for i in range(5,int(w-3),6):
  line(x+i,y+h*.37 if i%30==5 else y+h*.64,x+i,y+h-1,N,.8)
def printword(s,x,y,w,h,c=N,font='i',o=None,k=1,space=0):
 if font=='g' and (len(s)>1 or s in ('a','A')):
  font='m'
  ratio=typepath(s,font,0)[1];w1=ratio.width()/ratio.height()*h
  h=min(h*.87,max(h*.62,h*w/w1))
  w=min(w,w1*.96)
 return origword(s,x,y,w,h,c,font,o,k,space)
def matte(f,t=0):
 box(0,0,1280,720,grad(0,0,1140,490,'#e9e4da',cream,'#f5f1ea','#ebe5db'))
 if t:box(0,0,1280,720,a('#d9ac76',t*.15))
 for i in range(0,1280,40):line(i,0,i,720,a(slate,.10),.7)
 for i in range(0,720,40):line(0,i,1280,i,a(slate,.1),.7)
 for x in (16,1264):
  for y in range(43,690,7):line(x,y,x+(1 if x==16 else -1)*(10 if y%35==1 else 4),y,a(slate,.68),.85)
def framepaper(f):
 matte(f)
 for x in (46,1234):
  box(x-6,39,12,642,steelbar(x-6,0,12,0),slate,1)
  for y in (43,673):screw(x,y,8)
 for y in (36,680):
  for j in range(10):
   ln([(i,y+sin(i*.022+j*.28)*7+sin(i*.052+j*.3)*5) for i in range(65,1219,5)],a(slate,.52),.62)
 dial(640,363,282,-f*.12,a(slate,.11))
def lyric(s,x,y,maxw=830,h=41,co=plum,font='g'):
 if not s:return
 if y<600 or font=='c':
  printword(s,x,y,maxw,h,N,'m')
  return
 global currentText
 currentText=s
def labelline(s,xx,yy,f):
 if not s:return
 t=s.split()
 size=28 if len(s)<36 else 25
 compact=3907<=f<=4112
 widths=[max(30,len(m)*14+14) if compact else max(34,(len(m)*size*.65+17)) for m in t]
 x=xx
 for i,(ss,w) in enumerate(zip(t,widths)):
  hot=i==len(t)-1
  c=lilac if hot else slate
  if f<3599:c='#456d71' if hot else '#e9eee7'
  box(x+2,yy-18,w,43,a(N,.29))
  box(x,yy-21,w,43,c,N,1,2)
  origword(ss,x+w/2,yy,w-12,19 if compact else (23 if len(s)<36 else 21),W if hot or f>=3599 else N,'m')
  x+=w+3
 line(xx+1,yy+27,x-3,yy+27,slate,1)
 for ii in range(0,int(x-xx),7):line(xx+ii,yy+27,xx+ii,yy+30+(ii%35==0)*5,slate,.9)
def install():
 for m in (b,g,qm,v):
  m.ivory='#f7f3e9';m.sand='#e4d9c6';m.milk='#faf7ef';m.umber='#624744';m.oil='#2d4357';m.ind='#242c44';m.red=brick;m.teal='#589a98';m.gold='#ae7640'
  m.foil=steelbar;m.metal=steelbar;m.wheel=drive;m.plate=casing;m.foilbar=foilrail;m.bolt=screw
  m.word=printword;m.sheet=framepaper;m.watch=handwatch
 for m in (g,qm):m.basepaper=matte;m.title=lyric
@cache(None)
def bg():return sprite(g.h.desk)
@cache(None)
def bar():return sprite(g.h.bar)
def strip(f,n,dark):
 co=cream if dark else N
 sect=4 if f<4555 else 5 if f<5321 else 6
 kind='RATE_LIMIT' if 4430<=f<=4554 else names[n]
 tag('%02d / '%sect+kind,125,17,15,co)
 for k in range(34):box(266+8*k,12,4,10,(H if dark else lilac) if k<=f%34 else (slate if dark else '#aeaaa8'))
 ss=f//30
 tag(f'00:{ss//60:02}:{ss%60:02}.{f%30:02}    //    F{f}',1117,17,14,co)
 pic(bar(),0,674)
 box(145,681,210,28,W)
 tag('[ '+kind+' ]',250,695,14,N)
 box(1039,682,207,28,N)
 tag(f'12.14 23:{57+ss//60:02}:{ss%60:02}',1143,695,17,W)
 dot(1017,695,5,N,cyan);dot(1017,695,2,cyan)
def scene(n,f,draw):
 global currentText
 currentText=''
 import desktop as d
 if 11<=n<=20:
  import recovery
  if n>=19:recovery.query(n,f)
  else:recovery.scene(n,f)
  return
 if n>=22:
  import bridge
  bridge.show(f,n);return
 if f>=4521 and f<=4554:
  d.reboot(f);return
 dark=4430<=f<4972
 early=n<9 or 4113<=f<4141
 if dark:
  box(0,0,1280,720,N);grid(True,40)
 else:
  pic(bg())
  if 3703<=f<4430:box(0,0,1280,674,a('#d7a26d',.14))
 if early:
  box(34,46,1212,595,a(N,.15))
  box(32,43,1210,593,N)
  box(33,44,1208,590,cream)
  box(34,44,1208,32,slate)
  tag('PRINT-OS   /   '+names[n]+'    +    '+('BOTANY' if f<3599 else 'THERMAL' if f<3907 else 'PROFILE'),253,60,14,cream)
  tag('CH.04   //   30',1054,60,12,cyan)
  for j,ch in enumerate(['-','+','x']):
   box(1151+26*j,49,22,21,steelbar(1151+26*j,49,20,6),N)
   tag(ch,1162+j*26,59,9,N)
  with tr():
   clip(34,76,1206,557)
   with tr(37,76,0,.942,.914):
    if n<2:d.bloom(f,0,n)
    else:draw(n,f)
  for y in (79,631):
   for x in (39,1236):screw(x,y,5)
  if currentText:
   labelline(currentText,66 if n<8 else 658,107,f)
  for k in range(202):
   x=41+6*k;line(x,640,x,647+6*(k%5==0),a(N,.58),.8)
  tag('MEMORY   /   0'+str(4 if n<3 else 5),132,659,10,slate)
 else:
  with tr(30,35,0,1220/1280,634/720):
   clip(0,0,1280,720)
   draw(n,f)
  box(30,35,1220,634,None,steel if dark else slate,1.5)
  if currentText:labelline(currentText,61,613,f)
  for x in (30,1250):
   for y in (35,669):cross(x,y,7,steel if dark else slate)
 strip(f,n,dark)
 if 4141<=f<4521:d.storm(f)
install()

