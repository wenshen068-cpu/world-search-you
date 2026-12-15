from PIL import ImageDraw
import finish_v4_1 as fx
from functools import lru_cache
from math import sin,cos,pi,ceil
N,V,W,S=fx.N,fx.V,fx.W,fx.S
@lru_cache(None)
def plate():
 b=fx.raised_card(fx.stock(676,395,[210,213,219],76,3))
 fx.mesh(b,6,6,664,383);fx.lace(b,4,4,668,387)
 d=ImageDraw.Draw(b)
 for x in (16,660):
  for y in (16,378):fx.rivet(b,x,y)
 for j in range(63):
  x=30+10*j
  d.line((x,16,x,22+7*(j%5==0)),S)
  if j%10==0:fx.text(b,x+11,37,'%03d'%j,12,S)
 for y in (245,302):
  d.rectangle((23,y,653,y+18),'#515a73',N)
  b.paste(fx.steel(629,5),(24,y+2));b.paste(fx.steel(629,4),(24,y+14))
  for x in range(28,648,9):d.line((x,y+11,x+3,y+8),'#808ea5')
 for r in (34,38,73,91,96):
  d.ellipse((440-r,157-r,440+r,157+r),outline='#959db1',width=1+(r==73))
 for j in range(96):
  a=j*pi/48
  d.line([(440+r*cos(a),157+r*sin(a)) for r in (89,78 if j%4==0 else 85)],S)
 d.line((301,157,575,157),S);d.line((440,51,440,278),S)
 for j in range(48):
  x=320+j*6
  d.line((x,348,x,351+12*(j%6==0)),S)
 fx.text(b,457,375,'TRANSFER   //   X +006   Y +002',14,S)
 return b
def machine(b,f,n):
 d=ImageDraw.Draw(b)
 def txt(x,y,s,c=N,z=16):fx.text(b,x,y,s,z,c)
 def box(x,y,w,h,c,o=N):d.rectangle((x,y,x+w,y+h),c,o)
 # carriage slides back under the intake
 h=round(395*(1-fx.ink.ease((f-999)/12)))
 if h:
  b.paste(plate().crop((0,395-h,676,395)),(302,218))
  if f<999:
   box(342,560,150,53,N)
   rise=round(17*(1-fx.ink.ease((f-861-(n-1)*20)/4)))
   log=b.crop((344,562,490,612))
   for k in range(-1,3):
    j=n-2+k
    if j>0:fx.text(log,73,7+k*17+rise,'COMMIT %02d'%j,16,'#98edd5' if k==2 else '#909ab4')
   b.paste(log,(344,562))
   if not n:txt(417,587,'BUFFER 00',W)
   for j in range(5):
    age=f-(862+j*20)
    if -2<=age<=8:
     x=round(472+(age+2)*50)
     for y in (472,529):
      d.line((x-44,y,x,y),'#9471ff',4)
      d.ellipse((x-4,y-4,x+4,y+4),'#eaffff',V)
 for i in range(5):
  y=155+i*95;age=f-862-i*20
  if f>=999+ceil(i*2.5):continue
  for x in (48,1008):
   left=x==48;active=n==i
   fx.drop(b,x,y,224,76)
   box(x,y,224,76,'#bbc3cf' if left else '#313954')
   b.paste(fx.steel(220,6),(x+2,y+2))
   for u in (x+10,x+214):fx.rivet(b,u,y+65,4)
   txt(x+112,y+19,'STAGING_BAYS' if left else 'COLD_ARCHIVE',N if left else '#c3cce2')
   txt(x+27,y+43,'%02d'%(i+1),N if left else W,21)
   if left:
    box(x+49,y+31,154,28,'#e8edf3')
    if age<0:
     for k in range(34):
      u=x+55+4*k
      d.line((u,y+35,u,y+45+(k*i+k*k)%11),S,1+k%2)
     u=x+52+round(144*((f-842)%20)/19) if active else x+53
     d.line((u,y+28,u,y+62),V,3)
     d.polygon([(u-6,y+27),(u+6,y+27),(u,y+34)],V)
    else:txt(x+126,y+45,'COMMIT %02d'%(i+1),V if age<5 else S)
   else:
    c='#a1f4dc' if age>=0 else '#929dbb'
    box(x+49,y+30,153,29,'#254958' if age>=0 else N,c)
    if age>=0:
     txt(x+130,y+45,'SEALED',c,19)
     d.line([(x+60,y+44),(x+67,y+51),(x+79,y+37)],c,3)
    else:
     for k in range(13):d.line((x+57+k*11,y+53,x+65+k*11,y+36),S,2)
   for k in range(14):
    u=x+28+k*12
    d.rectangle((u,y+65,u+8,y+69),'#a4ffdb' if 0<=age<4 else '#8571c1' if age>=0 else S)
