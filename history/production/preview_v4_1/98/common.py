from base import *
ANGLE_TILT_E2=-11.5
X=[400,560,720,880];Y=386
K='#141928';J='#475471';F='#8993ae';C='#366c68';Q='#dfac4b';PAPER='#efece6'
def txt(b,x,y,s,n=30,c=W): 
 if s:fx.text(b,x,y,s,n,c,False)
def ruler(b,x,y,w,c=F):
 ln(b,[x,y,x+w,y],c)
 for j in range(0,w,6):ln(b,[x+j,y,x+j,y+(11 if j%60==0 else 7 if j%12==0 else 3)],c)
def casing(b,x,y,w,h,label='',bright=False):
 box(b,x+6,y+8,w,h,'#b5afa8' if bright else K)
 box(b,x,y,w,h,PAPER if bright else N,N if bright else F,2)
 box(b,x+5,y+5,w-10,h-10,None,T if bright else J)
 if label:
  put(b,silver(w-4,32),x+2,y+2);txt(b,x+15,y+18,label,21,N);controls(b,x+w-71,y+9)
 for u in [x+12,x+w-13]:fx.rivet(b,u,y+h-12,4)
def corner(b,x,y,w,h,s,c):
 for i,u in [(x,1),(x+w,-1)]:
  for j,v in [(y,1),(y+h,-1)]:ln(b,[(i+u*s,j),(i,j),(i,j+v*s)],c,3)
def gear(b,x,y,r,a):
 p=[polar(x,y,r-(j%4<2)*6,a+360*j/64) for j in range(64)]
 poly(b,p,F,N,2)
 for k,c in [(8,N),(10,J),(13,K)]:dot(b,x,y,r-k,c)
 for j in range(6):ln(b,[(x,y),polar(x,y,r-11,a+60*j)],F,5)
 dot(b,x,y,10,G,N,2);fx.rivet(b,x,y)
@lru_cache(None)
def board(light=False):
 b=old.copy() if light else fx.stock(1280,720,[33,39,61],14,1.25)
 c='#e0ded7' if light else '#343b56'
 for x in range(0,1280,40):ln(b,[x,0,x,720],c)
 for y in range(0,720,40):ln(b,[0,y,1280,y],c)
 for x in [22,1241]:
  for y in range(81,611,12):box(b,x,y,16 if y%60==21 else 8,2,T if light else J)
 corner(b,47,65,1186,549,36,S if light else F)
 for x in (67,1213):
  for y in (85,595):dot(b,x,y,5,None,S);ln(b,[x-9,y,x+9,y],S);ln(b,[x,y-9,x,y+9],S)
 if not light:
  for x in [115,1165]:
   for r in range(53,213,9):
    ID.Draw(b).arc((x-r,340-r,x+r,340+r),0,360,'#37405b')
   for i in range(80):ln(b,[polar(x,340,166,4.5*i),polar(x,340,181 if i%4 else 198,4.5*i)],J)
  for y in [102,581]:
   ruler(b,148,y,984,J)
   for x in [128,1152]:fx.rivet(b,x,y)
  for j in range(9):
   ln(b,[(152+i,548+9*sin(i*.023+j*.32)+5*cos(i*.045)) for i in range(978)],J)
 return b
def clock(f):
 s=(23*3600+57*60+f//30)%86400
 return f'{s//3600:02}:{s//60%60:02}:{s%60:02}'
def chrome(b,f,name,light=False):
 b.paste(bar,(0,674));box(b,145,681,232,28,W);tx(b,261,695,'[ '+name+' ]',21)
 s=f//30;box(b,1039,682,207,28,N);tx(b,1143,696,('12.14 ' if f<5400 else '12.15 ')+clock(f),24,W)
 box(b,0,0,1280,39,PAPER if light else N);ln(b,[0,38,1280,38],F,2)
 txt(b,33,19,'07 / '+name,23,N if light else W)
 tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B if light else W)
 for i in range(51):box(b,395+i*9,14,5,10,C if i<=(f-6221)/15.6 else F)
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
def rectdash(b,x,y,w,h,c):
 for p in [(x,y,x+w,y),(x,y+h,x+w,y+h),(x,y,x,y+h),(x+w,y,x+w,y+h)]:dash(b,*p,c)
def curve(p,n=32):
 from scipy.interpolate import CubicSpline
 return [tuple(a) for a in CubicSpline(range(len(p)),p)(np.linspace(0,len(p)-1,n))]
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
