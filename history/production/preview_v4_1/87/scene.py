from ui import *
keys=[[5321,5326,5338,5355,5360,5375],[5384,5400,5410,5455,5474,5476],[5489,5504,5521,5544,5562,5589],[5595,5616,5633,5645,5661,5681],[5683,5700,5722,5755,5760,5793],[5806,5822,5836,5848,5870,5890],[5905,5943,5968,5973,5976,5996],[5999,6018,6044,6070,6083,6095],[6102,6136,6146,6168,6199,6220]]
lines=[l.split(']',1)[1].replace(' can stop',' [can/can’t] stop') for l in Path('v27.lrc').read_text('utf8').splitlines() if '[02:57.350]'<=l<'[03:27.141]' and l.split(']')[-1] and l.startswith('[0')]
cues=[[5321],[5395,5405,5420],[5432,5446,5452,5458],[5484,5490,5496,5509,5522,5535,5548],[5597,5607,5622],[5635,5648,5655,5661],[5685,5691,5710,5723,5735,5748],[5800,5810,5824,5836,5850,5862,5876],[5890,5904,5916,5930,5942,5956],[5968],[6009,6018,6032,6044,6058,6070,6084],[6098,6104,6111,6124,6137,6150,6163,6176,6189],[6214,6221,6228,6234,6241,6248,6255,6268,6275]]
ends=[5369,5431,5479,5583,5634,5683,5797,5889,5966,5986,6093,6205,6220]
def lineat(f):return next((i for i,c in enumerate(cues) if c[0]<=f<=ends[i]),None)
def phrase(f):
 j=lineat(f)
 if j is None:return ''
 return ' '.join(('...' if '[' in w else w) for w,a in zip(lines[j].split(),cues[j]) if a<=f)
def loglyrics():
 assert len(lines)==len(cues)
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['line','word','estimated_in','to_next_or_tail','line_last','note'])
  for l,c,e in zip(lines,cues,ends):
   assert len(l.split())==len(c),(l,c)
   for a,z,t in zip(c,c[1:]+[e+1],l.split()):
    if a<=6220:w.writerow([l,t,a,z-1,e,{5321:'5321 / 5332 / 5344 / 5355',5723:'D09 omit',5458:'graphic F5455; star-only exit from F5476',6214:'graphic lead; mix approx F6227 continues in 88'}.get(a,'mix estimate')])
def clock_layer(f):return 'inherited' if f==5321 else 'removing' if 5777<=f<=5797 else 'bar' if 5321<f<=5364 or 5480<=f<=5776 or f>=6008 else 'flip' if 5394<=f<=5418 else 'hidden'
def pose(f):return 1+(f>=5390)+(f>=5393)+(f>=5396)
def words(b,f,y=616,x=640,n=30):
 t=phrase(f)
 if not t:return
 j=lineat(f);a=max(k for k in cues[j] if k<=f)
 width=round(len(t)*.6*n)+40
 h=n+14
 box(b,x-width//2+3,y-h//2+4,width,h,J)
 box(b,x-width//2,y-h//2,width,h,N,G,1)
 tx(b,x,y,t,n,W)
 u=x+width//2
 ln(b,[u-10,y+h//2-3,u-10-len(t.split()[-1])*.6*n*prog(f,a-1,a+3),y+h//2-3],G,3)
def stroke(b,p,c=N,w=2,dashed=True):
 if not dashed:ln(b,p,c,w);return
 d=0
 for (x,y),(u,v) in zip(p,p[1:]):
  r=hypot(u-x,v-y)
  for k in range(ceil(d),ceil(d+r)):
   if k%17<10:
    ln(b,[(round(x+(u-x)*(i-d)/r),round(y+(v-y)*(i-d)/r)) for i in (k,k+1)],c,w)
  d+=r
def cross(b,x,y,c=U):
 for a in range(0,360,90):ln(b,[polar(x,y,6,a),polar(x,y,24,a)],c,2)
 dot(b,x,y,13,None,c)
def spring(b,f):
 t=prog(f,6101,6134)
 p=[(245,495),(207,201),(1023,131),(1061,425),(245,495)]
 q=prog(f,6156,6173)
 if f<=6136:trails(b,f)
 if f<=6156:
  for a,z in zip(p,p[1:]):stroke(b,[a,tuple(round(i+(j-i)*t) for i,j in zip(a,z))],J,3)
 if 6128<=f<=6156:
  x=seq(tick(f,6128),6128,5,6136,221,6141,221,6143,230,6146,221,6148,230,6151,221,6156,-60)
  rail(b,-98,477,x+98,27)
  poly(b,[(x-43,445),(x,471),(x+13,506),(x-43,525)],Q,N,3)
  dot(b,x-22,489,14,N);fx.rivet(b,x-22,489,8)
  for i in range(4):ln(b,[x-39+i*6,460+i*3,x-39+i*6,468+i*3],N,2)
 if f>=6157:
  u=prog(f,6186,6201);v=prog(f,6201,6219)
  for j,x in enumerate([360,920]):
   points=[]
   for i in range(361):
    a=radians(i);co,si=cos(a),sin(a);r=max(abs(co),abs(si))
    dx,dy=co/r,si/r
    X0=640+204*(2*j-1+dx)+19*dy;Y0=313-17.5*(2*j-1+dx)+147*dy
    px=(1-q)*X0+q*(x+176*(dx*(1-v)+co*v))
    py=(1-q)*Y0+q*((318+dy*145+max(0,dy)*46*u)*(1-v)+(194+si*34)*v)
    points.append((round(px),round(py)))
   stroke(b,points,N,2,j)
   if 6160<=f<=6185:
    box(b,x-157,286,314,52,N);tx(b,x,312,['CASTOR // TWIN_A','POLLUX // 0xNULL'][j],28,W)
  if 6160<=f<=6186:
   for i in range(21):
    x=round(738+19*i+prog(f,6160,6186)*129)
    if i>=(f-6160)*.73:ln(b,[x,617-x*.5,x+14,610-x*.5],F,2)
 t=prog(f,6136,6141)-prog(f,6156,6177)
 arrow(b,round(640-402*t),round(380+115*t),round(-70*t))
def trails(b,f):
 if f<6044:return
 t=prog(f,6043,6070)
 p=[(640,380),(652,399),(680,368),(715,318),(818,267),(862,213),(995,175),(1023,131)]
 a=t*(len(p)-1);i=int(a);pts=p[:i+1]
 if i<len(p)-1:pts.append(tuple(round(x+(y-x)*(a-i)) for x,y in zip(p[i],p[i+1])))
 ln(b,pts,'#ca8727',6)
 pts=[]
 for g in range(2818,min(2832,2819+max(0,f-6071))):
  u=prog(g,2817,2825)
  pts.append((round(748-108*u+3-2*(g>=2826)-(g>=2828)),round(364+17*u)))
 if len(pts)>1:ln(b,pts,'#796894',6)
 dot(b,*pts[-1],6,U)
 if 6095<=f<=6136:
  box(b,259,530,762,68,N);tx(b,640,564,'return world.search(old_self);',38,W)
def frame(f):
 if f<5382:b=love(f)
 elif f<5480:b=replay(f)
 elif f<=5593:b=match(f)
 elif f<=5798:b=touch(f)
 elif f<=5890:b=chase(f)
 elif f<=5996:b=pull(f)
 elif f<=6101:b=diff(f)
 else:
  b=board(True).copy();chrome(b,f,'TWINS',True);spring(b,f)
  if f<=6205:words(b,f,630,640,27)
  if f>=6214:words(b,f,630,640,27)
 return fx.clean(b)
up=I.open('F5320.png').convert('RGB')
root=P/'art_fill_v4_1'
def love(f):
 b=up.copy()
 if f==5321:return b
 chrome(b,f,'INPUT',True)
 b.paste(up.crop((210,367,269,459)),(273,367))
 box(b,962,126,147,46,PAPER);tx(b,1034,150,f'T-{5400-f:03} F',22,B)
 for j,x in enumerate(X):
  t=prog(tick(f,5322),5322+j*5,5330+j*5) if j%2==0 else 0
  h=round(106*max(.06,abs(1-2*t)))
  z=glyph(('DOPE' if t<.5 else 'LOVE')[j]).copy()
  a=np.array(z);a[:,:,:3]=np.where((a[:,:,0:1]>150),[25,30,48],[169,150,191]);z=I.fromarray(a)
  put(b,z.resize((68,h),L),x-34,Y-h//2)
  if j%2==0:
   for u in (x-62,x+54):fx.rivet(b,u,Y,4)
   if 0<t<1:ln(b,[x-54,Y,x+49,Y],J,2)
 tx(b,264,340,'"',49,U);tx(b,973,340,'"',49,U)
 if f>=5343:tx(b,1010,seq(f,5343,320,5349,392,5352,386),'?',76,U)
 for i,start in enumerate([5332,5344,5355]):
  if f>=start:
   x=552+60*i;ln(b,[x-36,225,x-12,225],U,4);tx(b,x+6,225,'o',44,U)
 if f<5359:
  box(b,194,523,266,36,C);tx(b,327,541,'GROUNDING: 0_HITS',22,W)
 y=531+6*(f>=5359)
 box(b,843,536,196,48,N);put(b,silver(196,46),843,y);box(b,843,y,196,46,None,N,2)
 tx(b,914,y+23,'ENTER',32);ln(b,[(1016,y+13),(1016,y+27),(979,y+27)],N,2)
 poly(b,[(977,y+27),(990,y+19),(990,y+35)],N)
 t=prog(f,5340,5353)
 if f<5365:arrow(b,round(306+688*t),round(386+134*t+34*prog(f,5358,5361)),round(-22+22*t))
 else:
  t=prog(f,5364,5381);w=round(28+612*t);h=round(1+359*t)
  box(b,640-w,360-h,2*w,2*h,K)
  corner(b,640-w,360-h,2*w,2*h,25,G)
  if f<=5369:tx(b,640,360,'LOVE?',52,W)
 return b
@lru_cache(None)
def actor(k,star=False):
 if star:
  z=I.new('RGBA',(1516,1037))
  z.alpha_composite(I.open(P/f'art_batch01_v4_1/NAI_0006_K4_run01/v001/K{k}_star.png').convert('RGBA'),[(522,237),(528,227),(519,215),(512,208)][k-1])
 else:z=I.open(root/f'repair_R1_3_43/0006_K{k}_RGBA.png').convert('RGBA')
 return z.resize((979,670),L)
@lru_cache(None)
def dial(k):return I.open(f'dial{k}.png').convert('RGBA').resize((1280,720),L)
def replay(f):
 b=I.new('RGB',(1280,720),K)
 if f>=5478:
  if f==5479:
   for x in range(0,1280,40):ln(b,[x,0,x,720],W,2)
   ln(b,[0,152,1279,252],W,3)
  return b
 k=pose(f)
 if 5472<=f<5476:tx(b,949,448,"EVERYWHERE",74,H)
 if f<5476:
  for i in range(151):
   x=752+3*i;y=520-round((21+37*sin(i*.055)**8)*(1 if f<5410 else .32))
   ln(b,[x,520,x,y],'#293047')
  for i in range(4):tx(b,763+i*144,540,str(700+i*50),16,J)
  if f<5474:put(b,dial(7 if f<5384 or f>=5472 else max(0,6-int((f-5384)*.4))),0,0)
  if 5410<=f<5455:
   txt(b,750,290,'Argon',134,W)
   ln(b,[754,382,1193,382],F,2);txt(b,754,419,'LAST_SEEN // 03:12:44',32,H)
  if 5455<=f<=5471:
   x=round(707-58*prog(f,5455,5463));txt(b,x,448,'EVERYWHERE',88,W)
   ln(b,[x,502,1199,502],G,4)
  if 5384<=f<5472 and f<5455:words(b,f,603,970,26)
  if 5455<=f<5472:tx(b,960,346,"Searching for you",30,H)
  z=actor(k)
  if f<5386 or f>=5472:
   i=f-5382 if f<5386 else f-5468;s=[16,16,8,8,24,24,40,40][i]
   a=I.new('RGBA',b.size);a.alpha_composite(z,(92,40))
   w,h=ceil(1280/s),ceil(720/s);yy,xx=np.mgrid[:720,:1280]
   m=np.array(a.resize((w,h),I.Resampling.BOX).resize((w*s,h*s),I.Resampling.NEAREST).crop((0,0,1280,720)))
   m[:,:,3]*=(np.random.default_rng(6).random((h,w))[yy//s,xx//s]<[.26,.54,.78,.96,.76,.49,.27,.08][i])&(xx%s>0)&(yy%s>0)
   put(b,I.fromarray(m),0,0)
  else:put(b,z,92,40)
 put(b,actor(k,True),92,40)
 corner(b,32,28,1216,663,40,F)
 z=fx.stamp('ARCHIVE_PLAYBACK // 0006 // LAST_SEEN',20,F)[0].copy()
 for i in range(7,z.width,11):box(z,i,4+i%11,3,3,(0,0,0,0))
 put(b,z,71,34)
 if 5394<=f<=5418:
  box(b,876,62,319,48,None,F)
  tx(b,1035,86,'SYS_CLK '+('12.14 23:59:59' if f<5400 else '12.15 00:00:00' if f<5410 else 'T+00:00'),22,G)
  if 5398<=f<=5400:ln(b,[876,75+(f-5398)*12,1194,75+(f-5398)*12],F,2)
 return b
flight=I.open('../76/flight.png').convert('RGBA')
pad=I.open('pad.png').convert('RGBA')
cat0=I.open(root/'repair_R1_3_37/CAT_T send_violet_R37.png').convert('RGB')
def cap(b,x,y,w):
 put(b,flight.resize((w,w),L),x-w/2,y-w*.44)
def leg(b,x,y,w,h):
 box(b,x-w//2,y-h,w,h,'#ae7969',N,3)
 for i in range(6,w-4,5):
  ln(b,[(x-w//2+i+sin(k*.042+i)*2,y-k) for k in range(4,h-3,4)],'#795351' if i%2 else '#dfada0')
 for v in [y-h+4,y-28]:
  rail(b,x-w//2-4,v,w+8,20);fx.rivet(b,x,v+10)
 box(b,x-w//2,y-10,w,10,N)
def fruit(b,x,y):
 oval(b,x+20,y,93,46,U,N,3)
 for i in range(18):ID.Draw(b).arc((x-65,y-37+i,x+103,y+25+i),17,110,H)
 poly(b,[(x-95,y-14),(x-77,y-28),(x-40,y-34),(x-57,y-4),(x-29,y+12),(x-76,y+21)],C,N,2)
 ln(b,[(x-90,y),(x-118,y-10),(x-137,y-38),(x-115,y-51)],N,9)
def match(f):
 b=board(True).copy();chrome(b,f,'REGISTER',True)
 corner(b,121,111,1038,445,39,U)
 for x in [141,1139]:fx.rivet(b,x,132)
 for i in range(24):
  ln(b,[(822+i*3+7*sin(q*.03),q) for q in range(158,348,5)],'#dedad4')
 if f<=5519:
  y=seq(f,5480,257,5489,380,5491,375,5493,380,5512,380,5519,94)
  leg(b,640,y,78,224)
  ln(b,[212,440,1044,440],B,3)
  if y>245:
   poly(b,[(215,y-246),(730,y-206),(730,y-162),(215,y-202)],'#b88371',N,3)
   for i in range(7):ln(b,[220,y-240+i*5,726,y-200+i*5],A)
   dot(b,640,y-185,11,Q,N,2)
 if 5513<=f<=5550:
  a=round(1050*(1-prog(f,5513,5522)))
  oval(b,640+a,471,354,66,B,N,4);oval(b,640+a,460,352,58,W,N,3)
  for i in range(4):oval(b,640+a,460,337-5*i,49-3*i,None,F)
  ln(b,[886+a,438,1051+a,212],B,22);oval(b,881+a,436,59,18,F,N,2)
 if f>=5551:
  a=round(312*(1-prog(f,5551,5566)))
  rail(b,203,438,871,25)
  box(b,321-a,131,31,308,W,N,2);rail(b,312-a,244,54,15);fx.rivet(b,344-a,252)
  for j in range(7):
   x=920+a;y=340
   u,v=polar(x,y,115,194+j*23)
   ln(b,[x,y,u,v],C,4);oval(b,u,v,22,34,C,N,2);ln(b,[u,v-25,u,v+24],G,2)
  poly(b,[(834+a,330),(996+a,330),(975+a,438),(855+a,438)],A,N,3)
  rail(b,825+a,323,181,22)
  stroke(b,[(537,435),(537,195),(742,195),(742,435)],F)
  for x in [532,742]:ln(b,[x,423,x,436],U,3)
 arrow(b,640,380,-18,1.08)
 if 5513<=f<=5550:
  t=prog(f,5513,5529);cap(b,round(640+209*(1-t)),round(380-236*(1-t*t)),80)
 if 5498<=f<=5510:
  x=round(466+(f-5498)*26)
  for j in range(258,454,5):
   for i in range(x,x+78,6):dot(b,i+j%2*3,j,1,C)
  ln(b,[x+80,256,x+80,453],G,3);tx(b,x+40,245,'SynthID',16,C)
 words(b,f)
 return b
def windows(b,t):
 for j,label in enumerate(['01 / BRACE','02 / HOOK','03 / SPOON','04 / PAW']):
  x=round(640+(1 if j%2 else -1)*(242+270*t));y=round(380+(1 if j>=2 else -1)*(113+169*t))
  casing(b,x-239,y-110,478,220,label,True)
  if j==0:leg(b,x+15,y+77,61,142)
  if j==1:fruit(b,x,y+29)
  if j==2:
   ln(b,[x+40,y+28,x+172,y-48],B,16);oval(b,x,y+44,94,25,F,N,2);cap(b,x,y+41,83)
  if j==3:put(b,pad,x-115,y-71)
@lru_cache(48)
def cat(w):
 return cat0.resize((w,round(w/2)),L)
def touch(f):
 b=board(True).copy();chrome(b,f,'ALIGN',True)
 if f<=5681:
  windows(b,1-prog(f,5594,5616))
  x=seq(f,5594,640,5609,405,5617,405,5632,640,5636,640,5657,572);y=seq(f,5594,380,5611,202,5617,202,5632,380)
  if f>=5610:
   d=round(28*prog(f,5610,5616))
   for u in [-42+d,1276-d]:
    box(b,u,314,46,76,Q,N,2);fx.rivet(b,u+23,346,8)
   ln(b,[d+3,378,x,y+53],'#cba974')
  cross(b,640,380);arrow(b,x,y)
  words(b,f,93);return b
 if f<5712:
  windows(b,prog(f,5682,5701));casing(b,425,231,430,268,'',True)
  if f<5692:leg(b,640,424,70,148)
  elif f<5702:fruit(b,640,373)
  else:cap(b,640,390,155)
 else:
  t=prog(f,5776,5798)
  if t:b=I.blend(b,I.new('RGB',b.size,PAPER),t)
  y=seq(f,5712,290,5721,307,5745,373,5752,380)
  bottom=450+round(120*prog(f,5720,5752))
  if f<5793:
   box(b,95,79,1090,bottom-79,PAPER,N,3)
   if f>=5748:
    for j,l in enumerate('TRANSFORMING'):
     x=round(160+82*j-1100*(1-prog(f,5747,5755))+1110*prog(f,5776,5792))
     h=round(22*sin(j*1.65+(f-5741)*.18))
     poly(b,[(x,185+h),(x+82,185-h),(x+82,297-h),(x,297+h)],J if j%2 else U)
     tx(b,x+41,240,l,90,W)
   z=cat(1140);dy=y-292+round(371*prog(f,5776,5792))
   m=np.asarray(z);mask=np.uint8((np.max(abs(m.astype('i')-[239,236,230]),axis=2)>13)*255)
   contours,_=cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
   cv.drawContours(mask,[c for c in contours if cv.contourArea(c)>60],-1,255,-1)
   if f>5776:mask[:296,:535]=0
   v=max(0,bottom-dy)
   if v:b.paste(z.crop((0,0,1010,v)),(173,dy),I.fromarray(mask[:v,:1010]))
   rail(b,94,bottom,1092,13)
  if t:
   k=.64+t*.84;v=round(380-139*k)
   poly(b,[(round(640-19*k),v+3),(round(640+66*k),v+3),(round(640+66*k+v*.32),-3),(round(640-19*k+v*.32),-3)],"#f5f3ed","#163777",2)
   put(b,pad.resize((round(112*(.64+t*.84)),round(141*(.64+t*.84))),L),640-37*(.64+t*.84),380-139*(.64+t*.84))
  dot(b,640+round(69+45*t),y+round(37+18*t),4,N)
 if f<5777:cross(b,640,380);words(b,f,626)
 elif f<=5797:words(b,f,626)
 arrow(b,574 if 5756<=f<=5761 else 572,380,0)
 return b
def track(f):
 def at(*vals):return seq(f,*vals)
 ax=at(5805,572,5820,482,5822,482,5824,488,5836,524,5848,566,5856,481,5862,509,5875,856,5879,901)
 ay=at(5805,380,5822,380,5824,388,5836,436,5848,492,5856,476,5862,352,5875,230,5879,213)
 px=at(5808,640,5822,550,5824,550,5836,556,5848,566,5856,582,5862,621,5875,900,5879,906)
 py=at(5824,380,5836,412,5848,468,5856,450,5862,381,5875,266,5879,213)
 return ax,ay,px,py
def typography(b,f,m=None):
 if f>=5968:
  if f<=5986:tx(b,640,663,'A-Ah',55,H)
  return
 i=lineat(f)
 if i is None:return
 j=sum(k<=f for k in cues[i])-1
 pieces=lines[i].split();n=116
 text='SEARCHING FOR'
 upto=0 if pieces[j]=="I'm" else 9 if 'search' in pieces[j].lower() else 13
 if i==7:tx(b,133,101,"I'm",40,U)
 if upto:
  for s,x,h in [('SEARCHING',520,9),('FOR',974,13)]:
   if h>upto and j<=1:continue
   active=upto==h;r=U if active else N
   z=fx.stamp(s,n,r)[0]
   x=x-z.width//2;y=221-z.height
   if m is None:put(b,z,x,y)
   else:
    a=np.array(z);idx=m[y:y+z.height,x:x+z.width]>64
    a[idx,:3]=[250,246,236]
    # A narrow indigo contact print backs the reversed letters only within the paw.
    ink=cv.dilate(a[:,:,3],np.ones((7,7),np.uint8))
    under=np.asarray(b.crop((x,y,x+z.width,y+z.height))).copy();under[idx & (ink>128)]=[44,45,89];b.paste(I.fromarray(under),(x,y));put(b,I.fromarray(a),x,y)
 for k in range(3):
  x=488+k*103
  box(b,x,256,86,5,U if k<=max(0,(j-(i==7))//2) else T)
def chase(f):
 b=I.new('RGB',(1280,720),PAPER)
 ax,ay,px,py=track(f)
 a=I.new('RGBA',b.size)
 z=pad.resize((166,209),L)
 # Printed foreleg exits the close-up above the gate.
 for v in range(0,max(0,py-200)):
  u=round((py-200-v)*.27)
  ln(a,[px-23+u,v,px+111+u,v],'#f5f3ed')
  for x in (px-23,px+111):ln(a,[x+u,v,x+u+2,v],'#163777',3)
 a.alpha_composite(z,(px-55,py-207))
 put(b,a,0,0)
 dot(b,px+114,py+55,5,N)
 typography(b,f,np.asarray(a)[:,:,3])
 arrow(b,ax,ay,seq(f,5847,0,5855,31,5875,42))
 return b
@lru_cache(None)
def animal():
 z=cat(476)
 m=np.uint8((np.max(abs(np.asarray(z).astype('i')-[239,236,230]),axis=2)>12)*255)
 contours,_=cv.findContours(m,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
 cv.drawContours(m,[c for c in contours if cv.contourArea(c)>24],-1,255,-1)
 z=z.convert('RGBA');z.putalpha(I.fromarray(m));return z
@lru_cache(None)
def plate(layer):
 b=I.new('RGBA',(920,520))
 if layer==0:
  b.paste(old.crop((0,0,920,520)))
  for i in (7,12):box(b,i,i,920-2*i,520-2*i,None,S)
  for x in (28,892):
   for y in (29,491):cross(b,x,y,F)
  put(b,dial(0).resize((551,310),L),226,1)
  put(b,actor(1).resize((427,292),L),264,9)
 if layer==1:
  for x,y in [(275,438),(648,467),(179,461),(742,476)]:
   top=round(286+(x-460)*tan(radians(4.5)))
   leg(b,x,y,28,y-top)
  poly(b,[(125,251),(794,304),(794,332),(125,279)],'#a16a5b',N,3)
  for i in range(3,25,4):ln(b,[128,251+i,791,304+i],A)
  for x in (177,744):fx.rivet(b,x,round(270+(x-125)*.079))
  poly(b,[(125,251),(242,215),(858,264),(794,304)],'#caa99c',N,2)
  for j in range(6):ln(b,[236-j*17,218+j*5,850-j*10,267+j*6],A)
 if layer in [2,3]:
  z=animal()
  mask=I.new('L',z.size);poly(mask,[(0,0),(476,0),(476,97),(321,97),(308,119),(265,141),(204,122),(0,122)],255)
  if layer==3:mask=mask.point(lambda x:255-x)
  q=I.new('RGBA',z.size);q.paste(z,(0,0),mask);put(b,q,265,158)
  if layer==2:dot(b,481,290,2,N)
 return b
@lru_cache(None)
def composite():
 b=plate(0).copy()
 for i in [1,3,2]:b.alpha_composite(plate(i))
 return b.convert('RGB')
@lru_cache(20)
def chassis(f):
 y,x=np.ogrid[:720,:1280]
 a=((x+f)%9<4).astype('f')+((x+y*tan(radians(5.2))-f)%9<4)
 b=I.fromarray(np.uint8(a[:,:,None]*6+[25,30,48]))
 for v in (56,624):
  rail(b,41,v,1198,25)
  for u in range(62,1220,94):fx.rivet(b,u,v+13)
 for x in (68,1210):
  for y in (160,560):gear(b,x,y,50,f*2)
  ln(b,[x,220,x,497],F,4)
  for y in range(228,490,12):ln(b,[x-12,y,x+12,y],J,2)
 return b
def pull(f):
 if f<5968:
  scale=3.6 if f<5929 else 1.66
  x=seq(f,5891,906,5902,799,5916,906,5928,786,5929,687,5940,590,5955,690,5967,607)
  y=244 if f<5929 else 328
  b=composite().transform((1280,720),I.Transform.AFFINE,(1/scale,0,460-x/scale,0,1/scale,280-y/scale),I.Resampling.BICUBIC)
  ax=x-5;ay=y
 else:
  b=chassis(tick(min(f,5981),5968)-5968).copy()
  x=seq(f,5968,577,5972,577,5973,603,5975,662,5977,631,5980,640)
  ax=572;ay=380
  box(b,x-450,112,920,520,K)
  put(b,composite(),x-460,100)
  for j in [-1,1]:
   u=577+j*(460+round(78*prog(f,5972,5979)))
   box(b,u-13,268,27,163,Q,N,3)
   for v in range(280,427,7):ln(b,[u-10,v,u-4+(v%5==0)*8,v],N)
   poly(b,[(u,330),(u-j*28,348),(u,372)],Q,N,2)
   dot(b,u,350,10,N);fx.rivet(b,u,350)
   if f<=5972:
    ln(b,[u,351,ax,ay+54],N,5);ln(b,[u,351,ax,ay+54],Q,2)
   elif f<5978:ln(b,[u,351,u-j*(5978-f)*38,476],Q,2)
  if f>=5981:cross(b,640,380,S)
 typography(b,f)
 arrow(b,ax,ay,42 if f<5968 else 0)
 return b
@lru_cache(None)
def outline(i):
 z=plate(i);m=np.asarray(z)[:,:,3]
 a=cv.Canny(m,35,120)
 y,x=np.ogrid[:520,:920]
 q=I.new('RGBA',z.size,U);q.putalpha(I.fromarray(a*((x+y)%15<8)))
 return q
def diff(f):
 b=chassis(13).copy() if f<6008 else board(True).copy()
 if f>=6008:chrome(b,f,'REGISTER',True)
 t=prog(f,5997,6007)
 if f<6018:put(b,plate(0),180,100)
 elif f<6044:
  z=plate(0).crop((210,0,821,290))
  put(b,z,390,100)
 for i,a in ((1,6018),(3,6070),(2,6044)):
  if f<6008:
   q=I.new('RGBA',(920,520),U);q.putalpha(plate(i).getchannel('A'));put(b,q,round(180+28*(1-t)),100)
  if f<a:put(b,plate(i),180,100)
  elif f<a+6 and f<6071:put(b,outline(i),180,100)
 if f<6071:cross(b,640,380)
 if f<6044:arrow(b,572,380)
 trails(b,f);words(b,f,630,640,27)
 return b
