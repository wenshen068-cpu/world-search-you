from base import *
cv.setNumThreads(1)
keys=[[3292,3310,3328,3354,3371,3394],[3402,3417,3432,3462,3476,3497],[3505,3514,3524,3539,3557,3598],[3599,3619,3628,3635,3641,3649],[3651,3664,3673,3680,3688,3699],[3703,3711,3718,3739,3780,3804],[3805,3824,3836,3840,3875,3906],[3907,3911,3936,3945,3980,4009],[4019,4034,4044,4055,4088,4094],[4136,4152,4162,4172,4205,4246],[4247,4306,4366,4395,4430,4554]]
lyrics=[x for x in M['lyrics'] if x['shot'].startswith('IV-')]
cues=[
([3296,3302,3308,3315,3358,3364],3390),
([3402,3409,3416,3422,3428,3453,3473],3492),
([3506,3518,3524,3531,3551,3560],3596),
([3608,3614,3620,3631,3657,3677,3689],3698),
([3709,3715,3720,3727,3769,3776],3802),
([3812,3819,3825,3832,3839,3864,3877,3884,3892],3909),
([3916,3923,3929,3942,3962,3968,3975,3982],4007),
([4020,4026,4032,4043,4070,4090,4101],4112),
([4116,4127],4150)]
def lineat(f):return next((i for i,(a,e) in enumerate(cues) if a[0]<=f<=min(e+2,[3394,3497,3598,3698,3804,3911,4009,4112,4246][i])),None)
def loglyrics():
 l=Path('v27.lrc').read_text('utf-8-sig')
 with open('lyrics.csv','w',newline='',encoding='utf-8-sig') as fo:
  w=csv.writer(fo);w.writerow(['镜','LRC','歌词','词','估起F/画入','下一词前或句尾F','秒','句末画出含','载体'])
  for i,(ly,(a,e)) in enumerate(zip(lyrics,cues)):
   assert '['+ly['time']+'0]'+ly['text'] in l and len(ly['text'].split())==len(a)
   for word,f,g in zip(ly['text'].split(),a,a[1:]+[e+1]):w.writerow([ly['shot'],ly['time'],ly['text'],word,f,g-1,round(f/30,3),max(t for t in range(e,e+3) if lineat(t)==i),['叶节','压力尺','日志行','倒片/胶片边带','掌纹','热管','呼气/齿梳','角度尺','折带'][i]])
K='#141928';Y='#d99a39';C='#366c68';R='#b47b61';PAPER='#efece6'
glyph=json.loads(Path('w4.json').read_text())
glyph.update(P=[[16,180],[16,16],[94,16],[94,89],[16,89]],F=[[16,180],[16,16],[94,16],None,[16,90],[80,90]],T=[[0,16],[110,16],None,[55,16],[55,180]],O=[[16,16],[94,16],[94,164],[16,164],[16,16]],M=[[16,180],[16,16],[55,89],[94,16],[94,180]])
@lru_cache(32)
def typeplate(text,h,col):
 s=h/180;z=I.new('RGBA',(round(len(text)*129*s)+14,h+16))
 def paint(d,k):
  for off,width,c in [(4,39,N),(2,35,'#895680'),(0,30,col)]:
   for i,ch in enumerate(text):
    p=[]
    for v in glyph.get(ch,[])+[None]:
     if v:p.append((round((5+off+s*(i*129+v[0]))*k),round((6+off+s*v[1])*k)))
     else:
      if p:d.line(p,c,round(width*s*k),joint='curve')
      p=[]
 fx.aa(z,0,0,*z.size,paint);return z
def title(b,x,y,t,h,c):
 z=typeplate(t,h,c);put(b,z,x-z.width/2,y-z.height/2)
def songline(b,f):
 i=lineat(f)
 if i is None:return
 a,e=cues[i];words=lyrics[i]['text'].split();j=sum(f>=t for t in a)-1
 if i==8:return
 mem=3650<=f<=3702
 y=701 if mem else 68
 x=44 if mem else 65
 if i==6 and j>=4:words=words[4:];j-=4;a=a[4:]
 z=b.copy() if f>e else b
 s=26 if mem else 30
 length=lambda w:round(fx.font(s).getlength(w))
 w=length(' '.join(words))+32
 if mem:
  box(z,33,686,w+16,32,'#cec5c1');ln(z,[33,686,w+49,686],U,2)
 else:
  box(z,x-13,y-24,w+5,55,N);put(z,silver(w,50),x-15,y-26)
  box(z,x-13,y-23,w-5,43,[W,N,'#d5e4dc',B,W,N,'#d1deeb',K][i])
  for u in range(0,w-13,8):ln(z,[x-10+u,y+21,x-10+u,y+23+3*(u%40==0)],K)
 for n,word in enumerate(words[:j+1]):
  u=x+length(' '.join(words[:n])+(' ' if n else ''));v=length(word);active=n==j
  c=K if mem or i in (0,2,4,6) else W
  if active:
   c=W if mem or i in (0,2,4,6) else K
   box(z,u-4,y-(14 if mem else 18),v+8,29 if mem else 36,U if c==W else [G,H][i%2])
  fx.text(z,u,y-(2 if active and f-a[n]<2 and not mem else 0),word,s,c,False)
 if not mem:
  q=prog(f,a[j],a[j]+4);m=u+round(q*v)
  if i==0:
   for p in [-1,1]:oval(z,m+6*p,101,7,3,C,N)
  elif i==1:rail(z,m-19,87,38,seq(f-a[j],0,15,4,9))
  elif i==2:ln(z,[m,87,m,108,250,108,250,130],C,2)
  elif i in (3,7):
   poly(z,[(m,88),(m-9,105),(m+9,105)],H,N)
   if (f>=a[3] if i==3 else 4021<=f<=4026 or f>=a[3]):title(z,965,70,'PERFECT',54,Y if i==3 else W)
   if f>=(a[6] if i==3 else 4089):title(z,960,143,'FOR ME',53,V)
  elif i in (4,5):
   pipe(z,[(51,99),(m,99),(m+12,111),(m+35,111)],8);dot(z,m+35,111,6,G,N)
  else:
   for p in range(0,v,5):ln(z,[u+p,89,u+p,95+round(7*abs(sin(p*.15+f*.3)))],B,2)
 if mem and f>=3689:title(z,855,698,"FOR ME",28,V)
 if f>e:b.paste(I.blend(b,z,(e+3-f)/3))
def chrome(b,f,n):
 b.paste(bar,(0,674));box(b,145,681,210,28,W);tx(b,250,695,'[ '+n+' ]',20)
 secs=f//30;box(b,1039,682,207,28,N);tx(b,1143,696,f'12.14 23:{57+secs//60}:{secs%60:02}',24,W)
 dot(b,1017,695,6,N,G);dot(b,1017,695,2,G)
 fx.text(b,40,17,'04 / '+n,19,N,False)
 for i in range(34):box(b,264+i*8,12,4,10,U if i<=f%34 else '#aaa7a6')
 tx(b,1112,18,f'00:{secs//60:02}:{secs%60:02}.{f%30:02}   //   F{f}',18,B)
def rectdash(b,x,y,w,h,c):
 for p in [(x,y,x+w,y),(x,y+h,x+w,y+h),(x,y,x,y+h),(x+w,y,x+w,y+h)]:dash(b,*p,c)
def curve(p,n=32):
 from scipy.interpolate import CubicSpline
 return [tuple(a) for a in CubicSpline(range(len(p)),p)(np.linspace(0,len(p)-1,n))]
def leaf(b,x,y,r,a,c,wide=.36):
 def pos(t,v):return (x+r*(t*cos(a)-v*sin(a)),y+r*(t*sin(a)+v*cos(a)))
 def edge(t):return wide*max(0,sin(pi*t))**.65*(.6+.8*t)
 u=np.linspace(0,1,24);p=[pos(t,edge(t)) for t in u]+[pos(t,-edge(t)) for t in u[::-1]]
 poly(b,p,c,N,2)
 for j in range(-4,5):ln(b,[pos(t,edge(t)*j/5) for t in u[:-2]],W if j in (-2,-3) else B)
@lru_cache(120)
def blossom(stage,r):
 z=I.new('RGBA',(2*r+12,2*r+12));x=r+6
 for i in range(10 if stage else 3):
  a=-pi/2+((i-4.5)*stage*.14 if stage else (i-1)*.22)
  leaf(z,x,x,round(r*(1-.08*(i%3))),a,[U,V,'#bb80fd',V][i%4],.32)
 if stage>=2:
  for i in range(16):dot(z,*polar(x,x,r*.18,22.5*i),3,H,N)
  dot(z,x,x,round(r*.12),G,N,2)
 return z
def flower(b,x,y,stage,r):put(b,blossom(stage,r),x-r-6,y-r-6)
@lru_cache(1)
def sill():
 z=fx.stock(1280,86,[201,194,183],99,6)
 for j,c in enumerate([N,W,B,T,N,W]):ln(z,[0,[0,2,16,20,27,30][j],1280,[0,2,16,20,27,30][j]],c,2)
 for x in range(0,1280,6):ln(z,[x,31,x+15,46],S)
 fx.lace(z,0,49,1280,34);return z
window=art('window').resize((1280,720),L)
def garden(b,f,mem=False):
 t=prog(f,3310,3338);q=prog(f,3312,3328)
 if t:
  w=round(820*t);x=max(0,460-w);put(b,sill().crop((x,0,min(1280,460+w),86)),x,540)
 if q:
  h=round(430*q);y=max(0,280-h);put(b,window.crop((160,y,283,min(540,280+h))),0+160,y)
  for dx in [175,245]:
   ln(b,[dx,y,dx,min(540,280+h)],S,2)
   for j in range(y,min(540,280+h),9):ln(b,[dx,j,dx+4,j-4],T)
  dot(b,210,280,19,B,N,2);dot(b,210,280,15,T,N);fx.rivet(b,210,280,8)
  a=-80+80*q
  for k,c in [(16,N),(12,'#a7aeb7'),(7,B),(2,W)]:ln(b,[(210,280),polar(210,280,59,a)],c,k)
  fx.rivet(b,*polar(210,280,59,a))
  if not mem:
   for j in range(22):ln(b,[185,355+j*6,185+(14 if j%5==0 else 6),355+j*6],B)
 t=prog(tick(f,3292),3292,3310)
 if f>=3310:t=1
 r=seq(tick(f,3394),3394,0,3404,0,3416,28,3429,28,3433,-8,3436,4,3440,-2,3444,0,3464,0,3475,22,3498,22,3513,0)
 if 3339<=f<=3370:
  r=6*sin(pi*(f-3339)/31)
  for j in range(3):
   x=322+(f-3339)*13;ln(b,[x,254+j*18,x+102,237+j*18],S)
 a=radians(r);y0=540-83*t;h=61+115*t;x=460+h*sin(a);y=y0-h*cos(a)+.6*r
 if t<1:
  # III-j leaf vertices, rooted at (460,540). Unfold from the cotyledons.
  stem=[(460,y0),(457,y0-28-20*t),(462-2*t,y0-h)]
  ln(b,stem,'#245643',4+round(t*4))
  for sign in (-1,1):
   base=y0-41-43*t-(11*t if sign>0 else 0)
   poly(b,[(461,base),(460+sign*(24+18*t),base-2),(460+sign*(35+17*t),base-26-2*t),(460+sign*(10+9*t),base-19)],'#438975',N)
  if t>.08:flower(b,x,y,0,max(6,round(69*t)))
 else:
  p=curve([(460,y0),(448,y0-h*.3),(467+(x-460)*.4,y0-h*.63),(x,y)])
  for w,c in [(9,N),(6,C),(2,G)]:ln(b,p,c,w)
  for j in [8,17,24]:leaf(b,*p[j],62*t,-.57 if j==17 else -2.6,C,.19)
  flower(b,x,y,0,max(6,round(69*t)))
 if t:oval(b,460,540,round(84*t+7),5,S)
 if t>.06:
  z=I.new('RGBA',(180,98))
  poly(z,[(23,10),(157,10),(140,92),(40,92)],'#af7365',N,3)
  for i in range(30,157,3):ln(z,[i,17,90+(i-90)*.76,88],B if i>107 else '#e7bfa6')
  for j in [30,36,71,78]:ln(z,[22+j*.21,j,158-j*.21,j],N if j%2 else W,2)
  box(z,16,5,148,18,R,N,3);oval(z,90,6,72,5,N);ln(z,[25,13,155,13],Y,2)
  for i in range(5):poly(z,[(48+i*21,54),(55+i*21,42),(62+i*21,54),(55+i*21,66)],B,W)
  put(b,z.resize((max(2,round(180*t)),max(2,round(98*t))),L),460-90*t,540-96*t)
 if mem:return
 if f<3395:
  u=prog(f,3370,3394)
  if u:
   rectdash(b,373,172,round(179*u),151,S)
   if u>.65:tx(b,469,146,'SPECIMEN // DELICATE',23,B)
  arrow(b,980-438*u,180+100*u,-8+36*u)
 elif f<3498:
  if f<3429:
   u=prog(f,3394,3402)*(1-prog(f,3426,3429));z=paper(360,220);panel(z,0,0,360,220)
   box(z,1,1,358,35,N);tx(z,146,18,'DELICATE_INDEX',24,W);controls(z,293,10)
   dialface(z,115,126,85,min(1,r/28),'LOAD')
   for k in range(29):
    box(z,228,194-5*k,56 if k%5 else 86,3,U if k<r else T)
   tx(z,291,126,str(r)+'°',26)
   w=max(2,round(360*u));h=max(2,round(220*u));box(b,550,205,w,h,N);put(b,z.resize((w,h),L),541,196)
  if f>=3445:
   t=prog(f,3444,3462);x=round(620+341*t);y=round(280+42*t);w=round(20+90*t)
   panel(b,x,y,w,64);rail(b,x+4,y+5,w-8)
   if t>.84:tx(b,x+55,y+42,'PROBE',24)
  if f>=3477:
   y=seq(f,3477,620,3483,593,3486,589,3490,593);panel(b,997,y,226,49);box(b,999,y+2,222,45,None,V,3);tx(b,1110,y+25,'BLOOM_LOG',26)
  arrow(b,seq(f,3395,542,3417,886,3430,886,3445,635,3462,1006,3486,1006,3497,1102),seq(f,3395,280,3417,216,3429,216,3445,290,3462,332,3486,332,3497,614),25)

def strip(b,f):
 q=prog(f,3595,3608);u=prog(f,3643,3649)
 w=round(116+97*q);y=round(502-138*q);x=round(600+40*q)-w*2
 select=seq(f,3626,4,3638,0)
 for j in range(5):
  X=x+j*w;h=round(43+110*q);v=w//2-4
  box(b,X-v+4,y-h+6,2*v,2*h,N);box(b,X-v,y-h,2*v,2*h,W,B,3)
  for d in [-1,1]:
   for k in range(6):box(b,X-v+6+k*(2*v-9)//6,y+d*(h-10)-3,8,6,B)
  flower(b,X,y+(23 if j<2 else 0),[0,0,1,2,4][j],round(24+65*q))
  if q>.7:tx(b,X,y+114,f'0{j+1}   {int([0,2,16,57,100][j])}%',23)
  if j==select:box(b,X-v,y-h,2*v,2*h,None,Y if j==4 else V,5)
 if f<3599:return
 X=x+4*w
 for d in [-1,1]:
  xx=X+d*(w//2+round(45*(1-prog(f,3599,3619))+63*prog(f,3640,3646)))
  yy=y-135*d
  for col,k in [(N,17),(Y,12),('#ffedac',3)]:ln(b,[xx-54*d,yy,xx,yy,xx,yy+74*d],col,k)
  for j in range(12):ln(b,[xx,yy+j*5*d,xx-6*d,yy+j*5*d])
 if q>.9:
  rail(b,85,535,1110,22);m=seq(f,3626,1066,3638,214)
  box(b,m-14,529,29,37,U,N,2);fx.rivet(b,m,546)
  if 3627<=f<=3638:
   for j in range(6):ln(b,[m+19,539+3*j,m+73+8*j,539+3*j],S)
  tx(b,640,598,'MATCH: NONE' if f>=3641 else 'OPTIMAL' if f>=3619 else 'FRAME_STRIP // 01–05',28)
  arrow(b,m,551,-16)
 if u:
  z=darkroom().copy();garden(z,3650,True)
  w=round(179+1101*u);h=round(248+472*u);x=round((1-u)*114);y=round((1-u)*236)
  put(b,z.resize((w,h),L),x,y)
def log(b,f):
 garden(b,f)
 for i,start in enumerate([3524,3536]):
  if f<start:continue
  u=.15+.85*prog(tick(f,start),start,start+8);x,y=(247,260) if not i else (953,210)
  for j in range(2+i):leaf(b,x,y,(119-13*j)*u,(pi if not i else 0)-.81+.6*j+.024*sin(f),[V,'#c68aff',U][j])
  leaf(b,x,y+30,91*u,2.7 if not i else .66,C,.21)
 q=prog(f,3497,3514);w=round(220+500*q);h=round(46+384*q);x=round(999-759*q)+(round(2*sin(f*2)) if 3554<=f<=3568 else 0);y=round(592-462*q)
 panel(b,x,y,w,h)
 z=paper(714,424);box(z,0,0,714,42,N);tx(z,311,21,'BLOOM_LOG // OCCASIONAL 0.04%',26,W);controls(z,648,11)
 for k in range(11):
  t=round(53*(1-q)+min(34,max(0,f-3514)*.8));v=65+k*30
  box(z,8,v-14,668,29,'#d7d7d0' if k%2 else W)
  tx(z,305,v,f'{1204+k+t}  12.{(k+t)%28+1:02} // NO_BLOOM  DORMANT  0.00%',23,B)
  for j in range(8):box(z,607+j*7,v-8,4,16,U if j==(k+t)%8 else T)
 rail(z,7,386,330,24);tx(z,514,400,'BLOOM_RATE: 0.04%',23)
 box(z,686,51,18,324,B);put(z,silver(16,72),687,54+round(243*q))
 if f<3514:
  z=I.blend(paper(714,424),z,.31+.69*prog(f,3511,3514))
 put(b,z.crop((0,0,w-6,h-6)),x+3,y+3)
 if f>=3569:
  h=round(150*prog(f,3568,3580));z=b.copy();strip(z,f);box(z,286,409,627,41,N);tx(z,599,429,'BEST_FRAME // 100% OPEN',26,W)
  b.paste(z.crop((240,408,966,408+h)),(240,408))
 arrow(b,seq(f,3498,1102,3514,763,3536,815,3547,961,3554,817,3568,904,3589,838,3598,849),seq(f,3498,614,3514,156,3548,199,3554,156,3568,145,3598,493),-16)
def pose(f):return 'POSE' if f<3661 or 3664<=f<3671 else 'TAP' if f<3664 else 'WITHDRAW' if f<3676 else 'SHOULDER' if f<3682 else 'SHIFT'
@lru_cache(16)
def actor(k):return art(k).resize((1280,720),L)
def replay(f):
 b=darkroom().copy()
 if f<=3700:
  for d,c in [(30,'#ab9080'),(34,'#7f879c')]:box(b,d,23+d-30,1280-2*d,656-2*(d-30),None,c)
  for x in (36,1244):
   for y in (28,674):ln(b,[x+copysign(33,640-x),y,x,y,x,y+copysign(33,360-y)],B,2)
 if f<=3698:
  garden(b,f,True)
  put(b,art('d'+str(f)),0,0)
  k=pose(f);z=actor(k)
  dx=seq(f,3670,0,3671,-53,3675,20,3676,-32,3681,39,3682,-24,3686,14)
  if f<=3653 or f>=3695:
   i=f-3650 if f<=3653 else f-3691;s=[16,16,8,8,16,16,24,24][i]
   w=ceil(1280/s);h=ceil(720/s);y,x=np.mgrid[:720,:1280];q=np.random.default_rng(4).random((h,w))[y//s,x//s]
   a=np.array(z.resize((w,h),I.Resampling.BOX).resize((w*s,h*s),I.Resampling.NEAREST).crop((0,0,1280,720)))
   a[:,:,3]*=(q<[.38,.61,.79,.96,.77,.52,.3,.09][i])&(y%s!=0)&(x%s!=0);z=I.fromarray(a)
  put(b,z,dx,0);put(b,actor(k+'_star'),dx,0)
  box(b,42,36,519,37,PAPER);tx(b,301,54,'ARCHIVE_PLAYBACK // 0004 // FLOWER',24,U)
  for x in [332,344,357,366]:box(b,x,58-x%8,3,3,PAPER)
  tx(b,1150,54,'MEMORY_04',23,U);dot(b,1069,54,14+round(2*sin((f-3650)*.112)),None,U,2);dot(b,1069,54,7,None,V,2)
  tx(b,169,646,'MEM_REEL // 04',23,B)
  ln(b,[66,683,1204,683],S);ln(b,[66,683,66+23*(f-3650),683],U,2)
 elif f<3701:
  z=actor('SHIFT_star');x,y,u,v=z.getbbox()
  for r in [54,63]:dot(b,(x+u)//2+14,(y+v)//2,r,None,'#bfaed2')
  put(b,z,14,0)
 if f>=3701:
  for j in range(5):
   r=36+(f-3701)*29;xx=458+(f-3701)*68
   ID.Draw(b).arc((xx-r+j*10,289-r,xx+r+j*10,289+r),179+j*17,300+j*17,"#b1a398",2)
 return b
# Low saturation amber stock, pigment reserved for brass and temperature
warm=fx.stock(1280,720,[235,216,192],77,3.6)
for x in range(0,1280,40):ln(warm,[x,0,x,674],'#cdbba7')
for y in range(0,675,40):ln(warm,[0,y,1280,y],'#cdbba7')
@lru_cache(1)
def palm():
 z=I.new('RGBA',(520,540))
 # Chord-length spline keeps the small web folds independent of the long phalanges.
 from scipy.interpolate import CubicSpline
 pts=np.array([(584,621),(581,565),(557,530),(537,492),(513,459),(483,430),(467,405),(470,396),(482,393),(502,401),(519,419),(545,434),(562,436),(575,425),(584,391),
 (586,354),(592,317),(593,286),(600,245),(610,225),(620,220),(632,227),(636,244),(631,277),(632,302),(628,347),(633,363),(641,349),
 (650,289),(650,259),(655,216),(665,195),(678,190),(689,199),(692,222),(687,257),(688,284),(678,348),(683,357),(691,347),
 (705,302),(711,276),(724,237),(738,222),(750,225),(756,241),(749,265),(739,293),(735,319),(721,368),(727,377),(740,362),
 (758,333),(765,313),(780,291),(794,289),(801,302),(794,329),(782,350),(771,386),(763,421),(758,469),(744,512),(727,557),(728,621)])
 u=np.r_[0,np.linalg.norm(np.diff(pts,axis=0),axis=1).cumsum()]
 path=CubicSpline(u,pts)(np.linspace(0,u[-1],1050))
 def draw(d,s):
  def xy(a):return list(map(tuple,np.rint((np.array(a)-[396,106])*s).astype(int)))
  p=xy(path)
  d.polygon(p,'#f1d9bd')
  for w,c in [(9,W),(5,N),(2,B)]:d.line(p,c,w*s,joint='curve')
  for x,y,sl,span in [(613,275,-3,14),(608,318,-2,15),(670,246,1,13),(667,295,3,14),(732,272,6,13),(714,314,8,12),(779,331,8,10),(760,366,8,9),(509,427,-12,10)]:
   for k in (0,5):
    h=span-k
    d.line(xy(curve([(x-h,y+k-sl*.5),(x-2,y+k+3),(x+h,y+k+sl*.5)])),B if not k else R,s)
  for x,y,dx in [(632,362,-12),(682,356,-10),(727,376,-12),(566,435,17)]:
   for j in range(4):
    d.line(xy(curve([(x+j,y),(x+dx*.4+j,y+8),(x+dx+j*3,y+18-j)])),R,s)
 fx.aa(z,0,0,*z.size,draw)
 a=z.getchannel('A')
 hatch=I.new('RGBA',z.size)
 for i in range(180):ln(hatch,[i*4-220,540,i*4+100,0],(140,88,80,43))
 z.alpha_composite(hatch);z.putalpha(a);return z
def thermo(b,f):
 if f<3718:
  for i in range(5):
   t=prog(f,3702,3718);leaf(b,610+150*(1-t)*cos(i*1.26),445+130*(1-t)*sin(i*1.26),140+75*t,i*1.26*(1-t)-pi/2+(i-2)*.28,U if i%2 else W,.17)
 if f>=3718:
  put(b,palm(),396,106)
  z=b.copy();p=prog(tick(f,3723),3722,3757)
  for a in [[(531,441),(603,451),(645,502),(659,554)],[(598,407),(666,423),(698,415),(752,389)],[(575,419),(615,433),(688,451),(742,436)],[(592,540),(657,565),(719,545)]]:
   for j in [0,4,8]:ln(z,[(x,y+j) for x,y in curve(a)],B if j==0 else R,2 if not j else 1)
  tips=[(483,398),(620,220),(676,191),(739,223),(789,291)]
  for i in range(13):
   ln(z,curve([(666+i*3,530),(672+i*4,508),(689+i*4,480),(697+i*4,458)]),R)
   ln(z,curve([(567+i*3,473),(591+i*3,491),(604+i*3,507),(609+i*3,521)]),R)
  for j in range(3):
   ln(z,curve([(593,568+7*j),(636,574+7*j),(716,568+7*j)]),B)
  if p:
   top=621-round(489*p)
   b.paste(z.crop((396,top,916,622)),(396,top),palm().getchannel("A").crop((0,top-106,520,516)))
  if f>=3724:
   for k in (3735,3750):
    if k<=f<k+14:dot(b,651,584,13+(f-k)*3,None,W,3)
   dot(b,651,584,16,Y,N,3);dot(b,651,584,6,W)
  if f>=3805:
   under=b.copy()
   for i,(x,y) in enumerate(tips):
    pts=[(630+i*11,580),(630+i*11,532),(587+i*36,467),(561,449) if not i else (613+(i-1)*43,384),(x,y+9)]
    if i==4:pts[-2]=(745,371)
    if i==3:pts[-2]=(705,348)
    p=curve(pts,110);n=seq(f,3805,1,3834,110)
    pipe(b,p,11);ln(b,p[:n],'#ffcb64',6);ln(b,p[:n],W,2)
    for j in [21,43,69,86]:dot(b,*p[j],6,N);dot(b,*p[j],4,Y if n>=j else G)
    dot(b,*p[n-1],5,W,N)
   mask=I.new("L",b.size);mask.paste(palm().getchannel("A"),(396,106))
   b.paste(I.composite(b,under,mask))
 q=prog(f,3776,3792)*(1-prog(f,3888,3906))
 if q:
  x=round(1280-395*q);panel(b,x,179,361,360);box(b,x+2,181,357,45,N);tx(b,x+180,204,'SOMATIC_PROFILE',26,W)
  tx(b,x+180,259,'// HUMAN',26);dialface(b,x+180,384,104,prog(f,3805,3835),'HEAT')
  rail(b,x+16,505,327);w=round(68*prog(f,3790,3804))
  if w:rail(b,x-w,294,w)
 if f>=3805:
  x=seq(f,3805,102,3850,102,3862,-320)
  if x> -300:
   panel(b,x,141,270,459);put(b,silver(76,336),x+97,204)
   for j in range(58):ln(b,[x+159,222+j*5,x+180+10*(j%5==0),222+j*5],N)
   for w,c in [(29,N),(24,'#bbd4d8'),(15,W)]:ln(b,[x+131,521,x+131,220],c,w)
   v=seq(f,3805,518,3835,223);box(b,x+124,v,15,523-v,A);dot(b,x+131,521,23,A,N,3)
   ln(b,[x+122,218,x+122,524],W,3)
   for j in range(10):ln(b,[(x+131,521),polar(x+131,521,32,j*36)],W)
   if f<3850:tx(b,x+135,174,'HAND: 36.8°C',25);tx(b,x+135,566,'BP: -185.85°C',25)
 if 3855<=f<=3905:box(b,250,636,780,27,K);tx(b,640,649,'PRIOR // GIFTED: WARMTH, BREATH, HAIR',24,W)
 if f>=3836:glass(b,f)
 x=seq(f,3759,360,3776,540,3805,540,3836,616,3838,611,3844,614,3855,609,3880,616)
 y=seq(f,3759,420,3776,220)
 arrow(b,x,y,seq(f,3758,47,3776,90))

def pane(f):
 t=prog(f,3906,3922);v=prog(f,3910,3936)
 return 405+round(445*t),118+round(309*v),408-round(84*t),43+round(v*95)
def glass(b,f):
 x,y,w,h=pane(f)
 z=silver(w,h).copy();box(z,0,0,w,h,None,K,3);box(z,5,5,w-10,h-10,'#c8d8dc',B,2)
 for i in [56,84,281,297]:poly(z,[(i,9),(i+14,9),(i-26,h-10),(i-41,h-10)],W)
 if f<3911:tx(z,w//2,h//2,'[ THERMAL_LOCK: 36.8°C ]',min(25,(w-14)//15))
 elif h>=84:tx(z,w//2,h*2//3,'36.8°C',25)
 if f>=3907:
  r=seq(tick(f,3906),3906,14,3936,213,3962,0)
  for j in range(10,h-7,8):
   for i in range(12,w-8,8):
    d=hypot(i-w//2,(j-h//2)*1.5)
    if d<r and not (f>=3917 and 58<i<seq(f,3917,58,3936,265) and abs(j-h*.59-12*sin(i/55))<10):
     a=2+int(d<r*.71)+int(d<r*.45);dot(z,i+1,j+1,a,S);dot(z,i,j,a,W)
  if f>=3911:box(z,7,7,203,30,N);tx(z,108,22,'BREATH: HUMID',23,W)
 # Retract into the right-hand guide once the glass clears.
 cut=round(w*prog(f,3954,3963))
 if cut<w:
  box(b,x+cut+4,y+4,w-cut,h,B);put(b,z.crop((cut,0,w,h)),x+cut,y)
  ln(b,[x+cut,y,x+cut,y+h-1],K,3)
def angle(f):
 return np.interp(f,[3941,3948,3953,3958,3963,3969,4009,4021,4028,4034,4037,4044,4072,4077,4083,4088],[31.8,37,27,39,29,31.8,31.8,0,0,45,45,24,24,33,30,31.8])
@lru_cache(1)
def portrait():
 return I.open('side.png').convert('RGBA').resize((559,450),L)
def interference(b,f):
 if f<4010:return
 t=tick(f);p=prog(t,4113,4220)
 a=radians(5.2 if f>=4113 else .8+abs(31.8-angle(t))*.076+4.4*prog(t,4102,4112))
 g=round(15-6*p);d=ID.Draw(b,'RGBA')
 for i in range(-200,1400,g):
  d.line((i,34,i,669),(51,39,56,15),round(.44*g))
  x=i+(t//3)%g;d.line((x,34,x-635*tan(a),669),(51,39,56,19),round(.44*g))
def hair(b,f):
 t=prog(f,3906,3944);y=round(672-488*t);x=273;X=x+152;Y=y+67
 # Separate plates at F3907. The surviving lyric is composited last.
 w=round(286*prog(f,3907,3914))
 if w:
  left,right=552-w,552+w
  rise=round(195*prog(f,3914,3933))
  for edge,sign in [(left,1),(right,-1)]:
   if rise:
    box(b,edge-4,610-rise,9,rise,B,N)
    ln(b,[edge,611-rise,edge,609],W)
    for st in range(6,rise,6):ln(b,[edge,610-st,edge+sign*(10 if st%30 else 19),610-st],B)
    ln(b,[edge,610-rise,edge+sign*28,610-rise],N,3)
  box(b,left,608,2*w,32,N)
  rail(b,left,610,2*w,24,True)
  ln(b,[left,635,right,635],W,2)
  for edge in (left,right):fx.rivet(b,edge,622)
 if y<608:put(b,portrait().crop((0,0,559,608-y)),x,y)
 a=angle(f);end=polar(X,Y,167,-a)
 def tuft(d,s):
  for j in range(34):
   p=[]
   for i in range(41):
    u=i/40;ang=radians(a);v=(j-17)*sin(pi*u)**.8-24*sin(pi*u)*a/45+5*sin(2*pi*u)
    p.append(((11+167*u*cos(ang)+v*sin(ang))*s,(152-167*u*sin(ang)+v*cos(ang))*s))
   d.line(p,[K,V,'#ce94ff',U][j%4] if 2<j<31 else N,2*s)
 if Y-152<608:
  strand=I.new('RGBA',(233,196))
  fx.aa(strand,0,0,233,196,tuft)
  put(b,strand.crop((0,0,233,min(196,608-Y+152))),X-11,Y-152)
 if f<3963:glass(b,f)
 if 3958<=f<4010:
  box(b,66,196,223,44,B);tx(b,177,218,'HAIR: UNRULY',25,W)
  dash(b,289,217,X-20,Y,U)
 if 3963<=f<=4032:
  m=seq(tick(f,3963),3963,1280,3998,X+3,4010,X+3,4021,X+172,4032,1290)
  j=seq(f,3998,Y-142,4009,Y-75,4021,Y-71)
  # Indicator belongs to the carriage, never to the head.
  for i in range(24):
   v=m+14*i;poly(b,[(v,j+20),(v+10,j+20),(v+6,j+69),(v+1,j+74)],B,K,2);ln(b,[v+3,j+23,v+3,j+67],W)
  rail(b,m-6,j,350,26);ln(b,[m+24,j+20,m+334,j+20],Y,3);fx.rivet(b,m+12,j+14)
 if f<4010:
  gx,gy,gw,gh=pane(f)
  k=seq(f,3917,58,3936,265)
  xx=gx+k;yy=round(gy+gh*.59+12*sin(k/55))
  if f<3917:
   xx=seq(f,3906,616,3917,pane(3917)[0]+58);yy=seq(f,3906,220,3917,219)
  if f>3936:
   xx=seq(f,3936,1115,3960,752,3986,727,4009,709)
   yy=seq(f,3936,497,3960,406,4009,305)
  arrow(b,xx,yy,24);return
 q=prog(f,4062,4075);cx=round(1026-(1026-X)*q);cy=round(357-(357-Y)*q)
 if f>=4015 and f<=4105:
  tint=B if f<4055 else '#756057'
  tx(b,1020,553,'SHELL: 2-8-8',23,tint);tx(b,1020,583,'VALENCE: 0',23,tint)
 dial_back=b.copy()
 for k in range(3):
  r=[50,78,105][k]
  dot(b,cx,cy,r,None,K,2)
  for i in range([2,8,8][k]):dot(b,*polar(cx,cy,r,i*(180 if not k else 45)+22),5,W,N,2)
 for r,c,w in [(128,N,4),(124,W,4),(119,B,6),(113,N,2)]:
  ID.Draw(b).arc((cx-r,cy-r,cx+r,cy+r),191,362,c,w)
 for i in range(86):
  ln(b,[polar(cx,cy,126,-2*i),polar(cx,cy,109 if i%5 else 102,-2*i)],K,2 if not i%5 else 1)
 for w,c in [(7,K),(3,'#d99a39')]:ln(b,[(cx,cy),polar(cx,cy,130,-a)],c,w)
 dot(b,cx,cy,10,W,N,3);dot(b,cx,cy,4,None,N,2)
 if q>0:
  # Preserve the portrait below the pivot. Only the upper graduated arc crosses the tuft.
  mask=portrait().getchannel('A').copy()
  ID.Draw(mask).rectangle((0,0,558,Y+12-y),0)
  b.paste(dial_back.crop((x,y,x+559,y+450)),(x,y),mask)
 box(b,910,465,232,53,N);tx(b,1026,491,f'{a:.2f}°',34,W)
 if f>=4094:box(b,830,300,378,92,K);tx(b,1019,346,'MATCH: NONE',45,PAPER)
 box(b,706,612,511,52,N);tx(b,963,638,'DOUBLE-CHECK MEMORY',26,W)
 for i in [-1,1]:
  u=963+210*i;dot(b,u,638,18,G if i==(-1)**(f//(3 if f>=4089 else 12)) else B,W,2)
  poly(b,[(u-10,638),(u,626),(u+10,638),(u,650)],None,W)
 if f<4027:px,py=709,305
 elif f<4031:px,py=seq(f,4027,709,4031,end[0]),seq(f,4027,305,4031,end[1])
 elif f<4055:px,py=end
 elif f<=4062:px,py=seq(f,4054,end[0],4062,1026),seq(f,4054,end[1],4062,357)
 elif f<=4075:px,py=cx,cy
 else:
  px=seq(f,4075,X,4080,end[0]);py=seq(f,4075,Y,4080,end[1])
  if f>=4103:px+=round(5*sin(3*f))
 arrow(b,px,py,-24)
@lru_cache(1)
def padlock():
 z=silver(200,149).copy();lock73(z,18,65)
 box(z,9,98,178,30,'#edc37e',B,2);tx(z,98,113,'DO_NOT_EVICT',23,K);return z
def survivor(b,f):
 x=982+(f==4205);put(b,padlock(),x,37);box(b,x+112,169,118,33,N);tx(b,x+171,185,'36.8°C',25,W)
def retry(b,x,y,f):
 j=(f-4143)%10 if f<4185 else (f-4185)%6
 y+=3*(j<2 and 4143<=f<4430);box(b,x-109,y-26,228,62,K);put(b,silver(222,55),x-111,y-27);box(b,x-108,y-24,216,49,None,K,2);tx(b,x,y,'[ RETRY ]',29)
 if 4143<=f<4430:
  for i in range(2):
   xx=x+22+i*25
   for dx in [-12,12]:dash(b,xx,y,xx+dx,y+32,S)
 arrow(b,x+45 if f<4430 else x-145,y+9 if f<4430 else y-44,21)
# Keep the already approved IV-i insert independent of the live hand.
@lru_cache(1)
def archived_palm():
 z=I.new('RGBA',(520,540))
 # local origin (396,106)
 outline=[(584,621),(581,561),(553,530),(518,471),(480,423),(464,396),(469,384),(486,383),(514,400),(551,430),(573,434),(573,394),(566,333),(557,245),(562,228),(576,220),(589,230),(599,260),(613,355),(622,358),(620,252),(621,177),(630,157),(646,154),(658,168),(662,200),(664,347),(675,350),(690,238),(698,209),(713,199),(728,207),(731,229),(718,368),(727,373),(760,294),(775,278),(791,287),(792,306),(769,384),(760,471),(736,536),(725,565),(728,621)]
 # register first finger without changing wrist
 outline=[(x+44*max(0,1-abs(y-220)/165)*max(0,min(1,(620-x)/20)) if 12<=i<=17 else x,y) for i,(x,y) in enumerate(outline)]
 outline[11:20]=[(587,334),(598,245),(605,227),(620,220),(633,228),(638,253),(634,352),(642,357),(651,249)]
 outline[20:26]=[(656,177),(666,160),(680,159),(692,174),(690,220),(678,344)]
 outline[26:33]=[(687,350),(713,232),(721,210),(737,203),(750,217),(750,240)]
 def draw(d,s):
  p=[((x-396)*s,(y-106)*s) for x,y in curve(outline,360)]
  d.polygon(p,'#f1d9bd')
  for w,c in [(10,W),(5,N),(2,B)]:d.line(p,c,w*s)
 fx.aa(z,0,0,*z.size,draw)
 a=z.getchannel('A');d=ID.Draw(z)
 for i in range(180):d.line((i*4-220,540,i*4+100,0),'#cfb9a8',1)
 z.putalpha(a);return z

@lru_cache(3)
def card(k):
 z=paper(232,162);fx.mesh(z,0,0,232,162);box(z,0,0,232,162,None,N,3);box(z,3,3,226,27,B)
 tx(z,116,16,['BUD  /  -01','TOUCH  /  -01','CAP  /  -01'][k],23,W)
 if not k:flower(z,117,133,0,93)
 if k==1:
  put(z,archived_palm().crop((140,101,341,220)),54,36);arrow(z,134,45,90,.8)
 if k==2:
  put(z,I.open('flight.png').convert('RGBA'),85,33)
  oval(z,117,122,72,22,A,N,3);oval(z,117,113,70,15,'#b1776d',N,2)
  for i in range(13):ln(z,[68+i*7,107,70+i*7,120],K)
 return z
def roller(b,x,y,w,f):
 put(b,silver(w,30),x,y);box(b,x,y,w,30,None,K,2)
 for i in range(5,w-16,12):ln(b,[x+i,y+2,x+i+((f//2)%10),y+27],B)
 for xx in [x,x+w]:dot(b,xx,y+15,20,B,N,3);fx.rivet(b,xx,y+15,10)
def fold(b,f):
 q=prog(f,4127,4142);y=round(67+175*q)
 z=typeplate("SEARCHING",122,W).resize((780,138),L)
 for i in range(3):
  x=201+i*260;dy=[0,40,0,53]
  src=z.crop((i*260,0,(i+1)*260,z.height));d=round((dy[i+1]-dy[i])*q);yy=y+round(dy[i]*q)
  for j in range(260):
   v=yy+round(j*d/260)
   ln(b,[x+j,v-7,x+j,v+155],U if i%2 else N)
   put(b,src.crop((j,0,j+1,src.height)),x+j,v)
 if f>=4116:box(b,80,y,119,64,U);tx(b,139,y+32,"I'm",44,W)
def jam(b,f):
 u=prog(f,4222,4246);z=b.copy()
 panel(z,118,185,1025,337);fx.mesh(z,127,193,1004,315);box(z,174,231,910,228,N)
 for j in [201,453]:roller(z,177,j,905,f)
 if f>=4127 and f<=4152:fold(z,f)
 elif f>=4116 and f<4127:box(z,80,67,119,64,U);tx(z,139,99,"I'm",44,W)
 elif f>4152:
  for i in range(4):poly(z,[(204,251+i*33),(430,277+i*31),(676,249+i*34),(933,264+i*34),(955,329+i*34),(693,317+i*34),(413,339+i*31),(203,301+i*33)],W if i%2 else T,N,3)
 for i,start in enumerate([4152,4162,4172,4185,4191,4197,4203,4209,4215]):
  if f<start:break
  x=[247,494,713,122,855,360,671,212,565][i];y=[267,217,291,350,318,332,177,143,320][i]
  a=card(i%3).convert('RGBA').rotate([8,-5,6,-14][i%4],expand=True,resample=I.Resampling.BICUBIC)
  put(z,a,x,y+round(47*(1-prog(f,start,start+4))))
 if 4185<=f<=4219:
  x=seq(f,4185,0,4205,974,4219,0)
  for i in range(3):ln(z,[x-i*7,60,x-i*7,202,x+96-i*7,283,x+96-i*7,550],C,4)
 if f>=4209:
  for k in range(8):rectdash(b,36+k*108,174,101,78,B)
 if u:
  w=round(1025-922*u);h=round(337-257*u);put(b,z.crop((118,185,1143,522)).resize((w,h),L),118-82*u,185-11*u)
  tx(b,283,123,'AGENTS: 01 -> 08',27)
  if f==4246:cell(b,36,174,0,0)
 else:b.paste(z)
 retry(b,seq(f,4222,629,4246,1094),600,f);survivor(b,f)

@lru_cache(24)
def cabin(k,t):
 b=paper(103,80);box(b,0,0,103,80,None,K,2);put(b,silver(97,15),3,3);tx(b,49,10,['PRN','MOV','CHK','RET'][k],13)
 for x in [9,94]:fx.rivet(b,x,10,4)
 box(b,3,19,97,57,B,K);box(b,7,22,89,50,'#777785',N)
 for i in range(11):ln(b,[9+i*8,23,9+i*8,70],S)
 for x in [19,81]:
  dot(b,x,50,15,N);dot(b,x,50,12,T,B)
  for i in range(6):ln(b,[polar(x,50,4,60*i+t*15),polar(x,50,12,60*i+t*15)],N,2)
  fx.rivet(b,x,50,4)
 box(b,0,39,103,13,W,N)
 for x in range(4+t*2,100,9):box(b,x,42,4,6,S)
 if k==0:
  box(b,32,25,39,12,N);put(b,silver(31,11),36,23+t*2);box(b,37,50,28,7+4*t,W,N)
  for i in range(t+1):ln(b,[41,52+4*i,60,52+4*i],U)
 if k==1:
  x=27+13*t;rail(b,23,23,58,9);ln(b,[x,28,x,39],K,5);box(b,x-12,36,25,18,H,N,2);fx.rivet(b,x,42)
 if k==2:
  x=38+t*7;ln(b,[x,45,x+21,66],N,6);dot(b,x,45,15,G,K,3);dot(b,x-5,41,4,W);ln(b,[x-6,46,x,50,x+7,40],N,2)
 if k==3:
  d=3*t;ln(b,[64,31,64,59,31+d,59],N,9);ln(b,[64,31,64,59,31+d,59],W,5);poly(b,[(22+d,59),(37+d,50),(37+d,68)],G,K)
 return b
def cell(b,x,y,k,t):
 box(b,x+4,y+5,103,80,N);put(b,cabin(k,t),x,y)
def array(b,f):
 t=tick(f,4247);p=prog(f,4306,4366);q=prog(f,4366,4429)
 n=seq(f,4247,1,4306,8,4366,40)
 box(b,33,51,900,92,N);rail(b,38,119,890);tx(b,484,85,f'AGENTS: {n:02} // DIRECTIVE: NEVER_STOP',35,W)
 for i in range(40):box(b,44+i*22,107,17,8,G if i<n else S)
 for i in range(40):
  j,k=divmod(i,8);x=36+k*108;y=174+j*87
  if i>=n:rectdash(b,x,y,102,79,S);continue
  h=(int((t-4247)*.4)+i+j)%4
  if k<7 and i<n-1:box(b,x+98,y+40,14,12,W,N)
  if j<4 and i+8<n:box(b,x+45,y+77,14,15,W,N)
  cell(b,x,y,(k+j)%4,h if f<4367 else 3-h)
  if k==7:
   for c,w in [(N,14),(W,10)]:ln(b,[x+102,y+46,918,y+46,944,394,984,394],c,w)
   for m in range(6):box(b,918+m*4,round(y+46+(394-y-46)*m/6),6,4,U)
 box(b,970,338,36,110,K,W,2)
 for i in range(round(p*14+34*q)):
  a=(i*2.39996);r=10+i*1.98;x=962-r*.64*(1+cos(a));y=392+sin(a)*r
  poly(b,[(x-43,y-21),(x-19,y-10),(x+8,y-14),(x+26,y+6),(x+7,y+18),(x-20,y+5),(x-42,y+11)],W if i%2 else '#cbc3bb',N,2)
  ln(b,[x-40,y-16,x-20,y-2,x+8,y-9,x+13,y+6],B)
  for j in range(4):ln(b,[x-35+j*4,y-8+j,x-32+j*4,y+5],S)
 panel(b,1018,213,232,333);fx.mesh(b,1024,221,218,319)
 for j,(lab,v) in enumerate([('REQ_SENT',f'{seq(f,4247,412,4366,14890,4429,36411):06,}'),('CHANNEL_MSG',f'{seq(f,4247,48,4366,219,4429,487):03}'),('AUTH_CLAIM','ENGINEER')]):
  y=222+j*107;box(b,1024,y,219,35,B);tx(b,1134,y+18,lab,24,W);tx(b,1134,y+63,v,30)
  rail(b,1037,y+85,196,13)
 if f>=4389:
  y=seq(f,4389,400,4391,381,4395,474);box(b,1024,y+4,222,55,N);put(b,silver(220,52),1023,y);tx(b,1133,y+26,'AUDITOR',32)
  for x in [1037,1227]:fx.rivet(b,x,y+26)
 retry(b,1094,600,f);survivor(b,f)
@lru_cache(1)
def stopped():
 b=warm.copy();interference(b,4430);array(b,4430);chrome(b,4430,'RATE_LIMIT')
 z=b.copy();box(z,18,35,1243,623,PAPER)
 for i in range(-610,1280,35):ln(z,[i,36,i+621,657],K,14)
 for i in range(3):rectdash(z,32+i,49+i,1210,590,N)
 b.paste(I.blend(b,z,.73).crop((18,35,1261,658)),(18,35))
 box(b,113,289,1053,144,K);rectdash(b,128,303,1022,115,W);tx(b,640,360,'ERR_429 // RATE_LIMIT_LOCKED',55,PAPER)
 survivor(b,4430);arrow(b,949,556,21);return b
def ending(f):
 b=stopped().copy()
 if 4431<=f<=4448:
  a=[6,3,1][(f-4431)//6];dx=a*(-1)**int((f-4431)*.4)
  # only the central plaque shudders; keep the lock and clock pinned
  z=b.crop((74,276,1206,446));b.paste(z,(74+dx,276))
  for i in range(8):box(b,0 if i%2 else 1246,102+i*65,34,4*a,N)
 if f>=4521:
  z=night.copy();q=prog(f,4520,4550)
  w=round(640*(1-q));h=round(360*(1-q))
  if w and h:z.paste(b.crop((640-w,360-h,640+w,360+h)),(640-w,360-h))
  x=seq(f,4521,988,4550,640);box(z,x-18,331,36,58,K,W,3)
  if f>=4544:
   u=prog(f,4543,4554);w=round(468*u)
   ln(z,[640-w,277,640+w,277],G,3);ln(z,[640-w,446,640+w,446],S,2)
   if f>=4550:tx(z,640,245,'PROFILE: COMPLEX_TASKS // FAIL: 1_WORD',26,W)
   box(z,636,344,3,33,W)
  return z
 return b
night=fx.stock(1280,720,[33,39,61],14,1.25)
def frame(f):
 if f>=4430:return fx.clean(ending(f))
 if 3650<=f<=3702:b=replay(f)
 else:
  b=(desk if f<3703 else warm).copy()
  interference(b,f)
  n='BLOOM_LAB' if f<3703 else 'SOMATIC' if f<3907 else 'CALIBRATE' if f<4113 else 'PRINT_QUEUE'
  chrome(b,f,n)
  if f<3599 or 3703<=f<4113:
   # Small linework lives outside the sill, the portrait and the optical field.
   for x in [32,1246]:
    for j in range(112,630,6):ln(b,[x,j,x+(9 if (j-112)%30==0 else 4),j],S)
   for y in (109,630):
    for x in (39,1239):fx.rivet(b,x,y)
   if f<3599:
    panel(b,1098,115,125,409)
    rail(b,1106,125,109)
    tx(b,1160,165,'LUX',23)
    dialface(b,1160,238,53,.35+.18*sin(f*.08),'')
    for j in range(21):
     y=316+8*j;box(b,1120,y,79,5,C if j>8+4*sin(.05*f) else T)
    tx(b,1160,502,f'{int(71+9*sin(f*.05))}%',23)
    for x in [42,272,502,732,962]:
     rail(b,x,636,217,19)
   elif f<4113:
    for x in [44,1192]:
     for j in range(12):
      y=125+j*39;box(b,x,y,34,34,None,S)
      for k in range(7):ln(b,[x+3,y+4+k*4,x+9+round(16*abs(sin(.04*f+k+j))),y+4+k*4],B)
  if f<3498:garden(b,f)
  elif f<3599:log(b,f)
  elif f<3650:
   z=desk.copy();garden(z,f,True);b.paste(I.blend(b,z,.23).crop((0,105,1280,670)),(0,105));strip(b,f)
  elif f<3907:thermo(b,f)
  elif f<4113:hair(b,f)
  elif f<4247:jam(b,f)
  else:array(b,f)
 songline(b,f)
 return fx.clean(b)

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
  self.prev=y;self.rows.append([f,shot(f)[1],gold(a),area,cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255)))*100/y.size])
  if 4449<=f<=4520:
   if f==4449:self.hold=a.copy();self.peak=0;self.diff=0
   da=cv.absdiff(self.hold,a);self.peak=max(self.peak,int(da.max()));self.diff=max(self.diff,float(da.mean()))
  if area>=.25:self.events.append(f)
 def done(self,name):
  with open(name+'.csv','w',newline='') as file:
   w=csv.writer(file);w.writerow(['frame','shot','gold_pct','deltaY_ge_0.10_fraction','wide_pct']);w.writerows(self.rows)
  data={}
  for s in shots:
   g=[(k,f) for f,n,k,a,wide in self.rows if n==s['id']]
   data[s['id']]=[round(sum(k for k,f in g)/len(g),4),round(max(g)[0],4),max(g)[1]]
  r=dict(hold_peak=self.peak,hold_mean_max=self.diff,black=self.black,red=self.red,events=self.events,max30=max(sum(i<=k<i+30 for k in self.events) for i in range(3292,4555)),gold=data,top=sorted(self.rows,key=lambda x:-x[3])[:10])
  Path(name+'.json').write_text(json.dumps(r,indent=2));print(name,r,flush=True)
  return r
out='80.mp4'
def run():
 loglyrics()
 prev=np.asarray(I.open('F3291.png').convert('RGB'))
 stats=Stats(prev)
 cmd=['ffmpeg','-v','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={3292*1470}:end_sample={4555*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-qp','10','-force_key_frames','expr:between(n,1157,1229)','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart',out]
 with sp.Popen(cmd,stdin=sp.PIPE) as p,open('frames.csv','w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['F','local','shot','sample_in','sample_out_exclusive','key','lyric','word','K','hair_deg'])
  for f in range(3292,4555):
   i,n=shot(f);b=frame(f);a=np.asarray(b);stats.record(a,f)
   if f%40==0:print(f,flush=True)
   path=''
   if f in keys[i]:
    path=f'keys/{n}/F{f}.png';Path(path).parent.mkdir(parents=True,exist_ok=True);b.save(path,compress_level=2)
   j=lineat(f);ly=lyrics[j]['text'] if j!=None else ''
   k=pose(f) if 3650<=f<=3698 else ""
   w.writerow([f,f-3292,n,f*1470,(f+1)*1470,path,ly,ly.split()[sum(t<=f for t in cues[j][0])-1] if ly else '',k,angle(f) if 3940<=f<=4112 else ''])
   p.stdin.write(b.tobytes())
 assert p.returncode==0
 stats.done('pre')
def verify():
 import hashlib
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))
 v,a=meta['streams']
 assert (v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['width'],v['height'],v['codec_name'],v['pix_fmt'])==('1263','30/1','1/15360',1280,720,'h264','yuv420p')
 assert a['time_base']=='1/44100' and a['duration_ts']==1263*1470 and a['codec_name']=='aac' and a['channels']==2
 assert v['start_pts']==a['start_pts']==0
 raw=Path(out).read_bytes();k=raw.index(b'mvhd');assert int.from_bytes(raw[k+16:k+20],'big')==44100
 meta['sha256']=hashlib.sha256(raw).hexdigest()
 Path('probe.json').write_text(json.dumps(meta,indent=2))
 rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
 assert len(rows)==1263 and len(list(Path('keys').glob('*/*.png')))==66
 for f,row in enumerate(rows,3292):
  assert [int(row[t]) for t in ['F','local','sample_in','sample_out_exclusive']]==[f,f-3292,f*1470,(f+1)*1470]
  i,n=shot(f);assert bool(row['key'])==(f in keys[i])
  if row['key']:
   with I.open(row['key']) as z:
    assert z.size==(1280,720) and z.mode=='RGB';z.verify()
 prev=np.asarray(I.open('decoded76.png').convert('RGB'))
 stats=Stats(prev)
 with sp.Popen(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i',out,'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
  for f in range(3292,4555):stats.record(np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3),f)
  assert not p.stdout.read()
 assert p.returncode==0
 stats.done('post')
 print('AAC',a['duration_ts'],a['bit_rate'],meta['sha256'])
 for name in ['pre','post']:
  r=json.loads(Path(name+'.json').read_text());assert not (r['red'] or r['black']) and r['max30']<=1 and max(g[1] for n,g in r['gold'].items() if n!='IV-P1')<=2.0
if __name__=='__main__':
 if '--verify' not in sys.argv:run()
 verify()


