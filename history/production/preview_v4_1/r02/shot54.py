from pathlib import Path
import os,csv,json,hashlib,subprocess as sp,math
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parent)
import finish_v4_1 as fx
art=fx.A
trial={int(r['F']):r for r in csv.DictReader(open('../../acceptance/art_fill_v4_1/I-P1_to_I-2c_trial.csv',encoding='utf-8-sig'))}
song=Path('../../../v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3')
assert hashlib.sha256(song.read_bytes()).hexdigest()=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
M=json.loads((art/'map.json').read_text())['layout_trial_only']['card']
hand=Image.open(art/M['asset']).crop(M['crop']).resize(M['resize'],Image.Resampling.LANCZOS)
N,P,G,V,S,L,T='#141928','#efece6','#efb246','#7045a3','#646677','#b9b6b1','#fcf9f0'
@lru_cache(None)
def font(s):return ImageFont.truetype('../../fonts/NotoSansMono-Bold.ttf',s)
def prep(im):
 global d
 d=ImageDraw.Draw(im)
def box(x,y,w,h,c=None,b=None,t=1):d.rectangle((x,y,x+w,y+h),c,b,t)
def line(x,y,u,v,c=N,t=1):d.line((x,y,u,v),c,t)
def label(x,y,s,z=16,c=N):d.text((x,y),s,c,font(z),anchor='lt')
def arrow(x,y):fx.cursor(scene,x,y)
paper=fx.paper
def mix(a,b,u):return round(a+(b-a)*u)
def step(i):return i*2//5
def pos(i):return 408-i*32,321+i*23
def slip(i,x,y,cut=0):
 card=fx.stock(197,145,[245,242,235],i,2.4);prep(card)
 box(0,0,196,144,None,N,2);line(2,142,194,142,S,2);box(4,4,31,136,N)
 label(8,14,'0'+str(i+1),18,P)
 for j in range(9):line(10,80+j*6,28,80+j*6,P,1+j%3)
 label(48,16,f'00:{i*4+3:02}:{i*7+1:02}',20)
 line(47,45,182,45)
 for k in range(11):
  h=12+((i+2)*(k+3)*13)%53
  box(48+12*k,124-h,8,h,[S,V,L][(k+i)%3])
 return card.crop((0,cut,197,145))
def bank(i,y,status):
 for x in (48,1008):
  empty=status==2
  if not empty:fx.drop(scene,x,y,224,76)
  box(x,y,224,76,'#d8d2c9' if not empty else None,'#b8b4ac' if empty else S,1 if empty else 2)
  box(x+6,y+6,212,64,'#e6e0d7' if empty else P,L if empty else S)
  line(x+7,y+7,x+216,y+7,'#c6c0b8' if empty else '#aaa69e',2)
  line(x+7,y+68,x+215,y+68,T)
  label(x+15,y+14,'0'+str(i+1),18,'#99938b' if empty else S)
  box(x+15,y+46,19,10,['#878592','#739987',P][status],L if empty else S)
  if empty:
   label(x+68,y+31,'SLOT_EMPTY',15,'#afa9a3')
   continue
  for k in range(4):
   u=x+46+k*42
   box(u,y+13,37,48,[T,'#c2d3c6'][status],L)
   box(u+4,y+18,29,6,[S,'#65907b'][status])
   for j in range(4):line(u+5,y+33+j*6,u+13+(j*11+i*4+k*7)%19,y+33+j*6,L,2)
def rack(f,n):
 if f<1012:
  box(48,54,452,48,T,S)
  box(49,54,6,48,V)
  fx.text(scene,68,78,'PAST_QUEUE',29,N,False)
  for k in range(6):
   x=318+k*28
   box(x,66,20,23,S,N)
   if k<n+(f>=997):scene.paste(fx.metal(18,21,85+(f%20)*.6),(x+1,67))
   else:box(x+2,68,16,19,'#d6d1ca')
  for i in range(5):
   if f<999+math.ceil(i*2.5):bank(i,155+i*95,0 if n<=i else 1 if f<865+i*20 else 2)
  fx.drop(scene,307,137,658,64)
  box(307,137,658,64,T,S,2)
  words='Take a memory, insert to the past'.split()
  for i,(s,x,w) in enumerate(zip(words,[323,411,455,589,704,754,824],[81,37,127,108,43,63,84])):
   j=n+(f>=946)
   if i==j:scene.paste(fx.metal(w,36,93),(x,146))
   if i<j:line(x,182,x+w,182,V,2)
   fx.text(scene,x+w//2,164,s,23,N if i<=j else S)
  for k in range(62):line(320+10*k,198,320+10*k,193 if k%5 else 188,S)
  box(332,201,191 if f>=946 else 292,13,N);box(343,211,268,4,S)
  if 946<=f<999:box(524,201,447,15,N)
  for x in (298,974):
   line(x,236,x,615,L)
   for j in range(37):line(x,245+j*10,x+(-8 if x==974 else 8)*(1+(j%5==0)),245+j*10,L)
 if 860<=f<=1040:
  fx.drop(scene,586,54,656,48)
  box(586,54,656,48,N)
  line(605,57,1226,57,S);line(611,97,1221,97,'#827154')
  fx.text(scene,916,78,f'FLEET_FREED: {n/5:.1f} PiB // LOCAL_PINNED: 1_ENTRY',23,T)
def rail(y,dx):
 for x in (644+dx,957+dx):
  box(x,215,14,y-215,'#ada89e',N,2);line(x+4,217,x+4,y-2,T,2)
  for k in range(220,y-24,6):line(x+9,k,x+13,k,S)
  box(x-3,y-31,20,34,S,N,2)
  scene.paste(fx.metal(10,17,94),(x+2,y-24));line(x-2,y-28,x+16,y-28,T)
 fx.drop(scene,643+dx,y,329,13)
 box(643+dx,y,329,13,S,N,2);line(646+dx,y+3,968+dx,y+3,T,2)
def pin(im,f):
 j=min(5,step(f-1014));r=[33,23,26,24,24,24][j]
 x,y=808,236
 # Short contact shadow and shallow cylindrical side wall.
 s=4;q=44*s
 v,u=np.mgrid[-q:q,-q:q]/s
 rho=np.hypot(u,v);t=np.hypot(u-1,v-3)
 b=fx.metal(q*2,q*2,86+j*1.52)
 a=np.array(b,dtype='f')
 bevel=np.clip((rho-r+5)/4,0,1)
 a+=bevel[:,:,None]*(-54*(u+v)/r)[:,:,None]
 a[np.abs(rho-r+4)<.42]=[255,237,161]
 a[rho>r-1.4]=[54,40,41]
 a[(rho>r)&(t<r)]=[126,71,24]
 m=np.maximum(rho<=r,t<r)
 alpha=np.where(m,255,70*np.exp(-np.maximum(t-r,0)/2.3))
 a[~m]=[28,28,42]
 a[(v>3)&(v<4)&(rho<r-6)]*=.93
 p=Image.fromarray(np.dstack((a,alpha)).clip(0,255).astype('uint8')).resize((88,88),fx.L)
 im.paste(p,(x-44,y-44),p)
def frame(f):
 global scene
 im=paper.copy();scene=im;prep(im)
 n=min(5,max(0,(f-842)//20))
 rack(f,n)
 x,y=636,267
 grip=0;mode='entry';ry=0;rx=0
 if f<946:
  i=min(4,(f-842)//20);k=step(f-842-i*20)
  for h in reversed(range(i+1,5)):
   u,v=pos(h);fx.drop(im,u,v,197,145);im.paste(slip(h,u,v),(u,v));prep(im)
  u,v=pos(i)
  if k<2:
   a,b=(900,267) if i==0 else (576,216)
   t=[0,.52][k] if i==0 else [.31,.76][k]
   ax,ay=mix(a,u+196,t),mix(b,v,t)
   mode='entry' if i==k==0 else 'reach'
  elif k<7:
   t=[0,.12,.42,.74,1][k-2];u,v=mix(u,380,t),mix(v,216,t)
   ax,ay=u+196,v;grip=i+1;mode='insert'
  else:
   ax,ay=576,216;mode='feed'
  if k==7:grip=0
  if k<8 and n<=i:
   cut=86 if k==7 else 0
   fx.drop(im,u,v,197,145-cut);im.paste(fx.sheen(slip(i,u,v,cut),(f-842-i*20)/16),(u,v));prep(im)
  if f>=942:
   ax,ay=[(635,218),(733,219),(830,220),(901,218),(900,267)][f-942];mode='return'
 else:
  grip=6
  if f<964:
   t=(f-946)/18;x,y=mix(636,556,t),mix(267,234,t)
   mode='carry'
  elif f<=981:x,y=556,234;mode='hold'
  elif f<=998:
   k=step(f-982)
   rx=[-15,-78,-120,-120,-94,-37,0][k]
   ry=[267,377,441,408,405,397,392][k]
   
   x,y=(556,234) if k<4 else (676+rx,ry-174)
   mode='extend' if k<3 else 'catch' if k==3 else 'collect'
   rail(ry,rx)
  else:
   grip=0;x,y=676,218;mode='fixed' if f<1015 else 'pin'
  ax,ay=x+264,y
  if f>=999:
   ax+=8+round(2.8*(f-999)**2);ay+=6+(f-999)*7
 fx.card6(im,x,y)
 if ry and step(f-982)>=3:
  box(x-28,y+171,320,12,S,N,2);line(x-24,y+174,x+287,y+174,T,2)
 if f<1010:arrow(ax,ay)
 else:ax=ay=''
 if f>=1015:pin(im,f)
 assert int(trial[f]['grip_freeze'])==(mode=='hold') and int(trial[f]['pin_from_1015'])==(f>=1015)
 row=dict(F=f,local=f-842,sample=f*1470,phase=mode,archived=n,grip=grip,arrow_x=ax,arrow_y=ay,card6_x=x,card6_y=y,tip_x=x+238,tip_y=y+26,rail_x=644+rx if ry else '',rail_y=ry or '',A02=int(860<=f<=1040),pin_x=808 if f>=1015 else '',pin_y=236 if f>=1015 else '',event=trial[f]['event'])
 fx.shell(im,f)
 return im,row

