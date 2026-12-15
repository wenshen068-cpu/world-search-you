from common import *
sys.path.insert(0,'../..')
from runtime_v41 import playback
keys=[[6221,6242,6260,6318,6360,6430],[6431,6456,6475,6488,6535,6559],[6581,6596,6605,6606,6631,6634],[6671,6700,6761,6784,6807,6831],[6855,6864,6869,6925,6982,7012]]
lyrics=M['lyrics'][-20:-16]
cues=[([6221,6242,6256,6262,6279,6288,6293,6306,6313],6331),([6433,6442,6449,6461,6486,6495,6501,6513,6521],6535),([6642,6651,6657,6669,6695,6703,6710,6716,6722,6728],6745),([6852,6864,6878,6885,6904,6909,6916,6936],6950)]
def lineat(f):return next((i for i,(a,e) in enumerate(cues) if a[0]<=f<=e+4),None)
def shown(f):
 i=lineat(f)
 if i==None:return ''
 return ' '.join(t for t,a in zip(lyrics[i]['text'].split(),cues[i][0]) if f>=a)
def word(f):return (shown(f).split() or [''])[-1]
def loglyrics():
 with open('lyrics.csv','w',newline='',encoding='utf-8-sig') as o:
  w=csv.writer(o);w.writerow(['shot','LRC','text','word','mix_on_est','mix_end_est','display_in','display_last','note'])
  for i,(l,(a,e)) in enumerate(zip(lyrics,cues)):
   assert '['+l['time']+'0]'+l['text'] in Path('v27.lrc').read_text('utf-8-sig') and len(l['text'].split())==len(a)
   for t,f,g in zip(l['text'].split(),a,a[1:]+[e+1]):w.writerow([l['shot'],l['time'],l['text'],t,6227 if f==6221 else f,g-1,6214 if f==6221 else f,e+3,'87 Each → 88' if f==6221 else 'mix + spectrum / structural titles separate'])
def event(f):
 return next((name for a,name in reversed([(6221,'rims'),(6238,'compress'),(6242,'land'),(6246,'boot'),(6296,'probe'),(6310,'hold'),(6322,'return'),(6331,'approach'),(6360,'tap'),(6380,'rest'),(6431,'push'),(6450,'offer'),(6472,'hover'),(6480,'pass'),(6488,'dismiss'),(6491,'sink'),(6535,'contact'),(6536,'echo'),(6560,'entry'),(6564,'lean'),(6574,'listen'),(6592,'lift'),(6596,'dry'),(6602,'lift2'),(6606,'cross'),(6627,'exit'),(6631,'star'),(6633,'clear'),(6635,'pair'),(6675,'split'),(6701,'test'),(6751,'SHARD_01'),(6773,'SHARD_02'),(6795,'SHARD_03'),(6818,'SHARD_04'),(6841,'spread'),(6845,'merge'),(6855,'press'),(6857,'converge'),(6869,'portrait'),(6895,'P10'),(6961,'withdraw'),(7012,'sill')]) if a<=f))
def log(b,f):
 for a,e,t in [(6470,6545,'TRAPPED IN LO-O-OVE'),(6680,6750,'FRAGMENTS -> CELL 64x'),(6895,6960,'EXECUTION given -> SEARCH returned')]:
  if a<=f<=e:
   w=round(15*len(t)+184);box(b,640-w//2,636,w,27,N);tx(b,640,649,'PRIOR // '+t,24,W)
   for x in (640-w//2,636+w//2):box(b,x,636,4,27,G)
def line(b,f):
 i=lineat(f)
 if i is None:return
 a,e=cues[i];p=shown(f).split();u=1-prog(f,e,e+4)
 if not u:return
 z=I.new('RGBA',b.size)
 def printat(x,y,words,s,c=N,vertical=False):
  if not words:return
  t=' '.join(words);r=fx.stamp(t,s,c)[0].copy()
  if words[-1]==p[-1]:
   n=max(k for k in a if k<=f)
   d=round(.6*s*len(words[-1])*prog(f,n-1,n+2))
   box(r,r.width-d-2,r.height-3,max(1,d),3,G if c==W else V)
  if vertical:r=r.transpose(I.Transpose.ROTATE_90)
  z.alpha_composite(r,(round(x-r.width/2),round(y-r.height/2)))
 if i==0:
  q=prog(f,6221,6229);y=round(630-546*q);w=round(104+820*q);x=640-w//2
  box(z,x+3,y-17,w,43,J);box(z,x,y-21,w,43,N if q<.5 else PAPER,N,2)
  if q==1:
   for h in [x+13,x+w-13]:dot(z,h,y,5,F,N)
  printat(640,y,p[:6],27,N if q>=.5 else W)
  printat(640,132,[t.upper() for t in p[6:]],43,U)
 if i==1:
  printat(760,83,p[:4],38,J);printat(261,361,p[4:],33,U,True)
 if i==2:
  if f<6675:printat(640,82,p,39)
  else:
   printat(236,23,p[:3],30,W);printat(921,23,p[4:],24,G)
 if i==3:
  printat(197,115 if f>=6869 else 24,p[:4],30,J if f>=6869 else W)
  printat(1051,188,p[4:],29,U)
 if u<1:z.putalpha(z.getchannel('A').point(lambda a:round(a*u)))
 put(b,z,0,0)
def stroke(b,p,c=N,w=2,dashed=True):
 if not dashed:ln(b,p,c,w);return
 d=0
 for (x,y),(u,v) in zip(p,p[1:]):
  r=hypot(u-x,v-y)
  for k in range(ceil(d),ceil(d+r)):
   if k%17<10:ln(b,[(round(x+(u-x)*(i-d)/r),round(y+(v-y)*(i-d)/r)) for i in (k,k+1)],c,w)
  d+=r
def ellipse(x,y,r,h):return [(round(x+r*cos(radians(i))),round(y+h*sin(radians(i)))) for i in range(361)]
def cap(b,x,y,r):
 oval(b,x,y,r,r*.49,'#d27d68',N,max(2,r//17))
 oval(b,x,y+r*.21,r*.95,r*.3,'#ffe7cd',N,max(2,r//20))
 for i in range(-6,7):
  a=i*r/7;ln(b,[x+a*.55,y+r*.12,x+a,y+r*(.48-.14*abs(i)/6)],A,max(1,r//28))
 for i in [-.52,.02,.5]:oval(b,x+i*r,y-r*.25,r*.112,r*.061,W)
@lru_cache(1)
def machine():
 b=fx.stock(352,350,[63,75,101],29,4)
 for y in range(9,350,14):
  ln(b,[0,y,352,y],J)
  for x in range(10,352,19):dot(b,x,y,1,F)
 for x in [14,36,164,195,256,326]:
  pipe(b,[(x,330),(x,220),(x+24,196),(x+24,92)],14)
  for y in [238,292]:put(b,silver(22,11),x-11,y)
 for i in range(6):pipe(b,[(0,109+i*11),(140-i*7,109+i*11),(182-i*7,151+i*11),(310,151+i*11)],8)
 put(b,silver(84,198),253,101);box(b,258,106,74,188,N)
 put(b,silver(211,62),24,234);box(b,29,240,201,50,N)
 for x in [19,242,342]:
  for y in [98,219,302]:fx.rivet(b,x,y)
 return b
def tank(f):
 t=tick(f,6242);fill=prog(t,6251,6288);u=prog(t,6246,6271);v=prog(t,6255,6295)
 wob=seq(t,6242,-10,6247,9,6252,-5,6257,3,6262,0)
 b=machine().copy();a=sin(.19*(min(t,6350)+.16*max(0,t-6350)))
 for j in range(3):gear(b,177+30*j,179-26*j,32-j*4,t*.8*(-1)**j)
 dialface(b,102,160,81,u*(.8+.045*a),'PSI')
 dialface(b,202,198,39,fill*.6)
 for j in range(29):
  y=282-j*6;box(b,265,y,33,4,G if j<fill*29 else J);box(b,304,y,21 if j%4==0 else 9,2,W)
 for i in range(4):ID.Draw(b).arc((263+i,109,347+i,288),115,241,'#b4cfdf',1)
 tx(b,129,263,'MEM_FILL: '+str(round(100*fill))+'%',22,W)
 for j in range(24):box(b,35+j*8,282,6,3,G if j<fill*24 else J)
 for i in range(9):ln(b,[(j,65+i*3+sin(.023*j+i*.18)*4+wob*cos(j*.009)) for j in range(352)],G if i<2 else F,2)
 for i,x in enumerate([62,172,276]):
  y=round(62+45*(1-v)+wob*cos(i*2)+a*3)
  if not i:
   oval(b,x,y,35,17,U,W,2);ln(b,curve([(x-24,y+4),(x+14,y+4),(x+21,y-9),(x+15,y-12)]),Q,5)
  elif i==1:cap(b,x,y,39)
  else:
   for j,c in [(3,Q),(0,W)]:ln(b,[(x-33+j,y-14),(x+26+j,y-21),(x+31+j,y+18)],c,4)
   rectdash(b,x-26,y-13,51,29,H)
 return b
def vessels(f):
 b=board(True).copy();chrome(b,f,'RESERVOIR',True)
 q=prog(f,6431,6465);t=min(1,((f-6221)/21)**2)
 if q:b=I.blend(b,old,q);chrome(b,f,'RESERVOIR',True)
 for j in (0,1):
  x=round((360+560*j)*(1-q)+(-180+940*j)*q)
  r=round(176+184*q);h=round(34-19*q)
  y=round(194+8*t-48*q);z=round(y+350*t+28*q)
  if not j and 6238<=f<6242:z-=4
  if j:x+=seq(f,6359,0,6360,2,6362,-2,6364,1,6366,0)
  if t==1:
   if j:stroke(b,[(x-r+10,z+h+3),(x+r-10,z+h+3)],F)
   else:oval(b,x+7,z+16,r+3,h-9,J)
  if not j and z>y:
   a=tank(f).resize((2*r,z-y),L)
   if q:a=I.blend(a,I.new('RGB',a.size,B),q*.2)
   put(b,a,x-r,y);oval(b,x,z,r,h,B,N,2)
   for i in range(-12,13):ln(b,[x+i*r*.07,z+7,x+i*r*.07,z+14],F)
   
  if z>y:
   for a in [-r,r]:stroke(b,[(x+a,y),(x+a,z)],N,2,j)
   if j:
    stroke(b,ellipse(x,z,r,h)[:181])
    ln(b,[x-r+10,z,x+r-10,z],N,2)
  if not j and z>y:oval(b,x,y,r,h,PAPER)
  stroke(b,ellipse(x,y,r,h),N,2,j)
 if f<6431:
  arrow(b,seq(f,6295,640,6310,536,6321,536,6330,640,6359,740,6360,746,6366,714,6380,640),seq(f,6330,380,6360,313,6380,380),seq(f,6295,0,6310,-78,6321,-78,6330,0,6355,82,6366,74,6380,0))
 else:
  if 6450<=f<6488:
   w=round(110*(prog(f,6449,6455)-prog(f,6483,6488)))
   rectdash(b,1120-w,103,w,32,S)
   if w>91:tx(b,1065,119,'+ ADD',23,B)
  x=seq(f,6431,640,6465,866,6472,1060,6479,1060,6485,1111,6491,958,6508,762,6514,760)
  y=seq(f,6431,380,6465,124,6472,100,6479,100,6485,159,6491,216,6529,545,6535,580)
  if f>=6536:
   for g in (6535,6545):
    if f>g:oval(b,760,580,3*(f-g),.6*(f-g),None,U)
  arrow(b,x,y,seq(f,6431,0,6465,85,6472,161,6491,180))
 return b

dialmap=json.loads(Path('dialmap.json').read_text())
def pose(f):return 1+sum(f>=i for i in [6574,6592,6596,6602,6606,6607,6619])
def crosshair(b,x,y,d,h):
 ln(b,[x-d,y,x+d,y],U,3);ln(b,[x,y-h,x,y+h],U,3)
def memory(f):
 st=playback.at(f);b=darkroom().copy()
 if f<6633:
  corner(b,40,30,1200,654,40,J)
  box(b,58,46,528,42,PAPER);tx(b,322,67,'ARCHIVE_PLAYBACK // 0007 // BUCKET',24,U)
  for x in (64,73,90,153,203,496,511,538):
   box(b,x,48,7,8,S);box(b,x+5,54,6,4,S)
  tx(b,1133,65,'MEMORY_07',23,U);dot(b,1044,65,14+round(2*sin(.12*f)),None,U,2);dot(b,1044,65,7,None,V,2)
  for l,r in ((65,515),(895,1205)) if f>=6592 else ((65,1205),):
   ln(b,[l,682,r,682],F)
   if l<65+round((f-6560)*15.7):ln(b,[l,682,min(r,65+round((f-6560)*15.7)),682],U,2)
 if f<6629:
  z=art('d'+str(dialmap[str(f)]))
  if f<6592:put(b,z.crop((610,297,900,690)).resize((407,551),L),562,93)
  else:put(b,z,0,0)
 k=[0,1,2,3,2,3,4,4][pose(f)-1]
 s=586 if f<6592 else 318
 x,y=(418,85) if f<6592 else (548,395)
 if f<=6632:
  z=art({6595:'hit1',6602:'hit2',6605:'hit3'}.get(f,'p'+str(k))).resize((s,s),L);star=art('s'+str(k)).resize((s,s),L)
  if f<6574:
   r=3*(1-prog(f,6564,6573));z=z.rotate(-r,I.Resampling.BICUBIC,center=(340,350))
  if st.body=='grid':
   p=st.pitch;z=z.resize((ceil(s/p),)*2,I.Resampling.BOX).resize((s,s),I.Resampling.NEAREST)
   mask=I.new('L',(s,s))
   for l,t,r,h in playback.rectangles(st,(x,y,x+s,y+s)):box(mask,l-x,t-y,r-l,h-t,255)
   z.putalpha(I.fromarray(cv.bitwise_and(np.asarray(mask),np.asarray(z.getchannel('A')))))
  if st.body!='off':put(b,z,x,y)
  if f>=6627:
   if f>=6631:
    l,t,r,h=star.getbbox()
    for radius in [32,37]:dot(b,x+(l+r)//2,y+(t+h)//2,radius,None,'#beadd2')
   put(b,star,x,y)
 if f>=6606:
  a=prog(f,6605,6618);crosshair(b,760,580,5+round(33*a),5+round(33*a))
 return b
skin='#f6cdb6';rose='#e7948a';mint='#89d6cc'
def hand(b,x,y,s,mirror=1,closed=False):
 def pts(p):return [(x+i*mirror*s,y+j*s) for i,j in p]
 p=[(-66,23),(-45,-5),(-30,-9),(-10,-26),(0,-24),(-11,-6),(18,-6),(36,-11),(44,-8),(43,-3),(25,6),(10,17),(-31,20),(-43,32)]
 if closed:p=[(-50,15),(-24,-18),(-7,-22),(10,-10),(21,5),(11,21),(-12,17),(-24,9)]
 poly(b,pts(p),skin,N,max(2,round(2*s)))
 for i in range(3):
  u=[(-3+i*6,-13+i*6),(6+i*5,-3+i*5),(1+i*5,3+i*5)] if closed else [(2+i*3,4+i*5),(19+i*3,2+i*4),(35+i*3,-7+i*3)]
  ln(b,pts(u),A,max(1,round(1.3*s)))
 poly(b,pts([(-72,28),(-42,-6),(-24,14),(-45,33)]),U,N,2)
 for i in range(5):ln(b,pts([(-49-i*3,5+i*3),(-34-i*3,20+i*3)]),H,2)
def spoon(b,x,y,s,a):
 pts=[(x+u*s,y+a-u*a/58) for u in [-54,57]]
 for k,c in [(9,N),(6,F),(2,W)]:ln(b,pts,c,max(1,round(k*s)))
 oval(b,x+57*s,y,22*s,9*s,W,N,max(2,round(2*s)));oval(b,x+57*s,y,16*s,5*s,F)
 hand(b,x-18*s,y+a*1.3,s,1,True)
def pair(b,f):
 q=prog(f,6635,6645);x=round(760-120*q);y=round(580-220*q)
 crosshair(b,x,y,38+round(602*q),38+round(225*q))
 if q:
  for i in (0,1):
   u=63+618*i;corner(b,u,138,535,427,round(28*q),J)
   for j in range(76):box(b,u+4+7*j,539,2,10 if j%5==0 else 4,F)
  t=prog(f,6644,6653);v=prog(f,6651,6669)
  z=I.new('RGBA',b.size)
  spoon(z,257,425-139*t+53*prog(f,6653,6670),3.45,-59+140*t)
  arrow(z,947,499-145*prog(f,6640,6659)+seq(f,6668,0,6670,13,6674,0),0,1.85)
  xx=454+493*v;yy=356-139*t+119*v-103*sin(pi*v)+seq(f,6668,0,6670,13,6674,0)
  cap(z,xx,yy,79)
  z.putalpha(z.getchannel('A').point(lambda a:round(a*q)));put(b,z,0,0)
def paw(b,x,y,r):
 for k in (-1,0,1):
  oval(b,x+k*.69*r,y-.65*r+abs(k)*4,r*.36,r*.47,W,N,2)
  dot(b,x+k*.69*r,y-.65*r+abs(k)*4,r*.22,rose)
 oval(b,x,y+6,r,.71*r,W,N,2);oval(b,x,y+6,.54*r,.42*r,rose)
@lru_cache(400)
def life(group,index,side,phase):
 c=['#424c75','#3b676a','#704d69','#4e4266'][group];b=I.new('RGB',(160,72),c)
 for i in range(-72,160,8):ln(b,[i,0,i+72,72],J if group!=0 else '#545984')
 for i in (4,150):
  for j in (5,61):box(b,i,j,6,5,G)
 v=phase/6;d=int(15*v);x=75+d-7;y=37
 if group==0:
  if side:
   pts=curve([(8,48),(39,13+d),(88,60-d),(119,13),(140,29)])
   ln(b,pts,W,4);dot(b,140,29,8,Q,N,2)
   if index%2:arrow(b,116,19,60,.72)
  elif index==2:
   oval(b,78,38,50,23,U,W,2);ln(b,curve([(38,40),(88,43),(105,23),(94,20)]),Q,4)
  else:paw(b,x+index*4,41-d//2,23)
 if group==1:
  if side:
   arrow(b,80,28,-22+index*12,.72);cap(b,80,16+d*.6,27+index*2)
  else:spoon(b,63,20+d+index*3,.98,15-d-index*4)
 if group==2:
  for i in range(3):ln(b,[8,51+i*5,150,51+i*5],W,2)
  if not side:
   x-=d*2
   poly(b,[(x-19,31),(x+18,31),(x+13,51),(x-13,51)],rose,N,2)
   ln(b,[x,32,x+d-8,12],mint,4)
   for i in range(5):dot(b,*polar(x+d-8,17,7,72*i),6,H,N)
  elif index==2:
   box(b,50,5,22,35,T,N,2);arrow(b,58,40,-90,.68)
  else:rectdash(b,43+d,9,70,40,W)
 if group==3:
  hand(b,84+d if not side else 76-d,30+index*3,.84+index*.04,1 if not side else -1)
  if index%2:ln(b,[70,60,90,60],Q,2)
 box(b,0,0,160,72,None,W,2);return b
tags=['C++ -> RUST [800K LOC]','LIBGAV1_VEC [2.7x]','FLEET_MEM [-300 TiB]','QUBIT_OPT [-40%]']
def engineering(g,t):
 b=I.new('RGB',(640,288),K)
 for i in range(-280,640,9):ln(b,[i,0,i+288,288],'#252d46')
 for j in range(8):
  y=57+28*j
  for i in range(24):
   x=22+25*i;box(b,x,y,3,3,F)
  if g==0:
   y0=round(y+(7-2*j)*28*(1-t))
   p=[(19,y),(74+16*j,y),(239+21*j,y0),(602,y0)];ln(b,p,[mint,Q,W,H][j%4],3)
   for x,h in p:dot(b,x,h,6,N,G,2)
  if g==1:
   y0=round(148*(1-t)+y*t);ln(b,[25,y0,614,y0],F)
   for i in range(8):box(b,30+round((i*76+13*j+144*t)%550),y0-6,25,12,mint if j%2 else Q)
  if g==2:
   box(b,round(606-196*t),y-13,round(1+196*t),28,W)
   for i in range(15):box(b,20+round((i*39+(j%2)*7)*(1-.36*t)),y-11,24,22,[G,'#9387bc',H][(i+j)%3],B,2)
  if g==3 and j<4:
   for h in (-1,1):
    X=np.arange(28,611,4);Y=y*2-34+h*15*np.cos(pi*((X-28)/582+t))
    ln(b,list(zip(X.tolist(),Y.tolist())),mint if h>0 else Q,3)
    if t<.8:ln(b,[30,Y[0],600-700*t,Y[0]],F)
    dot(b,28+int(578*t),Y[int((len(Y)-1)*t)],6,W)
 return b

glyph.update(V=[[12,0],[55,164],[98,0]],L=[[16,0],[16,164],[100,164]],D=[[16,180],[16,16],[72,16],[96,42],[96,140],[72,164],[16,164]])
def pieces(b,f):
 t=prog(f,6856,6869);z=typeplate('PIECES',34,W).copy()
 for i in range(10):
  x=9+i*14;y=5+(i*11)%29;box(z,x,y,5,5,(0,0,0,0))
  box(b,round(560+x+(1-t)*sin(i)*29+20*t*i-88*t),round(y+9*(1-t)+t*30),4,4,H)
 if t<1:
  for i in range(6):
   put(b,z.crop((i*24,0,i*24+24,z.height)),568+24*i+(i-3)*28*t,round(t*18))
def tiles(b,f):
 t=prog(f,6840,6844);m=prog(f,6856,6869)
 cols,rows=next((c,r) for a,c,r in [(6679,2,1),(6684,2,2),(6689,4,2),(6694,4,4),(7013,8,8)] if f<=a)
 cw,ch=1280//cols,576//rows
 g=next((i for i,(a,e) in enumerate(windows) if a<=f<=e),None)
 test=6701<=f<=6750
 if test:g=int(f>=6726)
 if g!=None:
  a,e=(6701+25*g,6725+25*g) if test else windows[g]
  p=prog(f,a-1,a+3)-prog(f,e-5,e);eng=engineering(g,prog(f,a+3,e-5))
 for j in range(rows):
  for i in range(cols):
   group=i//(cols//2)+2*(j>=rows//2 and rows>1)
   if cols==2:group=1
   phase=round(3+3*sin(.15*(tick(min(f,6841),6675)-6675)+j*1.5+i//2-.9*(i%2)))
   z=life(group,(j+i//2)%4,i%2,phase)
   flip=g==group and (not test or j==0 and i%4 in (1,2))
   w,h=cw-3,ch-3
   if flip:
    u=i%4*160;v=j%4*72
    if p>.5:z=eng.crop((u,v,u+160,v+72))
    w=max(3,round(w*abs(cos(p*pi))))
   x,y=(i+.5)*cw,52+(j+.5)*ch
   if t:
    k=max(abs(i-3.5),abs(j-3.5));v=prog(f,6856+(3.5-k)*1.3,6866+3.5-k)
    x=(x+copysign(4*t,x-640))*(1-v)+(430+(i+.5)*52.5)*v
    y=(y+copysign(4*t,y-340))*(1-v)+(112+(j+.5)*60)*v
    w=round(w*(1-v)+53*v);h=round(h*(1-v)+60*v)
   if cols<8:
    area=I.new('RGB',(w,h),J)
    sw=min(w,round(h*160/72));sh=min(h,round(w*72/160))
    for r in range(3,60,6):
     for a in (r,h-r):ln(area,[5,a,w-6,a],B)
    area.paste(z.crop((2,2,158,70)).resize((sw,sh),I.Resampling.BICUBIC),((w-sw)//2,(h-sh)//2));box(area,0,0,w,h,None,W,2);z=area
   elif (w,h)!=(160,72):z=z.resize((w,h),I.Resampling.BILINEAR)
   b.paste(z,(round(x-w/2),round(y-h/2)))
 if g!=None:
  x=g%2*640;y=52+g//2*288
  if test:x+=160;y=52
  w,h=(318,70) if test else (636,284)
  rectdash(b,x+1,y+1,w,h,Q)
  if not test:
   box(b,x+6,y+4,626,34,G);tx(b,x+319,y+21,f'SHARD_0{g+1} // '+tags[g],25,N)
  arrow(b,x+w-14,y+round(42+(h-57)*prog(f,a,e)),46,.79)
 if 6857<=f<=6868:
  z=art('d6857')
  for i in (-1,1):
   for j in (-1,1):
    x=420 if i<0 else 640;y=84 if j<0 else 314
    put(b,z.crop((x,y,x+220,y+230)),x+i*round(301*(1-m)),y+j*round(92*(1-m)))
 pieces(b,f)
 if f>=6845:
  y=round(698-49*prog(f,6844,6850))+3*(f>=6855)+round(56*prog(f,6856,6861))
  saved=b.crop((530,674,750,720))
  box(b,540,y-17,200,41,J);box(b,540,y-20,200,40,K,G,2);tx(b,640,y,'[ MERGE ]',28,W)
  b.paste(I.new("RGB",(220,720),K).crop((0,0,220,4)),(530,670));b.paste(saved,(530,674))
  arrow(b,seq(f,6845,1222,6851,704,6856,704,6868,886),seq(f,6845,590,6851,640,6854,640,6855,643,6868,586),seq(f,6845,35,6851,-142,6856,-142,6868,-45))
windows=[(6751,6772),(6773,6794),(6795,6817),(6818,6840)]
@lru_cache(1)
def bust():
 z=art('d6869').copy();z.alpha_composite(art('portrait').resize((394,413),L),(443,179));return z
@lru_cache(1)
def view():
 z=I.new('RGBA',(1280,720));garden(z,3338);return z
def merge(b,f):
 m=prog(f,6961,7012);x=round(430-220*m);y=round(112-72*m);w=round(420+440*m);h=round(592-52*m)-y
 if f<7012:
  z=bust().copy()
  if m:z.putalpha(z.getchannel('A').point(lambda a:round(a*(1-prog(f,6961,6995)))))
  put(b,z,0,0)
  layer=I.new('RGBA',b.size)
  box(layer,x,y,w,h,None,N,3)
  corner(layer,x-7,y-7,w+14,h+14,27,U)
  for j in range(1,8):
   for v in [y-6,y+h]:box(layer,x+round(w*j/8),v,2,6,J)
  for i in [-1,1]:
   k=640+i*235
   for j in range(51):ln(layer,[k,134+9*j,k+i*(16 if j%5==0 else 6),134+9*j],F)
  layer.putalpha(layer.getchannel('A').point(lambda a:round(a*(1-prog(f,6997,7012)))))
  put(b,layer,0,0)
 if f<6977:
  u=(1 if f<6895 else .30)*(1-prog(f,6960,6977))
  z=I.new('RGBA',b.size);title(z,640,54,'EVOLVED',70,U)
  box(z,893,50,281,44,None,C,3);tx(z,1033,72,'STATUS: EVOLVED',27,C)
  z.putalpha(z.getchannel('A').point(lambda a:round(a*u)));put(b,z,0,0)
 if f>=6978:
  q=prog(f,6978,7012);z=view();l=round(640*q);v=round(280*q)
  if l:put(b,z.crop((640-l,540,640+l,626)),640-l,round(y+h))
  if v:put(b,z.crop((160,max(0,280-v),283,min(540,280+v))),x-50,max(0,280-v))
 arrow(b,round(886-723*m),round(586-111*m-65*sin(m*pi)),round(-45+68*m))
def frame(f):
 if f==6221:
  b=I.open("F6220.png").convert("RGB");chrome(b,f,"RESERVOIR",True);return fx.clean(b)
 if f<=6559:b=vessels(f)
 elif f<=6634:b=memory(f)
 elif f<=6674:
  b=old.copy();chrome(b,f,'PAIR',True);pair(b,f)
 elif f<6869:
  b=I.new('RGB',(1280,720),K);chrome(b,f,'SHARDS');box(b,0,0,1280,52,K)
  if not 6695<=f<=6748:tx(b,1144,22,f'00:03:{f//30%60:02}.{f%30:02} // F{f}',18,F)
  else:tx(b,1195,22,f'00:03:{f//30%60:02}.{f%30:02}',18,F)
  tiles(b,f)
  if 6680<=f<=6696 and f%5 in [0,1]:
   previous=I.new('RGB',b.size,K);tiles(previous,f-2)
   b.paste(previous.crop((640,52,1280,628)),(640,52))
 else:
  b=old.copy();chrome(b,f,'MERGE' if f<6998 else 'BLOOM_LAB',True)
  box(b,0,0,910,41,PAPER)
  if f<6998:tx(b,105,20,'07 / MERGE',20,J)
  merge(b,f)
 line(b,f);log(b,f)
 return fx.clean(b)


