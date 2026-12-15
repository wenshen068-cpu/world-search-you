from base import *
cv.setNumThreads(1)
keys=[[3292,3310,3328,3354,3371,3394],[3402,3417,3432,3462,3476,3497],[3505,3514,3524,3539,3557,3598],[3599,3619,3628,3635,3641,3649],[3651,3664,3673,3680,3688,3699],[3703,3711,3718,3739,3780,3804],[3805,3824,3836,3840,3875,3906],[3907,3911,3936,3945,3980,4009],[4021,4034,4045,4055,4088,4094],[4136,4152,4184,4205,4222,4223],[4319,4369,4395,4427,4430,4554]]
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
 z=b.copy() if f>e else b
 if i==6 and j>=4:words=words[4:];j-=4;a=a[4:]
 size=26 if mem else 30
 width=lambda t:round(fx.font(size).getlength(t))
 prefix=lambda n:width(' '.join(words[:n])+(' ' if n else ''))
 y=701 if mem else 68
 x=48 if mem else 74
 last=x+prefix(j)+width(words[j]);m=last-round(width(words[j])*(1-prog(f,a[j]-1,a[j]+4)))
 # Mechanical connections run behind type. The film caption stays outside the aperture.
 if mem:
  box(z,34,686,last-14,32,'#c7bfc2');ln(z,[34,686,last+20,686],U,2)
  for k in range(41,last,14):box(z,k,715,7,3,B)
  if f>=3689:title(z,855,698+seq(f,3689,-4,3691,1,3693,0),"FOR ME",28,V)
 elif i==0:
  X,ny=node(f)
  ln(z,[(m,89),(m,111),(320,111),(320,ny-32),(X-14,ny),(X,ny)],C,2)
  for xx,yy in [(320,111),(320,ny-32),(X,ny)]:dot(z,xx,yy,5,W,C,2)
  for k in (-1,1):leaf(z,m,111,21,-1.57+k*1.15,C,.19)
 elif i==1:
  flex=seq(f,3402,0,3416,14,3429,14,3434,-6,3443,0,3453,0,3458,6,3464,3,3475,15)
  def bend(xx):return round(flex*exp(-((xx-512)/134)**2))
  for u in range(52,715,5):
   v=91+bend(u);box(z,u,v,5,12,B);ln(z,[u,v,u,v+4+5*(u%25==2)],W)
  tx0=seq(f,3402,541,3444,541,3445,620,3462,961)
  if f<3429 or f>=3445:
   ln(z,[m,104+bend(m),m,124,tx0,124,tx0,196 if f<3429 else seq(f,3445,280,3462,322)],B,2)
  rail(z,m-14,88+bend(m),30,16)
 elif i==2:
  # The rare event punches through the fifth register, above the thumbnail rail.
  ox=round(999-759*prog(f,3497,3514))+(round(2*sin(f*2)) if 3554<=f<=3568 else 0)
  ln(z,[m,85,m,107,ox-14,107,ox-14,seq(f,3506,350,3514,150,3551,150,3560,318),ox,seq(f,3506,350,3514,150,3551,150,3560,318)],C,2)
  if f>=3560:
   box(z,ox+11,303,667,30,C);tx(z,ox+296,318,'RARE  /  01  /  0.04%',23,W)
   for k in range(8):box(z,ox+593+9*k,310,5,16,G if f>=3560+k else B)
   ln(z,[ox-14,318,ox+20,318],G,3)
 elif i==3:
  X=seq(f,3626,1066,3638,214);v=round(176-20*prog(f,3642,3648))
  rail(z,93,100,1094,12)
  ln(z,[m,83,m,105,X,105,X,v],U,3)
  for dx in [-1,1]:
   for k in range(5):box(z,X+dx*(104+k*7),v-13,4,11,C if k<3 else S)
  if f>=3631:title(z,X,v-21,'PERFECT',40,Y)
 elif i==4:
  u=prog(f,3708,3718);v=round(36*(1-u))
  for k in range(5):
   leaf(z,52,89,26,-pi+k*.66+u*.35,V if k%2 else W,.2)
  ln(z,[52,91,52,103,m,103,m,85],U,3)
  if f>=3724:
   ln(z,[52,103,96,103,96,584,522,584],R,2)
   dash(z,522,584,681,584,R)
   dot(z,96,584,6,W,B,2)
   for t in (3735,3750):
    if t<=f<t+13:dot(z,96+round((m-96)*prog(f,t,t+12)),103,5,G,N)
 elif i==5:
  # Mercury rail retains the peak as the thermometer withdraws.
  v=seq(f,3812,431,3835,223)
  if f<3850:ln(z,[199,v,182,v,182,204,117,204,117,103],C,2)
  ln(z,[117,103,m,103,m,84],B,6)
  ln(z,[117,103,m,103,m,84],G if f>=3835 else R,3)
  for u in range(117,m,9):ln(z,[u,106,u,109+4*(u%45==0)],K)
  dot(z,m,103,6,W,C,2)
 elif i==6:
  if f<3962:
   for u in range(62,last+16,7):
    for v in (43,92,100):dot(z,u,v,1+int(u>m)+int(abs(sin(.02*u))>.7),W,B)
   ln(z,[m+7,41,m-3,96],C,3)
  else:
   for u in range(56,last+21,7):
    dy=round(8*sin((u-last)/72)*sin(pi*prog(f,3981,4005)))
    ln(z,[u,90+dy,u+4,101+dy],U,2)
 elif i==7:
  # External angle comparator follows the same spindle as the dragged instrument.
  r=angle(f);X=964;Y0=93
  for k in range(46):
   ln(z,[polar(X,Y0,74,-k),polar(X,Y0,62 if k%5==0 else 69,-k)],B)
  ln(z,[(m,89),(m,105),(X,105),(X,Y0),polar(X,Y0,70,-r)],C,3)
  dot(z,X,Y0,6,W,N,2)
  if f>=4043:title(z,800,62+round((r-24)*.4),'PERFECT',42,W)
  if f>=4101:title(z,1114,140+seq(f,4101,-15,4103,3,4105,0),'FOR ME',46,V)
 for n,word in enumerate(words[:j+1]):
  u=x+prefix(n);v=width(word);active=n==j;cy=y
  if i==1:cy+=bend(u+v//2)
  if i==4:cy+=round((1-prog(f,3709,3718))*12*(-1)**n)
  if mem:
   if active:box(z,u-4,687,v+8,27,U)
   fx.text(z,u,cy,word,size,W if active else K,False);continue
  dark=i in (1,3,5,7)
  bg,fg=(B,W) if dark else (W,N)
  if i==0:bg,fg=(C,W) if active else ('#d8e8d9',K)
  if i==2:bg,fg=(C,W) if n==5 else (W,K)
  if i==5 and n==4:bg,fg=('#ffd7b8',N)
  if i==6:bg='#d4e6eb' if f<3962 else '#ecdfff'
  if i==7 and n==3:bg=U
  plate=I.new('RGBA',(v+16,44))
  corners=[(0,1),(v+8,1),(v+15,8),(v+15,42),(6,42),(0,36)]
  poly(plate,corners,bg,N,2)
  ln(plate,[4,39,v+11,39],(H if dark else U) if active else S,3 if active else 1)
  if i==2:
   for k in range(5,v+11,9):box(plate,k,4,4,2,T)
  if i==4:ln(plate,[2,4,6,4,6,34,2,34],V,2)
  tx(plate,v//2+8,21,word,size,fg)
  if i==6 and n==3 and f>=3982:
   plate=plate.rotate(-8*sin(pi*prog(f,3981,4005)),expand=True,resample=I.Resampling.BICUBIC)
  put(z,plate,u+v/2-plate.width/2,cy-plate.height/2)
 if f>e:b.paste(I.blend(b,z,(e+3-f)/3))
def breeze(f):
 return 6*sin(pi*prog(f,3343,3366))
def node(f):
 if f<3310:return 461,round(499-126*prog(tick(f,3292),3292,3310))
 a=radians(breeze(f));return curve([(460,457),(448,404.2),(467+70.4*sin(a),346.12),(460+176*sin(a),457-176*cos(a)+.6*breeze(f))])[17]
def wind(b,f):
 t=f-3339
 for k,(lag,span,speed,dy,level) in enumerate([(0,152,19,-8,-67),(3,92,21,2,-51),(1,197,17,11,48),(6,118,20,-3,61),(9,67,23,19,39),(4,54,16,-13,-86),(8,159,18,6,-57)]):
  lead=269+speed*(t-lag+1);end=min(647,lead);start=max(269,lead-span)
  if end<=start:continue
  def pt(x):
   s=(x-269)/380;return x,279+dy-42*s+9*sin(6*s+.5*k)+level*exp(-((x-470)/74)**2)+3*sin(s*13-t*.24)
  for j in range(start,end,3):
   if (j-start+11*k)%53<5 or (k>=4 and (j-start)%17<6):continue
   ln(b,[pt(j),pt(min(end,j+4))],C if k<3 else S,1+int(k<3 and .23<(j-start)/span<.61))
  if end<640:dot(b,*pt(end),2,G,C)
 for k in range(12):
  h=round(13*breeze(f)/6);ln(b,[272+k*5,314,272+k*5,310-(k%3==0)*5],C if k<h else S,2)
 ln(b,[272,318,272+round(56*breeze(f)/6),318],C,3)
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
  r=breeze(f);wind(b,f)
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
  for j in [8,17,24]:leaf(b,*p[j],62*t,(-.57 if j==17 else -2.6)+(.105*sin((f-3345)*.72+j*.12)*sin(pi*prog(f,3345,3370)) if not mem else 0),C,.19)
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
# 460 / 1024 isotropic projection, source index apex (380,112).
def project(x,y):return (449+round(x*460/1024),170+round(y*460/1024))
tips=[(204,432),(380,112),(500,41),(702,99),(808,247)]
@lru_cache(2)
def palm(etched=True):
 import hashlib
 assert hashlib.sha256(Path('raw.png').read_bytes()).hexdigest()=='979c44516995314706379883d0b2b69778662c4f181c69c74d8f9aee86e2ee5a'
 src=np.array(I.open('raw.png').convert('RGB'))
 contour=max(cv.findContours(cv.inRange(src,(0,0,0),(248,241,240)),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0],key=cv.contourArea)
 mask=cv.drawContours(np.zeros((1024,1024),'uint8'),[contour],0,255,-1)
 assert mask[112,380] and mask[990,440] and not mask[340,452]
 z=I.fromarray(src);d=ID.Draw(z,'RGBA')
 def stroke(points,w=2,c='#744454'):
  d.line(curve(points,65),c,w,joint='curve')
 if etched:
  # Pairs of flexion creases at each joint. Local tangent follows the original axis.
  for x,y,sl,w in [(385,205,-.10,21),(393,308,-.16,25),(501,168,.02,21),(502,279,.03,28),(678,198,.31,21),(643,311,.32,24),(777,329,.46,16),(738,405,.52,18),(232,502,-.76,21),(278,582,-.63,25)]:
   for j in [0,7]:
    r=w-j
    stroke([(x-r,y-r*sl+j),(x-5,y+4+j),(x+r,y+r*sl+j)],3 if not j else 2)
   for j in range(5):
    stroke([(x+w-7+j*3,y+sl*w-13),(x+w-14+j*3,y+sl*w-4)],2,R)
  for pts in [[(351,566),(397,586),(452,660),(471,771),(453,826)],[(373,489),(465,512),(564,557),(682,575)],[(416,458),(517,480),(642,482),(725,515)],[(379,850),(475,877),(571,880),(647,862)],[(408,898),(484,903),(602,893)],[(671,462),(651,490),(632,494)],[(456,422),(445,441),(445,455)]]:
   stroke(pts,3);stroke([(x+6,y+7) for x,y in pts[1:]],2,R)
  for i in range(18):
   stroke([(292+i*5,648+i*6),(323+i*6,727+i*4),(391+i*3,798+i*2)],2,'#b27469')
   stroke([(597+i*6,786-i*3),(643+i*5,704-i*4),(656+i*5,636-i*5)],2,'#ae756b')
  for k,(x,y) in enumerate(tips):
   for j in range(4):
    a=[.55,.12,0,-.31,-.42][k]
    stroke([(x+15+j*4,y+31),(x+19+55*a+j*4,y+62),(x+22+87*a+j*4,y+90-j*5)],2,R)
  for i in range(-800,1024,10):d.line((i,1024,i+630,0),(124,64,73,25),2)
 z.putalpha(I.fromarray(mask));return z.resize((460,460),L)
paths=[
 [(500,920),(462,802),(385,674),(275,555),(210,452)],
 [(510,920),(502,787),(451,611),(409,445),(391,300),(380,127)],
 [(530,920),(533,747),(523,574),(504,417),(501,268),(501,56)],
 [(549,920),(562,759),(596,562),(621,385),(668,227),(702,114)],
 [(568,920),(604,778),(670,609),(704,476),(764,358),(804,263)]]
@lru_cache(1)
def channels():
 from scipy.interpolate import PchipInterpolator
 return [[project(*v) for v in PchipInterpolator(range(len(p)),p)(np.linspace(0,len(p)-1,128))] for p in paths]
def thermo(b,f):
 if f<3718:
  for i,(x,y) in enumerate(tips):
   t=prog(f,3702,3718);xx,yy=project(x,y)
   u=round(685+(1-t)*135*cos(i*1.26));v=round(473+(1-t)*124*sin(i*1.26))
   leaf(b,u,v,125+(hypot(xx-u,yy-v)-125)*t,atan2(yy-v,xx-u)+(1-t)*1.38,U if i%2 else W,.17-.10*t)
 else:
  z=palm(False).copy();height=round(460*prog(tick(f,3723),3722,3757))
  if height:z.paste(palm().crop((0,460-height,460,460)),(0,460-height))
  put(b,z,449,170)
  if f>=3724:
   for k in (3735,3750):
    if k<=f<k+14:dot(b,687,583,10+(f-k)*2,None,W,2)
   dot(b,687,583,14,Y,N,3);dot(b,687,583,6,W)
  if f>=3805:
   under=b.crop((449,170,909,630))
   for i,p in enumerate(channels()):
    n=seq(f,3805,1,3834,128)
    pipe(b,p,9)
    if n>1:ln(b,p[:n],'#ffcb64',5);ln(b,p[:n],W,2)
    for j in (27,57,91,114):
     dot(b,*p[j],5,N);dot(b,*p[j],3,Y if n>j else G)
    dot(b,*p[n-1],4,W,N)
    if n==128:dot(b,*p[22+(f*3+i*19)%99],3,W,R)
   # Protect the source contour and interdigital gaps.
   b.paste(I.composite(b.crop((449,170,909,630)),under,palm().getchannel('A')),(449,170))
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
 if 3836<=f<=3845:
  # Local catch in the four-pixel gap. Independent of the upper readout.
  h=seq(f,3836,14,3838,21,3845,5)
  ln(b,[618,220-h,618,220],C,2)
  for xx in (601,606,611):ln(b,[xx,203,xx+4,209],U,2)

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
 z=I.open('side.png').convert('RGBA')
 original=z.getchannel('A')
 for top,bot,tip,ty,bow in [(586,755,1268,520,141),(776,890,1300,699,95),(890,1024,1241,851,70)]:
  for i in range(1,17):
   u=i/18;v=top+(bot-top)*u;d=bow*(.34+.36*u)
   t=np.linspace(0,.76+.16*sin(i),64)[:,None]
   a=(1-t)**3*[1023,v]+3*(1-t)**2*t*[1118,v+d]+3*(1-t)*t*t*[tip-22,ty+bow*(.65+.67*u)]+t**3*[tip,ty]
   ln(z,[(989,v+48-.34*d),(1014,v+48-.1*d)]+list(map(tuple,a+[0,48])),'#8d32ac' if i%5 else '#f8a9ff',2)
 z.putalpha(original)
 return z.resize((559,450),L)
def sprig(f,X,Y):
 # Root embedded in the upper curl. Flex in the belly leads the flyaway tips.
 a=angle(f);end=polar(X,Y,166,-a)
 delay=(angle(f-2)-a)*min(1,abs(angle(f-1)-a)/2) if f<4049 else 0
 lift=min(1,a/27);swing=sin(pi*prog(f,4009,4021))
 z=I.new('RGBA',(250,206))
 def paint(d,s):
  def xy(p):return list(map(tuple,np.round((p+[28,169])*s).astype(int)))
  def tuft(start,c1,c2,dest,width,color,phase):
   t=np.linspace(0,1,85)[:,None]
   mid=(1-t)**3*start+3*(1-t)**2*t*c1+3*(1-t)*t*t*c2+t**3*dest
   diff=np.gradient(mid,axis=0);normal=diff[:,::-1]*[-1,1]/np.linalg.norm(diff,axis=1)[:,None]
   r=width*(1-t)**.77*(.69+.41*np.sin(t*5+phase))
   left=mid+normal*r;right=mid-normal*r*.69
   d.polygon(xy(np.vstack((left,right[::-1]))),color)
   for edge in (left,right):d.line(xy(edge),'#231034',round(1.6*s),joint='curve')
   for i in range(1,7):
    h=i/7;path=left*h+right*(1-h)
    d.line(xy(path[i:52+i*4]),'#7e309c' if i%4 else '#f6aaff',max(1,round(.8*s)))
    if i<5:d.line(xy(path[21+i:27+i*2]),'#f5c8ff',s)
  dx,dy=end[0]-X,end[1]-Y
  crest=-13-66*lift+21*swing
  tuft([-6,11],[30,crest*.6],[91,dy*.48-41*lift],[dx-20,dy*.77+9-delay],6,'#a04bd9',.4)
  tuft([-10,9],[22,crest],[dx-32,dy-57*lift-8-delay],[dx,dy],10,'#c972f6',.2)
  tuft([-4,8],[22,crest-20*lift],[74,dy-22*lift-8],[dx-28,dy-2-14*lift-delay],4,'#df99ff',.86)
  tuft([1,11],[44,crest*.42],[81,dy*.62+4],[dx-39,dy*.42+10-delay],3,'#bd77fb',.9)
 fx.aa(z,0,0,*z.size,paint)
 return z,end
def interference(b,f):
 if f<4010:return
 t=tick(f);p=prog(t,4113,4220)
 a=radians(5.2 if f>=4113 else .8+abs(31.8-angle(t))*.076+4.4*prog(t,4102,4112))
 g=round(15-6*p);d=ID.Draw(b,'RGBA')
 for i in range(-200,1400,g):
  d.line((i,34,i,669),(51,39,56,15),round(.44*g))
  x=i+(t//3)%g;d.line((x,34,x-635*tan(a),669),(51,39,56,19),round(.44*g))
def hair(b,f):
 t=prog(f,3906,3944);y=round(672-488*t);x=273;X=x+253;Y=y+79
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
 a=angle(f);strand,end=sprig(f,X,Y)
 def draw_hair():
  if Y-169<608:put(b,strand.crop((0,0,250,min(206,608-Y+169))),X-28,Y-169)
 draw_hair()
 if f<3963:glass(b,f)
 if 3958<=f<4010:
  box(b,66,196,223,44,B);tx(b,177,218,'HAIR: UNRULY',25,W)
  dash(b,289,217,354,217,U)
 if 3963<=f<=4032:
  m=seq(tick(f,3963),3963,1280,3998,X+3,4010,X+3,4021,X+172,4032,1290)
  j=seq(f,3998,Y-146,4009,Y-110,4021,Y-74)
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
  draw_hair()
 box(b,910,465,232,53,N);tx(b,1026,491,f'{a:.2f}°',34,W)
 if f>=4094:box(b,830,300,378,92,K);tx(b,1019,346,'MATCH: NONE',45,PAPER)
 box(b,706,612,511,52,N);tx(b,963,638,'DOUBLE-CHECK MEMORY',26,W)
 for i in [-1,1]:
  u=963+210*i;dot(b,u,638,18,G if i==(-1)**(f//(3 if f>=4089 else 12)) else B,W,2)
  poly(b,[(u-10,638),(u,626),(u+10,638),(u,650)],None,W)
 if f<4027:px,py=709,305
 elif f<4029:px,py=seq(f,4027,709,4029,end[0]),seq(f,4027,305,4029,end[1])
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
cardnames=['BUD','TOUCH','CAP','LATCH','HEAT','CURL','FILM','MIST','COMB']
@lru_cache(9)
def card(k):
 z=paper(230,152);fx.mesh(z,0,0,230,152)
 for j,c in enumerate([N,W,B]):box(z,j,j,230-2*j,152-2*j,None,c)
 box(z,5,5,220,31,[B,U,C][k//3])
 tx(z,110,20,cardnames[k]+(' / -01' if k<3 else ' / 0'+str(k+1)),24,W)
 for x in (14,215):fx.rivet(z,x,20,5)
 if k==0:
  ln(z,[115,129,115,147],C,5);flower(z,115,133,0,87)
 elif k==1:
  hand=palm().crop((65,10,380,460)).resize((74,105),L)
  put(z,hand,95,39);arrow(z,115,48,90,.77)
 elif k==2:
  put(z,I.open('flight.png').convert('RGBA'),84,39)
  oval(z,117,123,72,20,A,N,3);oval(z,117,116,70,12,'#b1776d',N,2)
  for i in range(13):ln(z,[68+i*7,109,70+i*7,121],K)
 elif k==3:
  put(z,window.crop((160,230,245,330)),30,41)
  dot(z,80,94,22,T,N,3)
  for w,c in [(18,N),(13,S),(5,W)]:ln(z,[80,94,180,70],c,w)
  for x,y in [(80,94),(180,70)]:fx.rivet(z,x,y)
 elif k==4:
  dialface(z,66,92,50,1);tx(z,165,91,'36.8°C',25);rail(z,124,114,84,14)
 elif k==5:
  put(z,sprig(4009,0,0)[0].crop((7,40,214,190)).resize((145,103),L),37,40)
  ln(z,[56,133,200,133],B,2);tx(z,150,111,'31.80°',23)
 elif k==6:
  for j in range(3):
   x=12+j*69;box(z,x,50,68,86,N);box(z,x+4,61,60,64,W);flower(z,x+34,102,2+j,29)
   for i in range(5):box(z,x+8+i*11,53,6,4,W);box(z,x+8+i*11,129,6,4,W)
 elif k==7:
  put(z,silver(190,87),20,49);box(z,25,54,180,77,None,B,2)
  for x in range(33,199,8):
   for y in range(61,129,8):
    if abs(y-92-12*sin(x/33))>9:dot(z,x,y,3,W,B)
  arrow(z,146,80,-21,.8)
 else:
  for x in range(34,200,13):poly(z,[(x,73),(x+8,73),(x+2,135)],S,K,2)
  rail(z,24,53,182,24);fx.rivet(z,36,66);fx.rivet(z,191,66)
 for i in range(10):box(z,9,44+i*10,4,5,B)
 return z.convert('RGBA')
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
starts=[4152,4162,4172,4185,4191,4197,4203,4209,4215]
def rack(i,f):
 row=[1,0,2][i//3];col=i%3
 travel=prog(f,starts[i]-1,starts[i]+5)
 pack=prog(f,4215,4222)
 x=round(580+(col-1)*(284-40*pack))
 y=round(348+(row-1)*(147-10*pack)+(1-travel)*(162 if i==0 else (47 if i<3 else (1-row)*38)))
 w=round((.23+.77*travel)*((252-51*prog(f,4177,4187)) if i<3 else 201))
 h=round(152*w/230)
 rot=[4,-3,5,-3,2,-2,3,-4,2][i]*(1-pack)
 return x,y,w,h,rot
def scan(b,f,rects):
 x=seq(f,4185,145,4205,981,4207,934,4219,145)
 back=f>4205
 if f<=4205:
  rail(b,130,111,x-109,19)
 else:rail(b,130,111,851,19)
 # The optical mask excludes all printed areas. Corner brackets and edge LEDs latch separately.
 z=b.copy()
 for j in range(5):
  u=x+(-1 if not back else 1)*j*8
  if u>980:continue
  for y in range(136,561,7):
   if j and (y//7+j)%3==0:continue
   ln(z,[u,y,u-3,y+5],G if j<2 else S,2)
  if not j and not back:
   for w,c in [(7,B),(4,G),(1,W)]:ln(z,[u,126,u,561],c,w)
   for y in range(142,558,12):ln(z,[u,y,u+(13 if y%60==22 else 6),y],C,2)
 for i,(l,t,r,d) in enumerate(rects):
  z.paste(b.crop((l,t,r,d)),(l,t))
  if (x>=l or back) and f>=starts[i]+2:
   ln(z,[l-5,t+19,l-5,t-3,l+19,t-3],C,3)
   dot(z,l-5,t-3,4,G,N)
   box(z,154+i*37,87,28,10,G,N)
 b.paste(z)
 if not back:
  put(b,silver(49,28),min(x-24,932),105)
  for v in (-12,12):fx.rivet(b,min(x,956)+v,118)
  poly(b,[(x-10,132),(x+10,132),(x,143)],G,N)
 if 4203<=f<=4210:
  for j in range(4):
   d=8+j*7+abs(4205-f)*3;ln(b,[980-d,65,979-d//2,81,980-d,97],C,2)
def jam(b,f):
 u=prog(f,4222,4246);z=b.copy()
 panel(z,118,185,1025,337);fx.mesh(z,127,193,1004,315);box(z,174,231,910,228,N)
 for j in [201,453]:roller(z,177,j,905,f)
 if 4116<=f<4127:box(z,80,67,119,64,U);tx(z,139,99,"I'm",44,W)
 if 4127<=f<=4152:
  overlay=z.copy();fold(overlay,f)
  z=I.blend(z,overlay,[1,.74,.46][max(0,f-4150)])
 if f>=4152:
  n=sum(f>=t for t in starts)
  if f>=4153:
   for j in range(3):
    x=296+284*j;rail(z,x-8,160,17,374)
    for yy in (180,504):fx.rivet(z,x,yy)
  box(z,534,51,376,49,N);tx(z,722,76,f'RETRY // {n:02} OF 09',26,W)
  for j in range(9):box(z,154+j*37,87,28,10,H if j<n else S,N)
  rects=[]
  for i in range(n):
   x,y,w,h,rot=rack(i,f)
   if f==4152:x,y=296,496
   a=card(i).resize((w,h),L).rotate(rot,expand=True,resample=I.Resampling.BICUBIC)
   l=x-a.width//2;t=y-a.height//2
   assert 92<=l and t>=116 and l+a.width+7<=1160 and t+a.height+7<=580,(i,f,l,t)
   rects.append((l,t,l+a.width,t+a.height))
   z.paste(N,(l+5,t+6,l+5+a.width,t+6+a.height),a.getchannel('A'));put(z,a,l,t)
  if 4185<=f<=4219:scan(z,f,rects)
 if f>=4209:
  for k in range(8):rectdash(b,36+k*108,174,101,78,B)
 if u:
  w=round(1068-965*u);h=round(464-384*u)
  put(b,z.crop((92,116,1160,580)).resize((w,h),L),92-56*u,116+58*u)
  if f>=4228:tx(b,283,83,'AGENTS: 01 -> 08',27)
  if f==4246:cell(b,36,174,0,0)
 else:
  b.paste(z)
  if f>=4209:
   for k in range(8):rectdash(b,36+k*108,136,101,10,B)
 retry(b,seq(f,4222,629,4246,1094),606,f);survivor(b,f)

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
pressure_beats=(4369,4382,4395,4401,4414,4427)
def drive(f):
 return sum(prog(f,k-3,k) for k in pressure_beats)
def outlet(b,f,n):
 load=drive(f);jam=prog(f,4318,4366)
 knock=sum(max(0,1-abs(f-k)/4) for k in pressure_beats)
 phase=round((min(f,4427)-4247)*3+load*17)
 # One punched strip first, then five live feeds terminating at the same nip.
 for j in (0,1,2,3,4):
  if n<8*(j+1):continue
  y=220+j*87
  p=[(893,y),(909,y),(943,394),(984,394)]
  for c,w in [(N,17),(S,14),(W,12)]:ln(b,p,c,w)
  for i in range(12):
   t=((i+(phase%20)/20)/12)
   x=909+34*t;v=y+(394-y)*t
   if abs(v-394)>14:ln(b,[x-4,v,x+4,v],B,2)
  dot(b,907,y,10,B,N,2)
  for k in range(4):ln(b,[(907,y),polar(907,y,8,phase*4+90*k)],W,2)
  fx.rivet(b,907,y,3)
  if j==0 and f<4319:
   t=prog(f,4302,4314);x=round(906+36*t+43*prog(f,4314,4318));v=round(y+(394-y)*t)
   box(b,x-11,v-15,23,30,C,N,2);tx(b,x,v,'A',24,W)
 # Latched aperture, belt continues behind the jaws.
 put(b,silver(57,148),956,320);box(b,956,320,57,148,None,K,2)
 for y in (331,456):
  for x in (965,1003):fx.rivet(b,x,y,5)
 for y in (348,439):
  dot(b,984,y,15,N);dot(b,984,y,12,T)
  for k in range(6):ln(b,[polar(984,y,4,k*60+phase*3),polar(984,y,11,k*60+phase*3)],K,2)
  fx.rivet(b,984,y,4)
 gap=round(27-3.7*load-2*knock)
 box(b,962,365,45,59,K,W,2)
 if 4318<=f<=4328:
  box(b,969,374,31,40,W);tx(b,984,394,'A',32,K)
 if f>=4321:
  dot(b,984,299,15,C if f<4331 else N,W,2)
  if f<4331:ln(b,[976,299,982,305,993,292],W,3)
  else:ln(b,[978,299,990,299],H,3)
 if f>=4329:
  # A continuous fanfold. Rear facets advance upstream while its head stays pinned.
  length=round(25+jam*36+load*16)
  count=2+round(jam*4+load*1.65)
  for j in range(1+round(jam*2)):
   pts=[];span=length-j*10
   for k in range(count+1):
    u=k/count
    amp=(6+jam*9+load*4+knock*3)*sin(pi*u)**.6
    v=394+(j-1)*u*(11+load*6)*jam+(-1)**(k+j)*amp*(.77+.19*cos(k*1.7+j))
    pts.append((round(973-span*u),round(v)))
   for k in reversed(range(count)):
    (x,y),(r,v)=pts[k:k+2]
    h=16+3*j;d=3*(-1)**k
    poly(b,[(x,y-h),(r,v-h+d),(r,v+h+d),(x,y+h)],W if (k+j)%2 else '#b2a9b1',N,2)
    for a in [-8,-4,5]:ln(b,[x-1,y+a,r+1,v+a+d],S)
    ln(b,[x-2,y-h+1,x-2,y+h-1],H if k%2 else W,2)
  box(b,952,382,23,24,W,N,2);ln(b,[958,386,971,386,971,402,958,402],U,3)
  if f>=4369:
   for j in range(3):
    x=946-round(load*21)-j*16
    ln(b,[x+9,384,x,394,x+9,404],C,4)
  if f>=4427:
   for j in [-1,1]:
    for i in range(3):ln(b,[954,394+17*j,935-8*i,394+j*(36+9*i)],K,2)
 for sign in [-1,1]:
  y=394+gap if sign==1 else 365
  h=29-gap
  put(b,silver(41,h),964,y);box(b,964,y,41,h,None,N)
  if h>8:
   for i in range(967,998,6):ln(b,[i,y+2,i+4,y+h-2],B)
def array(b,f):
 t=tick(f,4247);p=prog(f,4306,4366);q=prog(f,4366,4429)
 n=seq(f,4247,1,4306,8,4366,40)
 box(b,33,51,900,92,N);rail(b,38,119,890);tx(b,484,85,f'AGENTS: {n:02} // DIRECTIVE: NEVER_STOP',35,W)
 for i in range(40):box(b,44+i*22,107,17,8,G if i<n else S)
 for i in range(40):
  j,k=divmod(i,8);x=36+k*108;y=174+j*87
  if i>=n:rectdash(b,x,y,102,79,S);continue
  h=(int((min(t,4427)-4247)*.4)+i+j+round(drive(f)*3))%4
  if k<7 and i<n-1:box(b,x+98,y+40,14,12,W,N)
  if j<4 and i+8<n:box(b,x+45,y+77,14,15,W,N)
  cell(b,x,y,(k+j)%4,h if f<4367 else 3-h)
 outlet(b,f,n)
 panel(b,1018,213,232,333);fx.mesh(b,1024,221,218,319)
 for j,(lab,v) in enumerate([('REQ_SENT',f'{seq(f,4247,412,4366,14890,4429,36411):06,}'),('CHANNEL_MSG',f'{seq(f,4247,48,4366,219,4429,487):03}'),('AUTH_CLAIM','ENGINEER')]):
  y=222+j*107;box(b,1024,y,219,35,B);tx(b,1134,y+18,lab,24,W);tx(b,1134,y+63,v,30)
  rail(b,1037,y+85,196,13)
 if f>=4389:
  y=seq(f,4389,400,4391,381,4395,474);box(b,1024,y+4,222,55,N);put(b,silver(220,52),1023,y);tx(b,1133,y+26,'AUDITOR',32)
  for x in [1037,1227]:fx.rivet(b,x,y+26)
 retry(b,1094,600,f);survivor(b,f)
@lru_cache(1)
def crash():
 b=warm.copy();interference(b,4430);array(b,4430);chrome(b,4430,'RATE_LIMIT')
 return b
@lru_cache(16)
def seals(dx):
 b=crash().copy();z=b.copy();box(z,18,35,1243,623,PAPER)
 for i in range(-650,1310,35):ln(z,[i+dx,36,i+621+dx,657],K,14)
 for i in range(3):rectdash(z,32+i-dx,49+i,1210,590,N)
 b.paste(I.blend(b,z,.73).crop((18,35,1261,658)),(18,35))
 return b
@lru_cache(32)
def alarm(f):
 a=[6,3,1][(f-4431)//6] if 4431<=f<=4448 else 0
 dx=a*(-1)**int((f-4431)*.4)
 b=seals(0).copy()
 if dx:
  for y in [48,596]:b.paste(seals(round(-dx*.48)).crop((26,y,1254,y+54)),(26,y))
 u=prog(f,4429,4436)
 left=round(113+58*(1-u))+dx;right=1166+dx
 box(b,left+6,296,right-left,144,B)
 box(b,left,289,right-left,144,K)
 rectdash(b,left+11,300,right-left-22,121,W)
 tx(b,640+dx+round(38*(1-u)),360,'ERR_429 // RATE_LIMIT_LOCKED',55,PAPER)
 for sign in (-1,1):
  y=360+sign*77
  span=round(1054*prog(f,4429,4438))
  rail(b,1167-span,y-5,span,12)
  for x in (left+25,right-25):fx.rivet(b,x,y,6)
 if f<=4448:
  for i in range(8):box(b,0 if i%2 else 1246,102+i*65,34,max(1,4*a),N)
  for j in range(3):
   x=984-round((f-4430)*43)-j*20
   for y in [276,445]:ln(b,[x+8,y-6,x,y,x+8,y+6],C,4)
  if 4437<=f<=4443:
   d=round(20*(1-abs(f-4440)/4))
   for x in [140,1140]:box(b,x-12,430,24,d,N);fx.rivet(b,x,427+d)
 survivor(b,4430);arrow(b,949,556,21);return b
def ending(f):
 if f<=4520:return alarm(min(f,4449)).copy()
 z=night.copy()
 if f<4545:
  b=alarm(4449)
  # Strip away border, outer rows, then centre. The aperture travels independently.
  h=seq(f,4521,354,4525,296,4534,188,4540,81,4544,0)
  w=seq(f,4521,634,4525,574,4534,407,4540,288,4544,0)
  for j in range(-8,9):
   u=640+78*j;v=max(0,h-round(abs(j)*5*prog(f,4521,4532)))
   l=max(640-w,u-39);r=min(640+w,u+39)
   if r>l and v:z.paste(b.crop((l,360-v,r,360+v)),(l,360-v))
  if f<4530:survivor(z,4430)
 x=seq(f,4521,984,4525,984,4544,640)
 y=seq(f,4521,394,4525,394,4544,360)
 box(z,x-18,y-29,36,58,K,W,3)
 if f>=4544:
  u=prog(f,4543,4554);w=round(468*u)
  ln(z,[640-w,277,640+w,277],G,3);ln(z,[640-w,446,640+w,446],S,2)
  if f>=4551:tx(z,640,245,'PROFILE: COMPLEX_TASKS // FAIL: 1_WORD',26,W)
  box(z,636,344,3,33,W)
 return z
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
out='82.mp4'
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
