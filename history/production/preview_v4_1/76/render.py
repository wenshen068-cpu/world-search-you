from pathlib import Path
import sys,os,subprocess as sp,csv,json
from math import *
from functools import lru_cache
import numpy as np,cv2 as cv
from PIL import Image as I,ImageDraw as ID,ImageFilter
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
os.chdir(D)
P=D.parents[1]
import finish_v4_1 as fx
M=json.loads(Path('shots_manifest_prod.json').read_text('utf8'))
sat=json.loads(Path('sat.json').read_text())
shots=[s for s in M['shots'] if s['segment']=='III']
assert len(shots)==11 and sum(s['frames'] for s in shots)==805
song=D/'song.mp3'
N='#191e30';W='#f6f2ea';G='#8bcabc';H='#dfc8ff';V='#9b51e0';U='#664383';S='#726d70';B='#364157';T='#c3b8a7';A='#974838';L=fx.L
def extract():
 # replay frozen SVG sequence from local dial.json
 sp.run(['node','extract.cjs'],check=True)
if '--extract' in sys.argv or not Path('cache/k9.png').exists():extract()
raw=sp.check_output(['ffmpeg','-v','error','-ss','89.76','-i',str(song),'-t','2.82','-ar','16000','-ac','1','-f','f32le','-'])
env=np.array([np.sqrt(np.mean(q*q)) for q in np.array_split(np.frombuffer(raw,'<f4'),158)])
env/=env.max()
def prog(f,a,z):
 t=min(1,max(0,(f-a)/(z-a)));return t*t*(3-2*t)
def seq(f,*args):return round(np.interp(f,args[::2],args[1::2]))
def tick(f,a=0):return a+int(floor((f-a)*.4)*2.5+.5)
def box(b,x,y,w,h,c=None,o=None,k=1):ID.Draw(b).rectangle((x,y,x+w-1,y+h-1),c,o,k)
def ln(b,p,c=N,w=1):ID.Draw(b).line(p,c,w,joint='curve')
def poly(b,p,c,o=None,k=1):ID.Draw(b).polygon(p,c,o,k)
def oval(b,x,y,r,h,c=None,o=None,k=1):ID.Draw(b).ellipse((x-r,y-h,x+r,y+h),c,o,k)
def dot(b,x,y,r,c=None,o=None,k=1):oval(b,x,y,r,r,c,o,k)
def tx(b,x,y,t,s=16,c=N):fx.text(b,x,y,str(t),s,c)
def put(b,a,x,y):b.paste(a,(round(x),round(y)),a if a.mode=='RGBA' else None)
def polar(x,y,r,a):return round(x+r*cos(radians(a))),round(y+r*sin(radians(a)))
def dash(b,x,y,z,v,c=T):
 n=ceil(hypot(z-x,v-y)/12)
 for i in range(n):ln(b,[(x+(z-x)*t/n,y+(v-y)*t/n) for t in (i,i+.52)],c)
@lru_cache(32)
def art(n):return I.open('cache/'+n+'.png').convert('RGBA')
@lru_cache(40)
def silver(w,h):
 a=fx.steel(w,h);return I.fromarray(np.uint8(np.clip(np.asarray(a)*[.83,.94,1.04]+[0,4,10],0,255)))
def rail(b,x,y,w,h=16,gold=True):
 put(b,(silver if gold else fx.steel)(w,h),x,y);box(b,x,y,w,h,None,N)
 for i in range(8,w-6,5):ln(b,[x+i,y+1,x+i,y+(h*.72 if (i-8)%25==0 else h*.32)])
def paper(w,h):return stock.crop((0,0,w,h))
stock=fx.stock(1280,720,[243,238,228],39,3.6)
old=fx.stock(1280,720,[239,236,230],84,2.7)
fx.G=G
desk=I.blend(fx.paper,stock,.34)
def panel(b,x,y,w,h,title=''):
 fx.drop(b,x,y,w,h);box(b,x+4,y+4,w,h,N);put(b,fx.raised_card(paper(w,h)),x,y)
 box(b,x,y,w,h,None,N,2)
 if title:
  box(b,x+2,y+2,w-4,31,N);fx.text(b,x+14,y+16,title,17,W,False)
  controls(b,x+w-70,y+8)
bar=np.array(fx.bar)
bm=cv.inRange(cv.cvtColor(bar,cv.COLOR_RGB2HSV),(15,80,126),(33,255,255))>0
bar[bm]=np.uint8(np.clip(bar[bm,0:1].astype('f')*[.53,.81,.78],0,255))
bar=I.fromarray(bar)
def shell(b,f,n):
 b.paste(bar,(0,674));box(b,145,681,210,28,W);tx(b,250,695,'[ '+n+' ]',18)
 box(b,1039,682,207,28,N);tx(b,1143,696,f'12.14 23:58:{f//30-60:02}',24,W)
 dot(b,1017,695,6,N,G);dot(b,1017,695,2,G)
 tx(b,1112,18,f'00:01:{f//30-60:02}.{f%30:02}   //   F{f}',16,S)
def dialface(b,x,y,r,t,lab='',gold=True):
 for dr,c in [(0,N),(2,A),(5,H),(7,A),(10,N),(12,W),(14,'#ece3d0')]:dot(b,x,y,r-dr,c)
 for i in range(61):
  a=148+4.4*i;ln(b,[polar(x,y,r-16,a),polar(x,y,r-(27 if i%5==0 else 20),a)],U if i>=48 else N,2 if i%5==0 else 1)
 for i in range(0,61,10):
  if r>=92:tx(b,*polar(x,y,r-40,148+4.4*i),i,14)
 for j in range(8):
  dr=r-11+j;ID.Draw(b).arc((x-dr,y-dr,x+dr,y+dr),200,245,H if j<4 else W)
 a=148+t*264
 poly(b,[polar(x,y,r-17,a),polar(x,y,5,a+90),polar(x,y,16,a+180),polar(x,y,5,a-90)],U,N)
 dot(b,x,y,9,G,N,2);fx.rivet(b,x,y)
 if lab:tx(b,x,y+r*.47,lab,16)
def arrow(b,x,y,a=0,size=1,wag=0):
 pts=[(0,0),(-18,36),(-6,31),(-6+wag,54),(6+wag,54),(6,31),(18,36)]
 def draw(d,s):
  u=radians(a);p=[(round((68+size*(i*cos(u)-j*sin(u)))*s),round((68+size*(i*sin(u)+j*cos(u)))*s)) for i,j in pts]
  d.polygon([(i+3*s,j+3*s) for i,j in p],(25,21,40,90));d.polygon(p,'#fffefa');d.line(p+[p[0]],N,3*s,joint='curve')
 fx.aa(b,round(x)-68,round(y)-68,136,136,draw)
# Frame estimates on decoded music. Each group owns a new typographic strike.
cues=[
([2494,2526,2535,2539],2549,'cat','短 If 后空拍，第二组连读，cat 元音后收气'),
([2576,2582,2594],2611,'little / kitten','弱 A 接双音节，kit 起音与鼓叠'),
([2629,2637,2645,2655],2680,'blue / point 2668','must 齿音混伴奏，point 高次谐波上扬'),
([2697,2734,2740],2754,'Meow / ing 2727 / lot','Meow 分两拍，ing 连 a，尾 t 混鼓'),
([2783,2803,2809],2821,'Hiss / ing 2794 / lot','气声先于有调谐波，lot 后有伴奏尾'),
([2836,2843,2849,2875],2889,'never / purr','弱 But 接 you，never 分两音，purr 尾混响'),
([2907,2940,2948,2952],2966,'steak','If 孤立，长休止后连读，s 较元音早'),
([2992,2998,3011,3043,3058,3070,3100],3116,'mignon / covered / mushroom / sauce','后半跨回放，sauce 擦音和下一句相接，按导演单跨镜淡收，3116 保留末字余墨'),
([3117,3149,3157,3162],3186,'Browned / outside 3174','首词听感近 burnt，按锁定文案，尾 d 不清'),
([3206,3222,3257],3282,'rare / side 3270','Medium 三音连读，inside 尾部混鼓声，下一句弱起邻近段尾')]
lyrics=[x for x in M['lyrics'] if x['shot'].startswith('III-')]
def lineat(f):return next((i for i,(a,end,*_) in enumerate(cues) if a[0]<=f<=(end if i==7 else end+3)),None)

def cachepanel(b,f):
 w=round(380*prog(f,2556,2576))
 if w<2:return
 p=paper(380,500);fx.mesh(p,4,4,372,492)
 box(p,0,0,380,500,None,N,2);box(p,0,0,380,38,N)
 controls(p,309,10);tx(p,159,19,'VOICE_CACHE // '+('REPLAY' if f>=2679 else 'LOCKED'),19,W)
 for j,t in enumerate(['MEOW','HISS','PURR']):
  y=92+j*118;box(p,30,y-21,320,98,W,N);rail(p,33,y+57,314,17,False)
  tx(p,113,y,'CH_0'+str(j+1)+'  /  '+t,17)
  for i in range(45):
   h=round(4+15*abs(sin(i*.31+j)*cos(i*.09)))
   ln(p,[51+i*5,y+32-h,51+i*5,y+32+h],U if f>=2679 and not j else S,3)
  dot(p,309,y+24,22,N);dot(p,309,y+24,16,G if f>=2679 and not j else T);fx.rivet(p,309,y+24)
 q=prog(f,2678,2687)
 box(p,25,424,330,52,N)
 if q:tx(p,190,450,'PERSONA: ALIVE [CACHED]',22,H)
 x=round(27+324*q-4*prog(f,2674,2678));put(p,fx.steel(326,46),x,427)
 if q<.35:tx(p,x+163,450,'III   //   LOCK   //   III',18)
 if f<2679:p=I.blend(p,I.new('RGB',p.size,'#b7b1ac'),.38)
 fx.drop(b,800,90,w,500);put(b,p.crop((0,0,w,500)),800,90)
def catcard(b,f):
 u=prog(f,2552,2564);x=round(280-160*u);y=round(286-196*u);w=round(720-60*u);h=round(320+180*u)
 cachepanel(b,f)
 if f<2565:
  a=seq(tick(f,2512),2512,0,2522,-18,2527,-18,2536,22,2540,0)
  for side in ([-1,1] if u<.5 else []):
   xx=round((640+side*140)*(1-u)+(292+side*75)*u)
   yy=round(259-85*prog(tick(f,2495),2495,2507)+3*(2501<=f<=2502))
   yy=round(yy*(1-u)+(127 if side>0 else 211)*u)
   def ear(d,s):
    p=[(xx+sin(radians(a))*90*(1-u),yy),(xx-48,yy+128),(xx+63,yy+128)]
    p=[((v-xx+120)*s,(k-yy+6)*s) for v,k in p]
    d.polygon(p,N,W,3*s)
    for i in range(3):d.line((p[0][0],(33+10*i)*s,(113+12*i)*s,111*s),W,2*s)
   fx.aa(b,xx-120,yy-6,240,140,ear)
  panel(b,x,y,w,h)
  # Slide upper shutter away with the pinion; ears reappear inside the plate.
  sh=round(u*245)
  z=paper(720,320);fx.lace(z,5,5,710,310);fx.mesh(z,12,12,696,296)
  box(z,14,14,692,44,N);tx(z,176,35,'ATTRIBUTE_CARD // CAT',21,W)
  box(z,330,20,60,30,G if f>=2550 else W);tx(z,360,35,'++' if f<2550 else '--',22)
  tx(z,584,36,'FORM_FILTER  [ CAT ]',16,H)
  dialface(z,141,180,106,(a+28)/60,'18')
  tx(z,396,99,'SPECIES: FELIS_CATUS',20)
  for k,s in enumerate(['PINNA   L / R','RESPONSE  03f','VOICE   [ - ]']):
   tx(z,365,155+k*45,s,17);rail(z,468,147+k*45,206,17,k==0)
   box(z,561+2*a,142+k*45,8,26,U if k==0 else S)
  rail(z,269,279,401)
  put(b,z.resize((w-4,h-4-sh),L),x+2,y+2+sh)
  if sh:
   cat=catpic(2565);put(b,cat.crop((0,0,656,sh)),x+2,y+2)
  if f>=2558:put(b,art('sleeve').crop((1225,454,1435,469)),x+w-212,y+h-17)
  xx=seq(f,2487,640,2508,640,2520,480,2524,480,2536,800,2537,640,2552,640,2564,830)
  yy=seq(f,2487,260,2508,126,2537,126,2552,320,2564,340)
  fx.cursor(b,xx,yy)
  return
 bottom=round(590-140*prog(tick(f,2603),2603,2623))
 panel(b,120,90,660,bottom-90)
 cat=catpic(f)
 put(b,cat.crop((0,0,656,bottom-94)),122,92)
 rail(b,120,bottom,660,21,False)
 for k in [133,765]:fx.rivet(b,k,bottom+10,6)
 if f<2605:tx(b,306,562,'SCALE: 1:1 // PALM_SIZE',18)
 for k in range(90,bottom,10):ln(b,[116,k,101 if k%50==0 else 110,k],S)
 if f<2624:fx.cursor(b,830,340+round(4*sin(pi*prog(f,2584,2591))))
 else:
  u=prog(f,2636,2643);v=prog(f,2654,2666);h=prog(f,2674,2692)
  xx=round(830-473*u-28*v+340*h+64*sin(v*pi));yy=round(340-31*u+130*v+3*(2666<=f<=2669)-127*h)
  if f==2666:
   print('pick',b.getpixel((xx,yy)));assert b.getpixel((xx,yy))==(155,81,224)
  if f<2679:
   ln(b,[xx-8,yy,xx+8,yy],N);ln(b,[xx,yy-8,xx,yy+8],N)
   ln(b,[xx+3,yy-3,xx+45,yy-45],N,10);ln(b,[xx+4,yy-4,xx+33,yy-33],W,5)
   a=xx+106;c=yy-53
   m=I.new('L',(86,86));dot(m,43,43,42,255)
   z=b.crop((xx-4,yy-4,xx+4,yy+4)).resize((86,86),I.Resampling.NEAREST)
   if f>=2666:box(z,0,0,86,86,V)
   b.paste(z,(a-43,c-43),m);dot(b,a,c,45,None,N,4);dot(b,a,c,42,None,G,2);ID.Draw(b).arc((a-37,c-37,a+37,c+37),205,275,W,3)
   if f>=2666:
    w=round(436*prog(f,2665,2669)*(1-prog(f,2675,2679)))
    z=paper(436,40);box(z,0,0,436,40,N);tx(z,218,20,'#9B51E0 // BLUEPOINT_SHIFT',22,H)
    put(b,z.crop((0,0,w,40)),234,499)
  else:fx.cursor(b,xx,yy)
def catpic(f):
 z=paper(656,496);fx.riso_halftone(z,(0,0,656,496),7)
 n='hold' if f<2626 else 'blue' if f<2630 else 'violet'
 s=360/460;dy=seq(f,2576,0,2586,-3,2596,0);paw=seq(f,2583,0,2585,-3,2587,2,2590,0,2665,0,2666,3,2669,3,2672,0)
 a=art(n);Y,X=np.mgrid[0:496,0:656].astype('f');X=887.5+(X-328)/s;Y=(Y+2)/s
 t=prog(f,2642,2648)*(1-prog(f,2660,2670))
 q=np.exp(-((X-754)/96)**2-((Y-270)/78)**2)*t
 X+=q*16;Y+=q*10
 Y-=(dy*np.exp(-((X-933)/174)**2-((Y-219)/160)**2)+paw*np.exp(-((X-728)/43)**4-((Y-439)/68)**4))/s
 p=I.fromarray(cv.remap(np.asarray(a),X,Y,cv.INTER_LINEAR))
 if f<2623:put(z,palms(False),0,0)
 put(z,p,0,0)
 if f<2623:put(z,palms(True),0,0)
 return z


def pipe(b,p,w=12):
 for j,c in [(0,N),(3,'#7e4c4a'),(6,'#d38a73'),(9,'#fbd3bf')]:
  ln(b,p,c,max(1,w-j))
def mouth(b,x,y,f):
 dot(b,x,y,48,N);dot(b,x,y,45,G);dot(b,x,y,42,W)
 m=(f//3)%3+1
 p=[(-30,20),(-27,-7),(-31,-28),(-15,-21),(-2,-23),(10,-32),(15,-16),(26,-2),(20,0),(29,9),(22,11),(25,14),(16,14),(22,14+m*2),(17,26),(5,26),(2,35),(-17,32),(-23,25)]
 poly(b,[(x+i,y+j) for i,j in p],N)
 ID.Draw(b).arc((x-14,y-39,x+3,y-15),144,338,N,3)
 for i in range(3):ln(b,[x-17+i*6,y-14,x-23+i*6,y+13],V,2)
def bellows(b,f):
 u=prog(f,2692,2697);v=prog(f,2697,2701)
 a=int(97-19*u+34*v+sin(tick(f)*.41)*(9 if f<2713 else 3))
 x=358;y=327
 pipe(b,[(199,413),(199,219),(379,219),(379,421),(496,421)],17)
 for i in range(9):
  r=a-6*i
  dot(b,x,y,r,[N,A,'#da9179',B,W][i%5],N,2)
 for i in range(60):
  ang=i*6;ln(b,[polar(x,y,a-44,ang+4),polar(x,y,a-3,ang)],N if i%2 else W,1)
 dialface(b,x,y,60,.22+.68*v,'AIR')
 for i in range(8):fx.rivet(b,*polar(x,y,a-12,i*45))
 pipe(b,[(x+a-8,y),(508,y)],23)
 for i in range(14):
  k=i/13;ln(b,[(483,314+26*k),(520,309+36*k),(554,286+82*k),(584,252+150*k)],['#67323a','#a95942','#c57459','#e89c7b','#ffdcc0','#c5765c','#b05d4a'][i//2],5)
 oval(b,584,327,25,79,N,'#d78569',6);oval(b,584,327,18,64,B,W)
 for i in range(6):
  if f>=2698:
   p=(f-2698-i*3)%21/21
   dot(b,590+67*p,327+14*sin(i*3+p*5),int(9-6*p),V,N)
def meow(b,f):
 panel(b,160,90,900,500,'VOICE_CACHE   //   CH_01   [ MEOW ]')
 fx.mesh(b,166,127,888,350)
 rail(b,175,462,870,20)
 bellows(b,f)
 mouth(b,699,184,f)
 box(b,765,149,272,66,N)
 tx(b,900,167,'PERSONA: ALIVE [CACHED]',17,H)
 for i in range(28):box(b,779+i*9,185,6,17,G if i<env[min(157,max(0,(f-2693)*2))]*28 else B)
 box(b,650,249,388,156,N,S,3)
 for i in range(15):ln(b,[672+i*24,258,672+i*24,395],B)
 for i in range(5):ln(b,[661,267+i*30,1027,267+i*30],B)
 p=prog(f,2697,2702);idx=round(157*prog(f,2693,2776))
 for i,r in enumerate(env):
  h=round(r*(4+p*(46+19*cos((i-idx)*.07))))
  ln(b,[685+i*2,327-h,685+i*2,327+h],H if i<=idx else '#966cc3',2)
 ln(b,[685+idx*2,254,685+idx*2,399],G,2)
 tx(b,845,433,'MIX   /   01:29.76  -  01:32.58')
 box(b,184,495,852,70,N);box(b,207,506,804,48,W)
 msg='> "STOP. THAT IS A 10/10 MOVE."'
 if f>=2713:
  n=seq(f,2713,8,2718,8,2719,13,2722,16,2725,18,2730,24,2738,len(msg))
  fx.text(b,242,529,msg[:n],32,U if 2742<=f<=2745 else N,False)
  if f<2739:box(b,246+round(n*19.2),514,5,32,V)
 fx.cursor(b,190,158+round(sin(f*.5)*3))
 for i in range(5):pipe(b,[(1060,204+i*54),(1129,204+i*54)],15)
 rail(b,1106,180,61,275,False);fx.cue(b,(1061,148,1191,470),.42)
def hiss(b,f):
 panel(b,160,60,1008,270,'VOICE_CACHE   //   CH_02   [ HISS ]')
 fx.mesh(b,172,99,980,219)
 u=prog(f,2776,2785)
 for i in range(5):pipe(b,[(184,128+i*32),(246,128+i*32),(272,146+i*32)],14)
 dialface(b,297,211,104,.23+.73*u,'PSI')
 box(b,415,121,581,151,N);rail(b,408,99,594);rail(b,408,276,594)
 tx(b,706,306,'STOP TYPING WITH YOUR HOOVES!',21,'#a19892')
 for j in [-1,1]:
  for i in range(24):
   x=420+i*24;y=196+j*(74-22*u)
   poly(b,[(x,y),(x+12,y-j*19),(x+24,y),(x+24,196+j*74),(x,196+j*74)],'#af7b73',N)
 ln(b,[(428+i*11,196+(-1)**i*(14+19*u)*(.75+.25*sin(i+f))) for i in range(51)],H,3)
 if f<2802:mouth(b,1080,200,f)
 else:dot(b,1080,200,45,None,T,2);fx.rivet(b,1080,200,10)
 if 2777<=f<=2804:
  z=I.new('RGBA',(392,90));p=[(0,19),(27,1),(376,1)]+[(390-i%2*11,3+6*i) for i in range(15)]+[(377,89),(27,89),(0,71)]
  poly(z,p,'#eab799',N,3);dot(z,30,44,12,N,W,3)
  tx(z,211,33,'FOREST_PUPPY',34);tx(z,211,67,'BOUND, FOREST PUPPY, BOUND!',21,A)
  t=prog(f,2785,2804);z=z.rotate(-4+24*t+320*t**5,expand=True,resample=I.Resampling.BICUBIC)
  x=711+855*t;y=196-193*t-63*sin(pi*t)
  if f<2784:z=z.crop((0,0,max(1,int(z.width*prog(f,2776,2784))),z.height))
  put(b,z,x-z.width/2,y-z.height/2)

def resonator(b,f):
 p=(.98+.018*sin(4*f)) if f<2835 else 0
 panel(b,480,82,718,453,'VOICE_CACHE  //  CH_03   [ PURR ]')
 fx.mesh(b,485,118,706,410)
 for j in range(10):
  x=508+j*69
  pipe(b,[(x,447),(x,175+j%3*9),(x+20,147),(x+49,147),(x+60,175),(x+60,410)],15)
  for y in (177,388,427):put(b,fx.steel(24,12),x-12,y)
 for x in (592,1085):
  for r,c in [(76,N),(72,'#c48266'),(65,B),(60,'#9ec9c0')]:ID.Draw(b).rounded_rectangle((x-r,295-r,x+r,330+r),r,fill=c)
  for k in range(12):
   put(b,silver(86,7),x-43,244+k*12)
  box(b,x-44,320-55*p,88,36,A,N,3);rail(b,x-62,386,124)
  ID.Draw(b).arc((x-55,236,x+55,367),174,258,W,5)
 dialface(b,841,296,155,p,'READY' if f<2835 else '0')
 for x in (697,989):dialface(b,x,183,65,p,'RPM')
 box(b,625,455,429,52,N);put(b,silver(420,44),630,459);tx(b,840,481,'PURR_RESONATOR',28)
 for x in (648,1030):fx.rivet(b,x,481)
def machine(b,f):
 if f<=2776:
  p=prog(f,2758,2776)
  z=b.copy() if f>=2693 else desk.copy();meow(z,f)
  if p==0:
   if f>=2693:b.paste(z)
   else:
    v=prog(f,2684,2693);x=round(1180-1020*v)
    put(b,z.crop((160,90,160+round(1010*v),597)),x,90)
  else:
   z=z.crop((141,72,1177,607)).resize((1036,round(535-232*p)),L)
   put(b,z,141,72-30*p)
   h=desk.copy();hiss(h,2776)
   x=round(1177-1036*p);put(b,h.crop((x,42,1177,345)),x,42);rail(b,x,68,22,round(510-246*p),False)
  return
 acoustic(b,f)
flight=I.open(D/'flight.png').convert('RGBA')
def cap(b,x,y,s=1,a=0):
 q=flight.resize((round(64*s),)*2,L).rotate(a,resample=I.Resampling.BICUBIC,expand=True)
 put(b,q,x-q.width/2,y-q.height/2)
def fillet(b,x,y,r,h,phase,cut=0):
 # Copper overprint in an irregular contour, split on the knife axis
 w=2*r+16;z=I.new('RGBA',(w,h*2+67));cx=r+8;cy=h+8
 def ring(t,y0):
  return [(cx+t*r*cos(a)*(.91+.055*sin(3*a)),cy+y0+t*h*sin(a)*(.92+.06*cos(5*a))) for a in np.arange(0,tau,.024)]
 for dy,c in [(37,N),(31,'#593944'),(22,A),(17,N),(9,'#764237'),(0,N)]:poly(z,ring(1,dy),c,N,2)
 mask=I.new('L',z.size);poly(mask,ring(.95,0),255)
 fill=I.new('RGB',z.size,'#985555')
 roast(fill,h,phase)
 z.paste(fill,(0,0),mask)
 for t,c in [(.965,'#d38168'),(.93,'#5a3034'),(.86,'#e39a80')]:ln(z,ring(t,0),c,3)
 if phase>=2:
  for i in range(3):ln(z,ring(.94-.027*i,0),N,4)
 for k in (0,1):put(b,z.crop((k*cx,0,cx+k*cx,z.height)),x+(k-1)*cx+(k*2-1)*cut,y-cy)
def pan(b,f):
 u=prog(f,2902,2910);q=prog(f,2974,2997)
 x=round(640+264*q);y=round(570-120*u+85*q);r=round(420-127*q);h=round(103*u-38*q)
 if u>0:cook(b,f,x,y,r,h,u,q)
 else:ln(b,[220,570,1060,570],N,12);ln(b,[220,567,1060,567],S,2)
 if 2903<=f<2997:
  l=round(304*prog(f,2902,2912)*(1-prog(f,2983,2997)))
  if l>0:
   z=paper(304,130);fx.mesh(z,2,2,300,126);box(z,0,0,304,130,None,N,2);box(z,2,2,300,34,N)
   tx(z,152,19,'FORM_CARD // STEAK',20,W);rail(z,18,90,268,21)
   for k in range(33):box(z,20+k*8,76-18*abs(sin(k*.45+tick(f)*.22)),5,9+18*abs(sin(k*.45+tick(f)*.22)),U)
   put(b,z.crop((0,0,l,130)),1230-l,71)
 if f<2985:
  a=seq(f,2899,340,2914,166,2944,156,2960,273,2984,426);c=seq(f,2899,455,2915,386,2944,343,2960,269,2984,262)
  arrow(b,a,c,seq(f,2899,0,2932,95,2960,140,2984,0))

 else:
  dash(b,348,260,492,260);dash(b,420,194,420,338)
  arrow(b,seq(f,3009,426,3014,420),seq(f,3009,262,3014,260),seq(f,3002,0,3005,8,3009,0))
  if f>=3039:
   p=prog(f,3038,3054)
   put(b,art('spoon'),452+525*(1-p),-2+52*(1-p))
@lru_cache(1)
def darkroom():
 y,x=np.ogrid[:720,:1280]
 sh=np.clip(((x-803)/860)**2+((y-329)/534)**2,0,1)
 a=np.clip(np.asarray(old,dtype='f')+(4-26*sh)[:,:,None],0,255)
 z=I.fromarray(np.uint8(a))
 for i in [9,1256]:
  for j in range(18,700,29):ID.Draw(z).rounded_rectangle((i,j,i+12,j+16),3,fill='#aaa6a3')
 return z
def tilt(z,f):
 if f<3102:return z
 y,x=np.mgrid[:724,:724].astype('f')
 a=np.deg2rad(min(f-3101,3)*1.52)*np.clip((463-y)/124,0,1)
 a*=np.clip((y-2)/55,0,1)*np.clip((x-9)/147,0,1)*np.clip((713-x)/150,0,1)
 X=360+(x-360)*np.cos(a)-(y-345)*np.sin(a);Y=345+(x-360)*np.sin(a)+(y-345)*np.cos(a)
 return I.fromarray(cv.remap(np.asarray(z),X.astype('f'),Y.astype('f'),cv.INTER_CUBIC))
def playback(f):
 if f>=3111:return old.copy()
 b=darkroom().copy()
 film(b,f)
 if f<=3108:
  put(b,art('d'+str(f)).resize((1280,720),L),0,0)
  k=1+sum(f>=j for j in [3065,3067,3071,3077,3079,3083,3092,3097])
  z=tilt(art('k'+str(k)),f)
  if f<=3058 or f>=3105:
   i=f-3055 if f<=3058 else f-3101
   s=[16,16,8,8,10,10,16,16][i];n=ceil(724/s)
   y,x=np.mgrid[:724,:724];q=np.random.default_rng(3).random((n,n))[y//s,x//s]
   a=np.asarray(z.resize((n,n),I.Resampling.BOX).resize((n*s,n*s),I.Resampling.NEAREST).crop((0,0,724,724))).copy()
   a[:,:,3]*=(q<[.35,.6,.8,.97,.79,.58,.37,.15][i])&(y%s!=0)&(x%s!=0)
   z=I.fromarray(a)
  put(b,z,452,-2)
  if 3092<=f<=3096:
   toss(b,f)
 if f>=3105:
  star=tilt(art('star'),f)
  if f>=3109:
   x,y,u,v=star.getbbox();cx=(x+u)//2+452;cy=(y+v)//2-2
   for r in [61,69]:dot(b,cx,cy,r,None,'#ac86cd',2)
   for a in range(0,360,45):
    ln(b,[polar(cx,cy,55,a),polar(cx,cy,95 if a%90==0 else 74,a)],U)
    if a%90==0:poly(b,[polar(cx,cy,71,a),polar(cx,cy,82,a-2),polar(cx,cy,103,a),polar(cx,cy,82,a+2)],'#ae90ce')
  put(b,star,452,-2)
 return b
def sear(b,f):
 z=b.copy();panel(z,574,121,658,473,'SEAR_MONITOR   //   EXTERIOR')
 fx.mesh(z,582,160,642,360)
 rail(z,589,166,624)
 for i in range(2):
  for j in range(23):
   y=203+j*12;x=596+i*614
   ln(z,[x,y,x+(1-2*i)*(15 if j%4 else 31),y],S,2)
 t=1 if f>=3178 else prog(tick(f,3129),3129,3177)
 cut=seq(f,3190,0,3196,14,3199,50)
 fillet(z,902,331,241,132,sum(f>=i for i in (3132,3150,3167)),cut)
 for i in range(3):
  if f>=3132+17*i:steam(z,774+122*i,228,tick(f),46)
 box(z,604,503,598,67,N)
 box(z,621,544,555,9,B);box(z,621,544,1+555*t,9,G)
 put(z,fx.steel(25,22),609+555*t,538)
 tx(z,901,521,('EXTERIOR: BROWNED' if t==1 else 'EXTERIOR  /  SEAR')+f'    {t:04.0%}',20,W)
 dot(z,1170,521,7,G if t==1 else B)
 if f>=3179:
  dash(z,902,184,902,481,N)
  y=seq(f,3179,220,3182,181,3190,480,3198,161)
  poly(z,[(895,162),(924,162),(924,y-40),(900,y)],N)
  for yy in range(177,y-50,7):ln(z,[911,yy,922,yy],W)
  ln(z,[895,163,900,y],S,3)
 q=prog(f,3128,3137)
 b.paste(I.blend(b,z,.14+.86*q))
 y=seq(f,3116,260,3118,264,3120,260)
 a=seq(f,3124,0,3125,-4,3127,4,3128,0)
 arrow(b,420,y,a)
 u=min(1,(f-3113)/3)
 cap(b,420+763*(1-u)+a, y-32-212*(1-u*u),1.18,135*(1-u)-a)
def chip(b,x,y,f):
 box(b,x-24,y-24,48,48,N);box(b,x-21,y-21,42,42,'#d895ad',A,4)
 for i in range(4):ln(b,[x-14,y-14+i*8,x+14,y-7+i*8],U,2)
 ln(b,[(x,y+3),polar(x,y+3,33,-80+(f-3253)*1.45)],N,4);dot(b,x,y+3,4,W,N)
def core(b,f):
 t=prog(f,3199,3216);end=prog(f,3278,3289);tray=prog(f,3252,3259)*(1-end)
 x=542-round(82*end);y=362
 if tray:
  xx=round(1280-260*tray);panel(b,xx,117,230,485);box(b,xx+2,119,226,41,N);tx(b,xx+115,139,'HISTORY_CLIPBOARD',21,W)
  for i in range(3):
   box(b,xx+32,177+130*i,166,108,'#ddd8d0',S,2);fx.mesh(b,xx+36,181+130*i,158,100)
   tx(b,xx+55,195+130*i,'0'+str(i+1),16,S)
  rail(b,xx+14,562,202)
  if f>=3274:box(b,xx+36,181,158,100,None,U,4);dot(b,xx+172,201,6,U)
 z=paper(940,500);fx.mesh(z,0,0,940,500)
 mask=I.new('L',z.size)
 def contour(k):return [(470+460*k*cos(a)*(.99+.022*sin(5*a)),250+232*k*sin(a)*(.96+.056*cos(6*a))) for a in np.arange(0,tau,.009)]
 poly(mask,contour(1),255)
 for i in range(21):
  p=contour(1-.012*i)
  ln(z,p+[p[0]],([N,'#673440',A,N,'#c97a6b',N][i%6] if i<7 else '#ae7878' if i%4==0 else T),9 if i<7 else 1)
 for side in [-1,1]:
  X=470+side*303
  for j in range(8):
   xx=X-side*j*12
   pipe(z,[(X+side*57,175+j*19),(xx,175+j*19),(xx,105+j*34),(470,105+j*34)],10)
  for j in range(2):
   dialface(z,X,191+125*j,59,t*(.5+.16*j),'')
  for j in range(20):
   xx=X+side*85
   box(z,xx-14,156+j*10,28,7,U if j>19-18*t else S)
   ln(z,[xx+side*16,159+j*10,xx+side*(28 if j%5==0 else 38),159+j*10],N)
 dot(z,470,248,206,N);dot(z,470,248,201,'#c39492');dot(z,470,248,195,B)
 dialface(z,470,243,188,min(1,max(0,(f-3217)/25))*.672+max(0,f-3242)*.00074,'')
 for j in range(15):
  a=273+j*4;ln(z,[polar(470,243,157,a),polar(470,243,168,a)],'#437969' if j<13 else A,4)
 box(z,310,311,320,48,N);tx(z,470,334,'CORE: MEDIUM_RARE' if f>=3242 else 'CORE: SAMPLING',25,H)
 rail(z,349,373,242,14)
 if f<=3216:ln(z,[0,500*t,940,500*t],V,3)
 if f>=3253:box(z,446,219,48,48,N,W,2)
 w=max(2,round(940*t*(1-end)));cx=x+round(360*(1-t))
 if f<3216:
  # Matched halves continue opening around the interior core.
  a=b.copy()
  fillet(a,cx,331,241,132,3,round(48+575*t))
  cap(a,420,228,1.18)
  b.paste(I.blend(a,b,t))
 if w>=4:b.paste(z.resize((w,500),L),(cx-w//2,112),mask.resize((w,500),L))
 if 3200<=f<3253:arrow(b,seq(f,3200,420,3219,251,3247,542),seq(f,3200,260,3219,495,3247,355),-18)
 elif f>=3253:
  u=prog(f,3254,3274);xx=round(542+593*u+260*end);yy=round(355-126*u-119*sin(u*pi))
  chip(b,xx,yy,f)
  pull=prog(f,3278,3291)
  arrow(b,round((xx-8)*(1-pull)+980*pull-168*sin(pull*pi)),round((yy+6)*(1-pull)+180*pull-60*sin(pull*pi)),-21)
 if f>=3284:
  ln(b,[x,129,x,540],N,3)
  u=prog(f,3284,3291)
  ln(b,[(x,540),(x-3,540-28*u),(x+2,540-61*u)],'#245643',4)
  for s in (-1,1):
   poly(b,[(x+1,540-41*u),(x+s*24*u,540-43*u),(x+s*35*u,540-67*u),(x+s*10*u,540-60*u)],'#438975',N)
def controls(b,x,y):
 for i in range(3):
  k=x+21*i;put(b,silver(17,16),k,y)
  if i==0:ln(b,[k+4,y+11,k+12,y+11],N,2)
  if i==1:box(b,k+4,y+4,9,8,None,N)
  if i==2:ln(b,[k+4,y+4,k+12,y+12]);ln(b,[k+12,y+4,k+4,y+12])
@lru_cache(2)
def palms(front):
 # Coordinates local to inspection window. Each cubic is sampled before 3x AA.
 z=I.new('RGBA',(656,496))
 def draw(d,s):
  def pen(path,fill=None,ink='#212843',w=1.9):
   p=[path[0]]
   for seg in path[1:]:
    if len(seg)==2:p.append(seg);continue
    x,y=p[-1];a,b,c,e,g,h=seg
    for j in range(1,19):
     t=j/18;u=1-t
     p.append((u**3*x+3*t*u*u*a+3*t*t*u*c+t**3*g,u**3*y+3*t*u*u*b+3*t*t*u*e+t**3*h))
   p=[(round(x*s),round(y*s)) for x,y in p]
   if fill:d.polygon(p,fill)
   d.line(p,ink,max(1,round(w*s)),joint='curve')
  skin='#ffecda';shade='#c69895'
  if not front:
   pen([(656,370),(552,379),(479,377,471,344,410,349),(260,361),(184,362),(153,361,157,371,174,377),(246,402),(314,428,378,447,444,435),(539,414),(656,438)],skin)
   pen([(656,353),(521,365),(522,389,514,414,505,431),(656,463)],N)
   pen([(511,360),(560,351),(562,379,557,416,545,438),(494,431),(507,408,511,383,511,360)],'#c3b4d8')
   for i in range(6):pen([(518+i*6,366),(517+i*6,414-i%3*9)],None,U,.9)
   pen([(0,418),(96,397),(145,361,181,350,214,364),(270,388),(352,398),(298,436),(164,439),(97,465),(0,493)],skin)
   pen([(0,394),(100,387),(128,411,139,442,140,464),(0,515)],N)
   pen([(81,386),(114,378),(139,402,155,444,154,462),(120,477),(118,444,107,409,81,386)],'#d0bfdf')
   for i in range(5):pen([(92+i*5,391),(110+i*6,413,121+i*6,443,125+i*6,459)],None,U,1)
  else:
   # taper from the heel of the palm into parallel knuckles, no nail ovals
   pen([(491,408),(443,410,417,434,367,429),(326,423),(287,407),(257,382),(253,377,259,373,269,376),(302,394),(336,403),(375,407),(409,398,425,386,443,383),(454,382,449,395,439,401),(419,412)],skin)
   pen([(375,406),(333,397),(303,384),(285,368),(278,362,268,362,270,370),(300,394),(334,404),(374,409)],skin)
   pen([(360,414),(324,409),(290,395),(273,384,262,384,269,394),(287,410),(325,425),(365,430)],skin)
   pen([(369,421),(330,418),(309,411),(300,409,298,413,305,418),(329,430),(369,434),(399,431,415,425,434,420)],skin)
   pen([(130,412),(151,396,183,397,217,397),(249,390),(269,380),(279,374,285,380,277,386),(255,401),(218,411),(187,417)],skin)
   for i in range(7):pen([(469-i*6,412+i),(458-i*6,417+i)],None,shade,.85)
   for x,y in [(310,394),(313,406),(338,422),(242,397),(189,401),(405,416)]:pen([(x,y),(x+3,y+4)],None,shade,1)
 fx.aa(z,0,0,656,496,draw)
 return z
desk=fx.desk_chrome(False).copy()
box(desk,35,44,1210,32,B);controls(desk,1175,52)
for x in (42,1237):
 for y in range(92,607,8):ln(desk,[x,y,x+(1 if x<640 else -1)*(9 if y%40==12 else 4),y],S)
box(desk,30,631,206,36,'#d3cdc4')
tx(desk,131,640,'0x03C0 / 0x0090',14,B);tx(desk,131,657,'0x03F0 / 0x0B22',14,S)
def scope(b,x,y,w,h,label,f,p,tint=G):
 z=paper(w,h);fx.mesh(z,2,2,w-4,h-4);box(z,0,0,w,h,None,B,2);box(z,1,1,w-2,27,B)
 tx(z,w//2,14,label,15,W);box(z,8,34,w-16,h-63,'#263548')
 for j in range(12,w-11,10):ln(z,[j,37,j,h-33],'#425369')
 cy=h//2+3
 for j in range(-2,3):ln(z,[10,cy+j*(h-68)/5,w-11,cy+j*(h-68)/5],'#4e5c72')
 ln(z,[(j,cy-(h-70)*.42*sin(.078*j+f*.15)*(.24+.76*p)*cos(j*.042)) for j in range(12,w-11)],tint,2)
 k=round(12+(w-25)*p);ln(z,[k,35,k,h-30],W)
 rail(z,8,h-24,w-16,16);box(z,k-3,h-25,6,18,U)
 fx.drop(b,x,y,w,h);put(b,z,x,y)
def target(b,x,y,r,p,active):
 for dr in [0,6,22,38]:
  a=r-dr
  for j in range(4):ID.Draw(b).arc((x-a,y-a,x+a,y+a),j*90+5,j*90+85,B if dr==6 else '#a6a0a6',1)
 for i in range(96):
  a=i*3.75;ln(b,[polar(x,y,r-9,a),polar(x,y,r-(19 if i%8==0 else 13),a)],U if i<=96*p else S)
 for i in range(4):
  a=i*90;ln(b,[polar(x,y,r-32,a),polar(x,y,r+8,a)],B,2)
 dot(b,*polar(x,y,r-6,p*360),5,G if active else H,N,2)
def instruments(b,f):
 if 3055<=f<=3112:return
 t=2845 if 2845<=f<=2895 else f
 mod='FELIS_CATUS' if f<2693 else 'VOICE_CACHE' if f<2899 else 'STEAK_LAB'
 fx.text(b,40,17,'03 / '+mod,19,N,False)
 for i in range(34):box(b,270+i*8,12,4,10,U if i<=t%34 else '#acaaa6')
 fx.text(b,52,60,'PRINT-OS   /   '+mod+'   +   '+('SPECIMEN' if f<2693 else 'ACOUSTICS' if f<2899 else 'THERMAL'),17,W,False)
 tx(b,1080,60,'CH.03   //   30',15,G)
 if 2624<=f<=2692:box(b,36,44,1130,32,B);tx(b,97,60,'INK',18,W)
 if f<2565:
  a=seq(tick(f,2512),2512,0,2522,-18,2527,-18,2536,22,2540,0)
  q=prog(f,2488,2501)*(1-prog(f,2548,2561))
  if q:
   z=b.copy()
   for i,x in enumerate([65,1019]):
    scope(z,x,307,196,147,'PREAMP  /  '+('R' if i else 'L'),t,(a+18)/40)
    panel(z,x,467,196,122)
    tx(z,x+98,489,'PINNA_'+('R' if i else 'L')+f'  {a:+03}°',20,B)
    for j in range(2):
     rail(z,x+13,511+j*34,170,23)
     box(z,x+94+3*a,508+j*34,7,28,U if j else A)
    dash(z,x+98,302,x+98,250);dash(z,x+98,250,430 if not i else 850,250)
   k=round(230*q)
   for x in [280-k,1001]:
    rect=(x,230,x+k,604);b.paste(I.blend(b.crop(rect),z.crop(rect),.72),(x,230))
 elif f<2693:
  rail(b,68,107,19,462);rail(b,1199,107,19,462)
  for x in [78,1209]:
   for j in range(45):ln(b,[x-7,115+j*10,x+6,115+j*10],S)
   box(b,x-12,round(560-130*prog(f,2603,2623)),25,10,U)
  if f>=2604:
   y=round(590-140*prog(tick(f,2603),2603,2623))+30
   if y<586:
    fx.mesh(b,123,y,653,589-y)
    rail(b,131,578,638,10)
    if y<540:tx(b,441,557,'REGISTER   /   8 × 8     •     SPOT INK',17,B)
 elif f<2777:
  scope(b,56,175,92,265,'RMS',f,float(env[min(157,(f-2693)*2)]))
  for i in range(2):dialface(b,103,489+i*77,36,.4+.27*sin(.15*t+i))
 elif f<2832:
  scope(b,58,104,91,204,'PSI',f,prog(f,2777,2785),H)
 elif f<2899:
  if f<2898:
   scope(b,79,119,341,154,'03   /   RESPONSE',min(f,2835),int(f<2835),H)
   if f>=2835:box(b,87,153,325,91,'#263548');ln(b,[98,199,401,199],W,2)
   fx.cue(b,(64,105,436,290),.6)
 else:thermal(b,f)
def thermal(b,f):
 if f<3113:
  q=prog(f,2902,2914)
  if q:
   z=b.copy()
   p=min(1,.4+.6*prog(f,2910,2934))
   scope(z,65,94,285,132,'SEAR_TELEMETRY',tick(f),p)
   ln(z,[(82+j,183-43*(1-exp(-j/69))*p+2*sin(.15*j+.29*tick(f))) for j in range(250)],H,2)
   panel(z,925,211,304,107)
   tx(z,1077,238,f'{round(195*p)}°C  //  SEAR',23)
   for i in range(28):
    h=8+i;box(z,940+i*10,299-h,7,h,(A if i>18 else U) if i<28*p else T)
   if f>=2974:
    a=prog(f,2974,3002)
    target(z,420,260,107,a,f>=3014)
    dash(z,530,260,575,260);ln(z,[575,260,609,226,866,226],S)
    tx(z,739,205,'TARGET // X420 Y260',21,U)
    tx(z,740,247,'LOCKED' if f>=3014 else 'SOLVE  /  XY',18,B)
    fx.cue(z,(308,144,880,376),.58-.34*a)
   k=round(250*q);b.paste(z.crop((50,87,364,87+k)),(50,87));b.paste(z.crop((910,198,1243,198+k)),(910,198))
   if f>=2974:b.paste(z.crop((304,142,881,378)),(304,142))
 elif f<3200:
  target(b,420,260,106,prog(f,3113,3116),True)
  tx(b,420,398,'TARGET // X420 Y260',19,B)
  q=prog(f,3128,3140)
  if q:
   a=b.copy();scope(a,73,431,459,158,'SEAR_TELEMETRY    /    195°C',tick(f),prog(f,3129,3178))
   for j in range(3):
    y=162+j*63;box(a,68,y,201,51,W,B)
    tx(a,168,y+20,['01   /   SEAR','02   /   CRUST','03   /   SET'][j],17)
    box(a,76,y+36,round(1+182*prog(f,3129+17*j,3144+17*j)),7,[A,U,B][j])
   x=round(540-480*q);b.paste(a.crop((x,136,542,604)),(x,136))
 elif f<3253:
  scope(b,1021,154,205,226,'CORE_TEMP',tick(f),prog(f,3217,3242))
  scope(b,1021,398,205,163,'SEAR / 195°C',tick(f),1,H)
def w4(b,f):
 # Split ink and knockout at the two physical window headers.
 u=prog(f,2654,2657)*(1-prog(f,2670,2677))
 w=round(249+802*u);h=round(30+53*u);x=round(482-367*u);y=round(46-7*u)
 from PIL import ImageFont
 font=ImageFont.truetype('./inputs/Windows/Fonts/ariblk.ttf',180)
 m=I.new('L',(1600,260));ID.Draw(m).text((0,0),'BLUEPOINT',255,font)
 m=m.crop(m.getbbox()).resize((w,h),L)
 plate=I.new('RGB',(w,h),W if not u else N)
 if u:
  box(b,109,36,1064,48,W);box(b,x-6,y-3,w+12,h+6,W)
  for l,r in [(120,780),(800,1180)]:
   if y+h>90:
    box(b,l,90,r-l,y+h-89,N);box(plate,l-x,90-y,r-l,h,W)
  for j in range(9):
   k=j*w/9;poly(plate,[(k,h*.81),(k+w/9,h*.7),(k+w/9,h),(k,h)],V)
  b.paste('#4a7bd0',(x+2,y+2,x+2+w,y+2+h),m)
 b.paste(plate,(x,y),m)
 if 2668<=f<=2670:ln(b,[x+w*.52,y+h+3,x+w,y+h+3],U,3)
def singing(b,f):
 i=lineat(f)
 if i==None:return
 times,end,_,_=cues[i];words=lyrics[i]['text'].split()
 j=sum(t<=f for t in times)-1
 before=b.copy()
 if i==2 and j==3:w4(b,f)
 else:
  # Each physical carrier has its own feed, substrate and register marker.
  x,y,w,s=[(75,113,322,29),(53,170,344,30),(146,41,284,31),(600,82,345,31),(571,54,363,30),(82,276,360,28),(519,114,360,30),(380,93,503,30),(601,62,512,32),(351,71,408,30)][i]
  archive=i==7 and f>=3055
  if archive:
   x,y,w,s=47,687,539,27
   words=words[3:];times=times[3:];j-=3
  elif i==7 and j>=3:
   tx(b,638,115,'A fillet mignon',30,B)
   y=143;words=words[3:];times=times[3:];j-=3
  h=32 if archive else 47
  c=[W,'#d6dde1',W,N,U,W,'#e9dcd1','#ede4f5',B,'#cadbd9'][i]
  fg=W if i in (3,4,8) else N
  z=I.new('RGB',(w,h),c)
  if archive:
   z=I.blend(b.crop((x,y,x+w,y+h)),z,.78)
   ln(z,[0,0,w,0],U)
  else:
   box(z,0,0,w,h,None,B,2)
   if i in (1,6,8,9):put(z,silver(w-4,5),2,2)
   if i==0:
    a=seq(tick(f,2512),2512,0,2522,-18,2527,-18,2536,22,2540,0)
    ln(b,[x+w,y+23,432+a,y+23,458+a,174],U,2)
    for k in range(12):ln(z,[w-59+k*4,6,w-59+k*4,13+k%3],B)
    box(z,w-35+a,6,4,13,U)
   if i==1:
    for k in range(42):ln(z,[9+8*k,2,9+8*k,9+4*(k%5==0)],N)
    if j>=1:ln(z,[49,17,49,8,154,8,154,17],U,2)
   if i==3:
    for k in range(28):
     v=round(14*env[(f+k)%158]);ln(z,[262+k*2,23-v,262+k*2,23+v],G)
   if i==4:
    for k in range(11):poly(z,[(252+9*k,42),(257+9*k,32-6*sin(f+k)),(261+9*k,42)],H)
   if i==5:ln(z,[3,3,w-4,3],S,3)
   if i==6:
    for k in range(40):ln(z,[5+k*9,3,5+k*9,7+3*(k%5==0)],N)
    ln(b,[700,161,700,186,756,242],S)
   if i==7 and j<3:ln(b,[402,y+h,402,170,420,184],U)
   if i==8:
    for k in range(6):box(z,451+k*8,13,5,21,G if k<6*prog(f,3129,3178) else S)
   if i==9:
    for k in (10,w-10):fx.rivet(z,k,23)
    ln(b,[540,117,540,150],B,3)
  u=16 if i!=9 else 27
  for k,word in enumerate(words[:j+1]):
   length=round(fx.font(s).getlength(word));beat=times[k]
   for a,v in [('Meowing',2727),('Hissing',2794),('mushroom',3083),('outside',3174),('inside',3270),('Medium',3214)]:
    if word==a and f>=v:beat=v
   hot=k==j
   col=(H if fg==W else U) if hot else fg
   if word in ['cat','steak']:
    ID.Draw(z).rounded_rectangle((u-5,8,u+length+5,39),12,fill=U if i==0 else A);col=W
   fx.text(z,u,h//2+(3 if i==1 else 0)-(2 if hot and f-beat<3 and i!=5 and not archive else 0),word,s,col,False)
   if hot and i!=5:box(z,u,h-3,round(length*prog(f,beat-1,beat+4))+1,2,G if fg==W else U)
   u+=round(length+.6*s)
  if i==1:z=z.transpose(I.Transpose.ROTATE_90)
  put(b,z,x,y)
 if i==7 and f>=3113:b.paste(I.blend(b,before,[.12,.24,.39,.63][f-3113]))
 elif f>end:b.paste(I.blend(b,before,prog(f,end,end+5)))
@lru_cache(10)
def pawplate(s):
 a=art('paw').crop((690,316,800,455))
 # Extend the foreleg upstage and rotate the entire print around pad centre.
 z=I.new('RGBA',(420,540))
 poly(z,[(153,0),(254,0),(244,111),(176,155)],'#f6f3ee','#163777',3)
 z.alpha_composite(a,(164,109))
 z=z.rotate(46,center=(201,208),resample=I.Resampling.BICUBIC)
 return z.resize((588,round(756*s)),L)
def acoustic(b,f):
 if f<2832:
  hiss(b,f)
  if f>=2805:fx.cue(b,(145,50,1188,340),.35)
 back=b.copy()
 # Etched surface, pressure record and print contact plane
 box(b,61,519,1157,91,'#d5cfc4');fx.mesh(b,62,523,1154,84)
 ln(b,[60,520,1218,520],N,3);ln(b,[60,524,1218,524],W,2)
 for i in range(68,1217,12):ln(b,[i,526,i,532+7*(i%60==8)],S)
 rail(b,64,588,1152,20)
 q=prog(f,2806,2809)
 if f>=2805:
  oval(b,341,517,94,12,'#c1b6b0')
  for j in range(5):oval(b,342,515,round((50+q*20)-j*6),10-j,'#9d9294' if j<3 else S)
  if 2809<=f<=2814:
   for r in [92,101]:oval(b,340,515,r+(f-2809)*6,16+f-2809,None,U,2)
   tx(b,343,554,'MISS',24,U)
  if f>=2818:
   tx(b,250,564,'ALIGN // COMFY' if f>=2825 else 'ALIGN',21,U)
   for i in range(-4,5):ln(b,[340+i*8,575,340+i*8,584],S)
   k=340+(3-2*(f>=2826)-(f>=2828))*8
   poly(b,[(k,584),(k-6,573),(k+6,573)],U)
  tx(b,146,382,'PAD_LOAD',17,B)
  tx(b,145,414,['0.00','0.04','0.07','0.12','1.00','0.86'][min(f-2805,5)]+' N',21)
  for i in range(14):box(b,85+i*9,443,6,22,U if i<q*(14 if f==2809 else 10) else T)
 u=prog(f,2817,2825)
 d=3-2*(f>=2826)-(f>=2828)
 x=round(448-108*u+d);y=round(464+17*u)
 if f<2818:x=seq(f,2777,190,2794,411,2804,411,2808,451);y=seq(f,2777,178,2794,464)
 wag=(2 if f%2==0 else -2) if 2858<=f<=2863 or 2870<=f<=2875 else 0
 # Hotspot enters first. Only the free end deflects, in screen pixels.
 a=seq(f,2813,0,2814,10,2816,-10,2817,0,2825,-36)
 def cursor(drw,s):
  ang=radians(a)
  p=[((90+1.49*(i*cos(ang)-j*sin(ang))+(wag if j==54 else 0))*s,(90+1.49*(i*sin(ang)+j*cos(ang)))*s) for i,j in [(0,0),(-18,36),(-7,30),(-7,54),(7,54),(7,30),(18,36)]]
  drw.polygon([(x+4*s,y+3*s) for x,y in p],(24,23,43,85));drw.polygon(p,'#fffefa');drw.line(p+p[:1],N,3*s,joint='curve')
 fx.aa(b,x-90,y-90,180,180,cursor)
 if f>=2805:
  px=seq(f,2805,256,2806,244,2809,340);py=seq(f,2805,407,2806,389,2809,480)
  s=.86 if f==2809 else .95 if f==2810 else 1
  z=pawplate(s);top=py-round(291*s)
  put(b,z.crop((0,339-top,z.width,z.height)),px-281,339)
  # Tuck the cut edge inside the lip of the acoustic workbench
  rail(b,172,327,222,14,False)
  if wag:
   for r in [17,24]:
    for theta in [148,328]:ID.Draw(b).arc((385-r,524,385+r,558),theta,theta+64,'#9664c6',3)
 if 2829<=f<=2831:
  z=desk.copy();resonator(z,f)
  h=round(270*prog(f,2828,2831));put(b,z.crop((480,82,1198,535)).resize((520,270),L).crop((0,0,520,h)),660,620-h)
  ln(b,[(688+i*3,610+7*sin(i*.32+f)) for i in range(156)],V,2)
 if f<2832:return
 z=desk.copy();resonator(z,f)
 # The active drawing and the drafting plate share exactly the same coordinates.
 if f>=2836:
  roi=(480,82,1198,535)
  im=z.crop(roi)
  e=cv.Canny(np.asarray(im),65,140)
  yy,xx=np.indices(e.shape);e[(xx+yy)%13>7]=0
  draft=paper(718,453);draft.paste(B,(0,0,718,453),I.fromarray(e//3))
  for i in range(0,718,12):ln(draft,[i,2,i+6,2],S);ln(draft,[i,450,i+6,450],S)
  fx.cue(draft,(0,0,718,453),.25+.46*prog(f,2840,2845))
  box(draft,151,186,418,61,W,S)
  tx(draft,360,216,'PURR: 0.00 Hz [FALSE]',29,B)
  h=round(453*(min(f,2845)-2835)/10)
  z.paste(draft.crop((0,0,718,h)),(480,82))
  if h<453:ln(z,[480,82+h,1197,82+h],V,3)
 b.paste(z.crop((467,79,1210,544)),(467,79))
 if f>=2896:
  v=prog(f,2895,2898)
  back.paste(desk.crop((54,81,1227,620)),(54,81));b.paste(I.blend(b,back,v))
 if f<2835:ln(b,[(460+i*3,562+int(13*sin(i*.48+f))) for i in range(201)],V,3)
 else:
  p=prog(f,2895,2898);ln(b,[round(460-240*p),562+8*p,1060,562+8*p],N,round(2+10*p))
  if p:ln(b,[220,559+8*p,1060,559+8*p],S,2)
 if 2850<=f<=2895:
  box(b,0,636,1280,27,W);tx(b,640,649,'PRIOR // purr: TRUE (unfulfilled)',24,N)
def roast(fill,h,phase):
 w=fill.width
 for i in range(-2*h,w+2*h,5):
  ln(fill,[i,0,i+h,2*h+16],'#733b44',1)
  ln(fill,[i,0,i-h,2*h+16],'#ba7769',1)
 for i in range(-2*h,w+2*h,43):
  for j in range(4):
   ln(fill,[i+j*3,0,i+h+j*3,2*h+16],N if phase>=2 else '#69333c',2)
   if phase>=1:ln(fill,[i+j*2,0,i-h+j*2,2*h+16],N if phase>=3 else '#6c3841',2)
 rng=np.random.default_rng(49)
 for i,j,r in rng.integers([0,0,1],[w,2*h+16,4],size=(520,3)):
  dot(fill,int(i),int(j),r*.7,'#e1a490' if r==1 else '#69363b')
def steam(b,x,y,t,n):
 for j in range(5):
  for k in range((t+j)%6,n,5):
   a=x+j*3+sin(.062*k+.17*t+.17*j)*(.12*k)
   ln(b,[a,y-k,a+.5,y-k-2],['#ae9e9e','#a4959b','#827987','#bcaca7','#b2a19f'][j])
def cook(b,f,x,y,r,h,u,q):
 t=tick(f,2910)
 depth=round((92-20*q)*u)
 for j in range(5):oval(b,x+5,y+depth+14,r-j*10-20,h*.76-j*2 if h>12 else 2,['#d0c8bf','#b6ada9','#9a8f91','#837c80','#665f6c'][j])
 poly(b,[(x+r-53,y-10),(x+r+184,y-121),(x+r+204,y-82),(x+r-20,y+30)],N)
 for j in range(4):ln(b,[x+r-20,y-10+4*j,x+r+181,y-107+4*j],[S,W,B,S][j],3)
 for i in range(depth,-1,-1):oval(b,x,y+i,r-.75*i,h,B if i%9==0 else N)
 for j in range(-r+8,r-8,5):
  bot=sqrt(1-(j/r)**2)*h
  dx=depth*(.27-.85*j/r)
  ln(b,[x+j,y+bot,x+j+dx,y+depth+bot*.88],'#495268')
  ln(b,[x+j,y+bot,x+j+dx-depth*.54,y+depth+bot*.88],'#30374b')
 for dr,c in enumerate([N,S,W,B,'#b9c6d0',W,N,B,S]):
  oval(b,x,y,r-dr,max(1,h-dr),c)
 if f<2910:return
 oval(b,x,y,r-21,h*.87,'#673941','#d99889',2)
 for i in range(31):
  a=i*2.4;xx=x+.8*r*cos(a);yy=y+h*.6*sin(a)
  v=((t-2910+i*7)%(13+i%9))/(13+i%9)
  rr=6+v*18
  ID.Draw(b).arc((xx-rr,yy-5,xx+rr,yy+5),15,170,'#cd897c',2)
  if i%3==0:
   xx+=31*v*cos(a);yy-=(48+8*(i%8))*4*v*(1-v)
   dot(b,xx,yy,3,'#edaf9a',A);dot(b,xx,yy-1,1,W)
   if .35<v<.6:ln(b,[xx-6,yy,xx+6,yy],W);ln(b,[xx,yy-6,xx,yy+6],W)
 fillet(b,x+20,y-33+round(2*sin(t*.4)),round(.49*r),round(.76*h),1)
 if q:
  for i in range(3):
   pt=[(x+19+(100-5*i)*q*cos(a)*(1+.12*sin(5*a)),y-37+(33-3*i)*q*sin(a)*(1+.14*cos(6*a))) for a in np.arange(0,tau,.05)]
   poly(b,pt,['#592e37','#c68a76','#934d43'][i])
  for i in range(5):
   xx=x+(-67+30*i)*q;yy=y-47+i%2*17
   ID.Draw(b).arc((xx-16*q,yy-7*q,xx+16*q,yy+5*q),191,304,'#ffdecb',3)
 for k in range(4):
  xx=x+r*[-.69,-.45,.67,.49][k];yy=y+[-21,23,16,-53][k];a=k*37+5*sin(t*.35)
  if not k:
   for start,dur,height in [(2920,10,8),(2934,12,12)]:
    v=(f-start)/dur
    if 0<=v<=1:
     if v in (0,1):oval(b,xx,yy+20,46,8,None,W,3)
     yy-=4*v*(1-v)*height;xx+=6*sin(pi*v);a+=17*sin(2*pi*v)
   xx+=prog(f,2990,3007)*108;yy+=prog(f,2990,3007)*5
  cap(b,xx,yy,.94 if not k else .81,a)
 for i in range(4):steam(b,x-138+i*93,y-h-37,t+17*i,102-i*7)
 for i,c in enumerate([N,S,W,B,'#bfced2',N]):ID.Draw(b).arc((x-r+i,y-h+i,x+r-i,y+h-i),0,180,c,2)
def film(b,f):
 for d,c in [(30,'#ab9080'),(34,'#7f879c')]:box(b,d,23+d-30,1280-2*d,656-2*(d-30),None,c)
 for x in (36,1244):
  for y in (28,674):ln(b,[x+copysign(33,640-x),y,x,y,x,y+copysign(33,360-y)],B,2)
 if f>3108:return
 tx(b,253,55,'ARCHIVE_PLAYBACK // 0003 // STEAK',19,U)
 for x in [300,314,326]:box(b,x,58-(x-300)//4,2,2,'#d9d0ca')
 tx(b,166,646,'MEM_REEL // 03',20,B)
 for i in range(64):ln(b,[55+i*6,660,55+i*6,665+4*(i%5==0)],S)
 tx(b,1150,54,'MEMORY_03',21,U)
 dot(b,1069,54,14+round(2*sin((f-3055)*.112)),None,U,2);dot(b,1069,54,7,None,'#9269b8',2)
 p=prog(f,3104,3109);x=round(74+1130*max(0,min(1,(f-3059)/45)));l=round(74+(x-74)*p)
 ln(b,[l,684,1204,684],'#bfb1c7');ln(b,[l,684,x,684],'#996ec6',2)
 poly(b,[(x-5,691),(x,682),(x+5,691)],U)
def toss(b,f):
 def xy(t):return 535-578*t,334-665*t+297*t*t
 t=(f-3091)/5
 for j in range(3):
  segment=np.linspace(max(0,t-.27),t-.05,22)
  ln(b,[(xy(a)[0]+6*j,xy(a)[1]+14*j) for a in segment],['#9265bb','#b08bcf','#bd9bd9'][j],2 if not j else 1)
 cap(b,*xy(t),1.15,-168*t)

def frame(f):
 b=desk.copy()
 instruments(b,f)
 if f<2693:
  catcard(b,f)
  if f>2684:machine(b,f)
 elif f<2899:machine(b,f)
 elif f<3055:pan(b,f)
 elif f<3113:b=playback(f)
 elif f<3200:sear(b,f)
 else:core(b,f)
 if not 3055<=f<=3112:
  shell(b,2845 if 2845<=f<=2895 else f,'FELIS_CATUS' if f<2693 else 'VOICE_CACHE' if f<2899 else 'STEAK_LAB')
 if 3113<=f<=3116:b.paste(old.crop((0,674,614,720)),(0,674))
 singing(b,f)
 return fx.clean(b)



keys=[
[2487,2508,2522,2536,2552,2564],[2565,2577,2587,2602,2614,2623],
[2626,2630,2643,2658,2666,2692],[2693,2698,2713,2738,2758,2776],
[2777,2786,2802,2809,2825,2831],[2832,2835,2845,2858,2870,2898],
[2899,2910,2920,2934,2961,2984],[2985,3005,3014,3038,3039,3054],
[3055,3065,3077,3095,3104,3109],[3113,3116,3128,3150,3178,3199],
[3200,3216,3242,3260,3274,3291]]
def shot(f):return next((i,s['id']) for i,s in enumerate(shots) if s['start']<=f<=s['end'])
v=np.arange(256,dtype='f')/255;v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
luts=[v*w for w in (.2126,.7152,.0722)]
def luma(a):return sum(cv.LUT(c,l) for c,l in zip(cv.split(a),luts))
def gold(a):
 hsv=cv.cvtColor(a,cv.COLOR_RGB2HSV)
 return cv.countNonZero(cv.inRange(hsv,(16,112,147),(32,255,255)))*100/(720*1280)
class Stats:
 def __init__(self,up):
  self.prev=luma(up);self.rows=[];self.events=[];self.red=self.black=0
 def record(self,a,f):
  self.red+=cv.countNonZero(cv.inRange(a,(225,68,92),(225,68,92)))
  self.black+=cv.countNonZero(cv.inRange(a,(0,0,0),(0,0,0)))
  y=luma(a);area=cv.countNonZero(cv.compare(cv.absdiff(y,self.prev),.10,cv.CMP_GE))/y.size
  self.prev=y;self.rows.append([f,shot(f)[1],gold(a),area])
  if area>=.25:self.events.append(f)
 def done(self,name):
  with open(name+'.csv','w',newline='') as file:
   w=csv.writer(file);w.writerow(['frame','shot','gold_pct','deltaY_ge_0.10_fraction']);w.writerows(self.rows)
  data={}
  for s in shots:
   g=[(k,f) for f,n,k,a in self.rows if n==s['id']]
   data[s['id']]=[round(sum(k for k,f in g)/len(g),4),round(max(g)[0],4),max(g)[1]]
  r=dict(black=self.black,red=self.red,events=self.events,max30=max(sum(i<=k<i+30 for k in self.events) for i in range(2487,3292)),gold=data,top=sorted(self.rows,key=lambda x:-x[-1])[:10])
  Path(name+'.json').write_text(json.dumps(r,indent=2));print(name,r,flush=True)
  return r
def loglyrics():
 lrc=Path('v27.lrc').read_text('utf-8-sig')
 assert len(lyrics)==len(cues)==10
 for (a,*_),ly in zip(cues,lyrics):
  assert '['+ly['time']+'0]'+ly['text'] in lrc and len(a)==len(ly['text'].split())
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['镜','词','LRC索引','实听估入F','实听估尾F','估入秒','估尾秒','画入F','画末F含','入差帧','尾差帧','词组触发F','重音及次拍','原曲依据及不确定性','状态'])
  for i,((a,end,accent,note),ly) in enumerate(zip(cues,lyrics)):
   show=[f for f in range(2487,3292) if lineat(f)==i]
   w.writerow([ly['shot'],ly['text'],ly['time'],a[0],end,round(a[0]/30,3),round(end/30,3),min(show),max(show),min(show)-a[0],max(show)-end,' / '.join(f'{s}@{t}' for s,t in zip(ly['text'].split(),a)),accent,'原 MP3 81–111s，沿用68听辨点并重算中置频谱核对 ±2–5f。'+note,'制作估点，待独立复验'])
out='76.mp4'
def run():
 loglyrics()
 prev=np.asarray(I.open('F2486.png').convert('RGB'))
 stats=Stats(prev)
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={2487*1470}:end_sample={3292*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-crf','10','-threads','5','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart',out]
 with sp.Popen(cmd,stdin=sp.PIPE) as p,open('frames.csv','w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['F','local','shot','sample_in','sample_out_exclusive','key','lyric','word','K','sat_R'])
  for f in range(2487,3292):
   i,n=shot(f);b=frame(f);a=np.asarray(b);stats.record(a,f)
   if f%40==0:print(f,flush=True)
   path=''
   if f in keys[i]:
    path=f'keys/{n}/F{f}.png';Path(path).parent.mkdir(parents=True,exist_ok=True);b.save(path,compress_level=2)
   j=lineat(f);ly=lyrics[j]['text'] if j!=None else ''
   k=1+sum(f>=g for g in [3065,3067,3071,3077,3079,3083,3092,3097]) if 3055<=f<=3108 else ''
   w.writerow([f,f-2487,n,f*1470,(f+1)*1470,path,ly,ly.split()[sum(t<=f for t in cues[j][0])-1] if ly else '',k,sat[str(f)] if k else ''])
   p.stdin.write(b.tobytes())
 assert p.returncode==0
 stats.done('pre')
def verify():
 import hashlib
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))
 v,a=meta['streams']
 assert (v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['width'],v['height'],v['codec_name'],v['pix_fmt'])==('805','30/1','1/15360',1280,720,'h264','yuv420p')
 assert a['time_base']=='1/44100' and a['duration_ts']==805*1470 and a['codec_name']=='aac' and a['channels']==2
 assert v['start_pts']==a['start_pts']==0
 raw=Path(out).read_bytes();k=raw.index(b'mvhd');assert int.from_bytes(raw[k+16:k+20],'big')==44100
 meta['sha256']=hashlib.sha256(raw).hexdigest()
 Path('probe.json').write_text(json.dumps(meta,indent=2))
 rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
 assert len(rows)==805 and len(list(Path('keys').glob('*/*.png')))==66
 for f,row in enumerate(rows,2487):
  assert [int(row[t]) for t in ['F','local','sample_in','sample_out_exclusive']]==[f,f-2487,f*1470,(f+1)*1470]
  i,n=shot(f);assert bool(row['key'])==(f in keys[i])
  if row['key']:
   with I.open(row['key']) as z:
    assert z.size==(1280,720) and z.mode=='RGB';z.verify()
 prev=np.asarray(I.open('decoded75.png').convert('RGB'))
 stats=Stats(prev)
 with sp.Popen(['ffmpeg','-v','error','-i',out,'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
  for f in range(2487,3292):stats.record(np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3),f)
  assert not p.stdout.read()
 assert p.returncode==0
 stats.done('post')
 print('AAC',a['duration_ts'],a['bit_rate'],meta['sha256'])
 for name in ['pre','post']:
  r=json.loads(Path(name+'.json').read_text());assert not (r['red'] or r['black']) and r['max30']<=1 and max(g[1] for n,g in r['gold'].items() if n!='III-P1')<=1.5
if __name__=='__main__':
 if '--verify' not in sys.argv:run()
 verify()


