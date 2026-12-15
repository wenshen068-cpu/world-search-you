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
 txt(b,33,19,'06 / '+name,23,N if light else W)
 tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B if light else W)
 for i in range(51):box(b,395+i*9,14,5,10,C if i<=(f-5321)/18 else F)
