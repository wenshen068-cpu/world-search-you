from pathlib import Path
import sys,ast,csv,subprocess as sp
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
P=D.parents[1]
R=D.parent/'r03'
sys.path[:0]=[str(R),str(P)]
import finish_v4_1 as fx
from runtime_v41 import dial
from PIL import Image as I,ImageDraw as ID,ImageFilter
from math import *
from functools import lru_cache as cache
import numpy as np
for node in ast.parse((R/'optics.py').read_text()).body:
 if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','') in ('LINES','WEIGHTS'):
  globals()[node.targets[0].id]=ast.literal_eval(node.value)
assert len(LINES)==len(WEIGHTS)==28
N='#10172d'; K='#080f20'; B='#232e4b'; M='#445377'; S='#94a4c3'; W='#f4f0e9'; V='#ba9aff'; G='#f8b640'
def ease(t):return fx.ink.ease(t)
def txt(b,x,y,t,s=16,c=W):fx.text(b,x,y,str(t),s,c)
def box(b,x,y,w,h,c=None,o=None,k=1):ID.Draw(b).rectangle((x,y,x+w-1,y+h-1),c,o,k)
def ln(b,pts,c,w=1):ID.Draw(b).line(pts,c,w)
def circ(b,x,y,r,c=None,o=None,k=1):ID.Draw(b).ellipse((x-r,y-r,x+r,y+r),c,o,k)
def polar(a,r,x=640,y=360):return round(x+r*cos(a)),round(y+r*sin(a))
def panel(b,x,y,w,h,base=B,edge=S):
 fx.drop(b,x,y,w,h);box(b,x+4,y+5,w,h,K);box(b,x,y,w,h,base,edge,2)
 box(b,x+4,y+4,w-8,h-8,None,K);ln(b,[x+5,y+5,x+w-6,y+5],M)
def chrome(b,f):
 b.paste(fx.bar,(0,674));box(b,145,681,210,28,W);txt(b,250,695,'[ RADAR_SCAN ]',18,N)
 box(b,1039,682,207,28,fx.N);txt(b,1143,696,f'12.14 23:58:{f//30-60:02}',24)
 box(b,0,0,1280,35,K);ln(b,[0,34,1279,34],S)
 txt(b,141,17,'02   /   SPECTROMETER',17)
 txt(b,1118,17,f'00:{f//1800:02}:{f//30%60:02}.{f%30:02}   //   F{f}',16,S)
 for i in range(129):
  x=320+i*5;ln(b,[x,10,x,23 if i%8==0 else 16],G if i==f%129 else M)
sky=fx.stock(1280,720,[20,28,51],amp=2.7)
for x in range(0,1280,20):ln(sky,[x,0,x,675],B if x%80 else '#303c58')
for y in range(0,675,20):ln(sky,[0,y,1280,y],B if y%80 else '#303c58')
for x in range(0,1280,80):
 for y in range(80,675,80):
  ln(sky,[x-4,y,x+4,y],M);ln(sky,[x,y-4,x,y+4],M)
fx.lace(sky,9,41,1262,626)
def drum(b):
 for r in [303,299,284,278,262,258,247,217,181,143,103,58]:
  circ(b,640,360,r,None,W if r==278 else M,2 if r in (278,258) else 1)
 for i in range(540):
  a=i*tau/540
  ln(b,[polar(a,283),polar(a,297 if i%5==0 else 289)],S if i%5==0 else M)
  if i%30==0:
   ln(b,[polar(a,55),polar(a,246)],M)
   ln(b,[polar(a,250),polar(a,277)],G,4)
   txt(b,*polar(a,232),f'{i//30+1:02}',16,W)
 for j in range(8):
  ln(b,[polar(t/100,199+9*sin(t*.32+j*.4)) for t in range(630)],'#43456d')
 ln(b,[0,360,1280,360],S);ln(b,[640,35,640,674],S)
base=sky.copy();drum(base)
# Square-cut modular type, including the diagonal web of N and leg of R.
paths={
'S':[(94,32),(94,16),(16,16),(16,90),(94,90),(94,164),(16,164),(16,147)],
'E':[(94,16),(16,16),(16,164),(94,164),None,(16,90),(80,90)],
'A':[(16,180),(16,16),(94,16),(94,180),None,(16,97),(94,97)],
'R':[(16,180),(16,16),(94,16),(94,89),(16,89),None,(55,90),(98,174)],
'C':[(94,50),(94,16),(16,16),(16,164),(94,164),(94,130)],
'H':[(16,0),(16,180),None,(94,0),(94,180),None,(16,90),(94,90)],
'I':[(0,16),(66,16),None,(33,16),(33,164),None,(0,164),(66,164)],
'N':[(16,180),(16,4),None,(16,8),(94,172),None,(94,176),(94,0)],
'G':[(94,47),(94,16),(16,16),(16,164),(94,164),(94,96),(55,96)]}
def typeplate():
 mask=I.new('L',(2356,416));d=ID.Draw(mask);x=3
 for ch in 'SEARCHING':
  prev=None
  for p in paths[ch]:
   if p is not None and prev is not None:
    a,h=prev;u,v=p
    if a==u or h==v:
     dx=16 if a==u else 0;dy=16 if h==v else 0
     if h==v and abs(u-a)==78:dx=16
     d.rectangle(((x+min(a,u)-dx)*2.2,26+(min(h,v)-dy)*2,(x+max(a,u)+dx)*2.2,26+(max(h,v)+dy)*2),255)
    else:d.line(((x+a)*2.2,26+h*2,(x+u)*2.2,26+v*2),255,64)
   prev=p
  x+=125 if ch!='I' else 81
 edge=mask.filter(ImageFilter.MaxFilter(11))
 return [im.resize((1178,208),fx.L) for im in (mask,edge)]
letters,outline=typeplate()
clip=I.new('L',(2560,1440));circ(clip,1280,720,556,255);clip=clip.resize((1280,720),fx.L)
def word(b,f):
 y=round(256-428*(1-min(1,(f-2045)/11)**2)) if f<2056 else 259 if f==2056 else 256
 gap=round(13*ease((f-2085)/13)+644*ease((f-2098)/27))
 for j in range(2):
  x=51+589*j+(2*j-1)*gap
  if x>=1280 or x+589<=0:continue
  rect=(589*j,0,589*j+589,208);m=letters.crop(rect);o=outline.crop(rect)
  b.paste(K,(x+4,y+7,x+593,y+215),o);b.paste(W,(x,y,x+589,y+208),o)
  face=I.new('RGB',m.size,'#6941a1');inv=I.new('RGB',m.size,W)
  for t in range(0,589,6):
   ln(face,[t,0,t,208],'#7954ae');ln(inv,[t,0,t,208],'#e7e2de')
  face.paste(inv,(0,0),clip.crop((x,y,x+589,y+208)))
  a=np.array(face,dtype='int16');fx.ink.impression(a,np.asarray(m)/255)
  b.paste(fx.ink.rgb(a),(x,y),m)

@cache(None)
def column(i):
 b=fx.stock(64,442,[42,52,79],seed=i,amp=3)
 b.paste(fx.steel(6,442),(0,0));b.paste(fx.steel(5,442),(59,0))
 for j in range(7):
  y=2+j*63
  occupied=(j>=3 or i in (0,17) or (j>0 and (i==1 or i>=12)))
  box(b,5,y,54,59,K if not occupied else B,M)
  for yy in range(y+4,y+54,4):
   for x in range(9+(yy*(1 if i%2 else -1)//4)%4,57,4):b.putpixel((x,yy),(65,73,103))
  if occupied:
   for t in range(3):
    a=t*pi/3+i*.15
    ln(b,[(32+17*cos(q/10)*cos(a)-6*sin(q/10)*sin(a),y+30+17*cos(q/10)*sin(a)+6*sin(q/10)*cos(a)) for q in range(65)],'#647398')
   circ(b,32,y+30,3,S)
   n=[1,3,11,19,37,55,87][j]+i-(16 if j==0 and i else 10 if j in (1,2) and i>=12 else 0)+(14 if j>=5 and i>2 else 0)
   box(b,7,y+2,24,14,N);txt(b,19,y+9,f'{n:02}',12,S)
  for k in range(6):
   circ(b,11+k*8,y+54,2,K,M);box(b,34+4*k,y+3,2,5,'#b49061')
  ln(b,[7,y+58,57,y+58],S)
 for y in (12,430):fx.rivet(b,3,y,3)
 return b
def racks(b,f):
 for i in range(18):
  a=(i-8.5)*tau/18
  p=ease((f-2098-abs(i-8.5)*1.45)/15);q=ease((f-2246-abs(i-8.5)*.75)/34)
  if p==0 or q==1:continue
  w=max(1,round(64*p*(1-.36*q)));h=round(442-364*q)
  x=640+round((i-8.5)*66*p*(1-q)+sin(a)*276*q);y=394-round(q*(34+276*cos(a)))
  tile=column(i).resize((w,h),I.Resampling.BILINEAR).convert('RGBA')
  if q:tile=tile.rotate(-degrees(a)*q,expand=True,resample=I.Resampling.BILINEAR)
  b.paste(tile,(x-tile.width//2,y-tile.height//2),tile)
  fx.rivet(b,x,y-h//2+6,4)
def wire(b,pts,t):
 ln(b,pts,K,7);ln(b,pts,M,3)
 for u,v in zip(pts,pts[1:]):
  p=min(1,max(0,t));t-=1
  if p:
   pt=tuple(round(i+p*(j-i)) for i,j in zip(u,v))
   ln(b,[u,pt],G,3);circ(b,*pt,4,W,G)
def bank(b,f):
 step=(f-2127)*2//5*2.5+2127
 for i,(x,on,s) in enumerate(zip((290,640,990),(2140,2175,2210),('01 H','06 C','10 Ne'))):
  t=step-on;hot=f>=on
  wire(b,[(49,83+i*15),(x-140,83+i*15),(x-100,138),(x,138)],(t+(13 if i==0 else 35))*3/(13 if i==0 else 35))
  wire(b,[(x,283),(x,320+i*14),(x+41,361+i*14),(1168,361+i*14),(1201,328),(1201,333)],(step-2210)/7)
  panel(b,x-129,127,258,168,N,G if hot else M)
  if hot:
   b.paste(fx.metal(250,156,min(190,90+max(0,f-on)*3)),(x-125,133))
  box(b,x-119,139,238,144,B if hot else N)
  fx.lace(b,x-118,140,236,142)
  for u in (x-111,x+111):
   for v in (148,274):fx.rivet(b,u,v)
  c=W if hot else M
  txt(b,x-44,195,s,34,c);box(b,x-101,235,109,26,G if hot else B)
  txt(b,x-47,248,'ONLINE' if hot else 'STANDBY',18,N if hot else S)
  cx=x+57;cy=207
  if i==1:
   for j in range(7):
    xx,yy=polar(j*pi/3,27 if j<6 else 0,cx,cy)
    ln(b,[polar(pi/6+u*pi/3,16,xx,yy) for u in range(7)],c,2)
    if hot:circ(b,xx,yy,3,G)
  else:
   for r,n in ([(33,1)] if not i else [(18,2),(39,8)]):
    circ(b,cx,cy,r,None,c,2)
    if hot:
     for j in range(n):circ(b,*polar(j*tau/n+step*.046,r,cx,cy),5,G,W)
   circ(b,cx,cy,6,c)
  for j in range(12):box(b,x-79+j*14,296,7,7,G if hot else S)
 if f>=2210:
  box(b,1175,301,53,58,N,G,2);txt(b,1201,330,'18',24)
 panel(b,42,620,1196,39,N,M)
 txt(b,151,639,'BUS   /   GROUP 18',16,S)
 for i in range(105):box(b,270+i*9,631,6,16,G if (i-step//2)%35<4 else M)
def arm(b,a,r,inner=0):
 for k in range(10):
  u=a-k*.022
  ln(b,[polar(u,inner),polar(u,r)],'#4e4778' if k%2 else '#706498')
 ln(b,[polar(a,inner),polar(a,r)],W,3)
 circ(b,*polar(a,r),6,G,W)
def opening(f):
 b=base.copy()
 for i in range(3):
  ln(b,[(0,505+47*i),(640,360)],W if f<2051 else M,3 if f<2049 else 1)
 if f>=2069 and f<=2098:
  a=(f-2069)*tau/30-pi/2;arm(b,a,276)
 racks(b,f)
 word(b,f)
 if 2069<=f<=2098:
  x,y=polar(a,250);box(b,x-38,y-13,76,26,G);txt(b,x,y,f'{(f-2069)*12:03} DEG',16,N)
 if f>=2127:
  bank(b,f)
 return b
def instrument(b,f):
 for side in (0,1):
  x=42+side*904
  panel(b,x,77,292,457,N,M);fx.lace(b,x+6,83,280,445)
  txt(b,x+146,111,('PHASE  /  L','PHASE  /  R')[side],18,S)
  for i in range(6):
   y=144+57*i
   box(b,x+19,y,254,49,B,M)
   for j in range(0,245,9):ln(b,[x+23+j,y+4,x+23+j,y+10],M)
   ln(b,[(x+24+k,y+26+int(14*sin(k*.09+f*.19+i)*cos(k*.03+i+side))) for k in range(240)],V if i==f//6%6 else S)
   box(b,x+21,y+3,39,18,N);txt(b,x+40,y+12,'%03d'%((f*3+i*19+side)%360),13,G)
  for j in range(16):fx.rivet(b,x+26+j*16,506,5)
def scope(b,f):
 panel(b,124,564,1032,98,N,S)
 txt(b,208,603,'700–850 nm',19);txt(b,208,632,'28 LINES',16,G)
 for i in range(151):
  x=301+i*5;ln(b,[x,640,x,650 if i%10==0 else 644],S)
 for nm,w in zip(LINES,WEIGHTS):
  x=301+round((nm-700)*5)
  h=9+round((7+w*8)*(.65+.35*sin(.66*f+nm)))
  ln(b,[x,637,x,637-h],S if w<3 else V if w<5 else W,1 if w<3 else 4)
 t=301+(f*13)%750;ln(b,[t,572,t,640],G,2)
 txt(b,1101,611,f'{700+(t-301)/5:.1f}',18)

@cache(None)
def engraving():
 # Rasterize the frozen v002 shortArc output in paper coordinates.
 import xml.etree.ElementTree as ET
 arc=dict(center=[640,359],radius=104,start=301,end=334,width=2)
 group=ET.fromstring(dial.vectors([(dial.at(2312),dict(shortArc=arc,darkPurple='#644584'))])[0])
 path=group[0];r=float(path.get('d').split('A')[1].split(',')[0])
 b=I.new('RGBA',(960,720));d=ID.Draw(b)
 d.arc(tuple(round(v*4) for v in (120-r,89-r,120+r,89+r)),211,244,path.get('stroke'),int(path.get('stroke-width'))*4)
 pts=[(47,170),(56,153),(77,143),(89,132),(69,136),(79,116),(59,125),(70,96),(68,68),(77,43),(93,29),(119,22),(136,26),(158,39),(173,64),(160,56),(164,74),(157,69),(156,83),(164,95),(155,98),(153,112),(145,116),(128,114),(130,131),(159,145),(171,170)]
 def stroke(pts,c,w=1):d.line([(x*4,y*4) for x,y in pts],c,4*w,joint='curve')
 d.polygon([(x*4,y*4) for x,y in pts],'#272143')
 stroke(pts,'#ac82f3',2)
 for i in range(8):
  stroke([(88+i*5,42),(78+i*6,64),(84+i*5,91),(73+i*5,124-i)],'#7656a5')
 stroke([(112,24),(108,13),(118,8),(137,11),(144,18)],'#b690ff')
 stroke([(79,145),(109,164),(135,138)],'#a788e0',2)
 for y in range(147,169,4):stroke([(83,y),(125,y+1)],'#67518d')
 return b.resize((240,180),fx.L)
def detect(b,f):
 panel(b,514,264,252,192,N,W)
 box(b,520,270,240,180,N)
 if 2312<=f<=2323 and dial.at(f)['kind']=='inner-arc':
  pic=engraving();b.paste(pic,(520,270),pic)
  for i in range(18):
   y=280+(i*31+f*13)%163
   for x in range(592+i%4,693,5):box(b,x,y,2,1,'#845dad')
 else:
  for j in range(4):
   a=j*pi/2+f*.018
   ID.Draw(b).arc((575,295,705,425),degrees(a),degrees(a)+48,M,2)
  txt(b,640,365,'18',66);txt(b,640,424,'[ VACANT ]',16,S)
 if 2284<=f<=2347:
  x=round(391+370*ease((f-2284)/53));y=round(295+207*ease((f-2305)/26))
  if 533<=x<=566 and y<315:
   m=I.new('L',(50,36));circ(m,x-529,y-277,8,255)
   tag=b.crop((529,277,579,313));txt(tag,24,18,'Ar…',24,V);b.paste(tag,(529,277),m)
  fx.cursor(b,x,y)
def radar(f):
 b=base.copy();instrument(b,f);racks(b,f)
 q=ease((f-2246)/36)
 if q:
  r=round(282*q)
  m=I.new('L',(1280,720));circ(m,640,360,r,255)
  b.paste(base,(0,0),m)
 for i in range(18):
  a=tau*i/18
  fx.rivet(b,*polar(a,290),6)
  ln(b,[polar(a,250),polar(a,267)],G if (f//3)%18==i else S,4)
 a=-pi/2+tau*1.85*(1-ease((f-2246)/120))
 for u in [a,pi-a]:arm(b,u,275,round(190*(1-ease((f-2260)/100))))
 if f>=2262:
  detect(b,f)
 if f>=2266:scope(b,f)
 return b
@cache(None)
def ticket():
 b=fx.stock(720,320,[41,51,77],amp=3.2)
 fx.lace(b,6,6,708,308)
 for x in (19,701):
  for y in range(28,298,14):circ(b,x,y,4,K,S)
 for y in (54,142,273):b.paste(fx.steel(648,5),(36,y))
 txt(b,132,33,'FORM_FILTER',18,S);txt(b,355,33,'[ 18 ]',24,W);txt(b,567,33,'OUTPUT REGISTER',17,S)
 panel(b,46,68,628,63,K,M);txt(b,153,100,'OUT_LIMIT:',24);txt(b,600,100,'TOK',24,S)
 for x in (39,680):
  for y in (32,289):fx.rivet(b,x,y,6)
 return b
@cache(64)
def flap(s,hot):
 b=fx.stock(85,100,[236,230,217] if hot else [26,32,52],amp=2.6)
 txt(b,42,49,s,79,N if hot else W)
 box(b,0,50,85,2,K);box(b,0,52,85,1,S)
 for x in (1,78):box(b,x,44,6,13,M,K)
 return b
def register(f):
 b=ticket().copy()
 n=round(1000000*(1-(1-min(1,(f-2367)/18))**2))
 for i,ch in enumerate(f'{n:09,}'):
  x=255+i*29
  box(b,x,76,27,48,B,M)
  if ch.isdigit() and f<2385:
   t=round(46*((f*0.37+i*.13)%1)*(1-ease((f-2381)/4)))
   wheel=I.new('RGB',(25,92),B);txt(wheel,12,23,ch,32);txt(wheel,12,69,str((int(ch)+1)%10),32)
   b.paste(wheel.crop((0,t,25,t+46)),(x+1,77))
  else:txt(b,x+13,100,ch,32)
  ln(b,[x,100,x+26,100],N)
 hits=(2386,2408,2430,2452);k=sum(f>=h for h in hits)
 for j,s in enumerate('0MATCH'):
  x=62+j*94+(41 if j else 0)
  box(b,x-3,155,91,108,K,M)
  if not k:
   b.paste(flap('-',False),(x,159));continue
  age=f-hits[k-1]
  val=flap(s,j==0);old=flap(s if k>1 else '-',j==0 and k>1)
  t=min(1,age/(12 if not j and k==4 else 8))
  if not j and 2458<=f<=2463:t=.5
  b.paste(val,(x,159))
  if t<1:
   b.paste(old.crop((0,50,85,100)),(x,209))
   h=round(50*abs(cos(pi*t)))
   if h:
    piece=old.crop((0,0,85,50)) if t<.5 else val.crop((0,50,85,100))
    b.paste(piece.resize((85,h)),(x,209-h if t<.5 else 209))
   box(b,x,206,85,6,K)
   if t==.5:box(b,x,209,85,48,K);box(b,x,206,85,4,G)
 for j in range(4):
  box(b,198+j*85,289,69,9,G if j<k else K,M)
 txt(b,111,293,'PASS',16,S);txt(b,599,293,f'{k:02} / 04',16)
 return b
def last(f):
 b=base.copy();instrument(b,f);scope(b,f)
 b=I.blend(b,sky,.68*ease((f-2366)/17)+.17)
 for j in range(18):
  a=tau*j/18+.009*sin(f*.34);ln(b,[polar(a,281),polar(a,292)],M,2)
 p=ease((f-2366)/17);u=ease((f-2464)/10)
 w=round(252+468*p);h=round(192+128*p)
 x=640-w//2;y=360-h//2+round(86*u)
 if f>=2475:
  dy=round(2+25*ease((f-2475)/11))
  for i,s in ((500,1),(780,-1)):
   ID.Draw(b).polygon([(i,y-dy),(i+49*s,y+14),(i-9*s,y+14)],N,W,3)
   for j in range(4):ln(b,[i+4*s,y-dy+10+j*4,i+(29-j*5)*s,y+4],S)
 fx.drop(b,x,y,w,h);box(b,x+4,y+4,w,h,K)
 b.paste(register(f).resize((w,h),fx.L),(x,y));box(b,x,y,w,h,None,W,2)
 return b
keys=[2045,2056,2076,2098,2113,2126,2127,2210,2317,2386,2461,2486]
def run():
 song=P.parent/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={2045*1470}:end_sample={2487*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-crf','10','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart',str(D/'59.mp4')]
 with sp.Popen(cmd,stdin=sp.PIPE) as proc, (D/'frames.csv').open('w',newline='',encoding='utf-8-sig') as out:
  tab=csv.writer(out);tab.writerow(['F','local','shot','sample_in','sample_out_exclusive','beat','key','glimpse','jam','ears'])
  for f in range(2045,2487):
   b=opening(f) if f<2247 else radar(f) if f<2367 else last(f)
   chrome(b,f)
   shot='II-2a' if f<2127 else 'II-2b'
   key=''
   if f in keys:
    key=f'keys/{shot}/F{f}.png';(D/key).parent.mkdir(exist_ok=True,parents=True);b.save(D/key)
    print(f,flush=True)
   tab.writerow([f,f-2045,shot,f*1470,(f+1)*1470,(f-2127)//120+1,key,int(2312<=f<=2323),int(2458<=f<=2463),int(f>=2475)])
   proc.stdin.write(b.tobytes())
 if proc.returncode:raise RuntimeError(proc.returncode)
if __name__=='__main__':run()

