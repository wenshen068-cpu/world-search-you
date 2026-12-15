from pathlib import Path
import os,csv,json,hashlib,subprocess as sp,math
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parent)
art=Path('../../art_fill_v4_1/51_ARG12')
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
def arrow(x,y):
 pts=[(x+a,y+b) for a,b in [(0,0),(5,52),(17,39),(28,61),(39,55),(27,34),(46,33)]]
 d.polygon([(a+4,b+5) for a,b in pts],S)
 d.polygon(pts,'white');d.line(pts+[pts[0]],N,3,joint='curve')
paper=Image.new('RGB',(1280,720),P);prep(paper)
for x in range(0,1280,40):line(x,0,x,720,'#e1ded8')
for y in range(0,720,40):line(0,y,1280,y,'#e1ded8')
for x in range(80,1280,160):
 for y in range(80,720,160):
  line(x-3,y,x+3,y,L);line(x,y-3,x,y+3,L)
noise=np.random.default_rng(54).normal(0,1.7,(720,1280,1)).round().astype('int16')
paper=Image.fromarray((np.asarray(paper)+noise).astype('uint8'))
def mix(a,b,u):return round(a+(b-a)*u)
def step(i):return i*2//5
def pos(i):return 408-i*32,321+i*23
def slip(i,x,y,cut=0):
 card=Image.new('RGB',(197,145),T);prep(card)
 box(0,0,196,144,T,N,3);box(4,4,31,136,N)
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
  box(x+4,y+5,224,76,L)
  box(x,y,224,76,'#dedbd5',S,2)
  box(x+6,y+6,212,64,P,S)
  label(x+15,y+14,'0'+str(i+1),18,S)
  box(x+15,y+46,19,10,['#878592','#739987',P][status],S)
  for k in range(4):
   u=x+46+k*42
   box(u,y+13,37,48,[T,'#c2d3c6','#e2dfd8'][status],L)
   if status<2:
    box(u+4,y+18,29,6,[S,'#65907b'][status])
    for j in range(4):line(u+5,y+33+j*6,u+13+(j*11+i*4+k*7)%19,y+33+j*6,L,2)
   else:line(u+12,y+37,u+25,y+37,L,2)
def rack(f,n):
 if f<1012:
  box(44,44,485,54,N);label(62,54,'PAST_QUEUE',34,P)
  for k in range(6):box(346+k*28,60,18,21,G if k<n+(f>=997) else S)
  for i in range(5):
   if f<999+math.ceil(i*2.5):bank(i,155+i*95,0 if n<=i else 1 if f<865+i*20 else 2)
  box(307,143,658,65,L,N,2);box(307,137,658,64,T,N,2)
  for i,(s,x,w) in enumerate(zip('Take a memory, insert to the past'.split(),[321,399,439,563,674,724,789],[74,36,120,107,46,61,78])):
   if i<=n+(f>=946):box(x,147,w,34,G if i==n+(f>=946) else N)
   label(x+7,153,s,21,P if i<n+(f>=946) else N)
  for k in range(60):line(320+10*k,198,320+10*k,191 if k%5 else 185,S)
  box(332,201,191 if f>=946 else 292,13,N);box(343,211,268,4,S)
  if 946<=f<999:box(524,201,447,15,N)
  for x in (298,974):
   line(x,236,x,615,L)
   for j in range(37):line(x,245+j*10,x+(-8 if x==974 else 8) *(1+(j%5==0)),245+j*10,L)
 if 860<=f<=1040:
  box(678,48,553,49,S);box(674,44,553,49,N)
  label(691,58,f'FLEET_FREED: {n/5:.1f} PiB // LOCAL_PINNED: 1_ENTRY',19,P)
 box(0,661,1280,59,P);line(0,661,1280,661,N,2)
 for i in range(3):box(48+13*i,682,7,15,N)
 line(103,690,895,690,L)
 label(932,681,f'SYS_CLK  12.14 23:57:{f//30:02}',20)
def rail(y,dx):
 for x in (644+dx,957+dx):
  box(x,215,14,y-215,L,N,2);line(x+4,217,x+4,y-2,T,3)
  box(x-3,y-31,20,34,S,N,2)
  box(x+2,y-24,8,15,G,N)
 box(643+dx,y,329,13,S,N,2);line(646+dx,y+3,968,y+3,T,2)
def pin(im,f):
 # Brushed bevel, fixed contact point and moving specular band
 j=min(5,step(f-1014));r=[33,23,26,24,24,24][j]
 x,y=808,236
 for a,b,c in [(12,14,N),(4,6,'#805024'),(0,0,N)]:
  d.ellipse((x-r+a,y-r+b,x+r+a,y+r+b),c)
 q=r-2;v,u=np.mgrid[-q:q+1,-q:q+1];rho=np.hypot(u,v)
 z=(u+.42*v)/q
 b=.55-.23*z+.65*np.exp(-((z-(-.85+j*.25))/.24)**2)+.035*np.sin(v*2.3)
 b=np.where(rho>q-5,.49-.46*(u+v)/q,b)
 col=np.stack([np.interp(b,[0,.5,1],[a,m,h]) for a,m,h in [(136,235,255),(74,164,241),(19,44,169)]],-1)
 im.paste(Image.fromarray(col.astype('uint8')),(x-q,y-q),Image.fromarray((rho<=q).astype('uint8')*255))
 d.arc((x-q+5,y-q+5,x+q-5,y+q-5),155,286,T,2)
def frame(f):
 im=paper.copy();prep(im)
 n=min(5,max(0,(f-842)//20))
 rack(f,n)
 x,y=636,267
 grip=0;mode='entry';ry=0;rx=0
 if f<946:
  i=min(4,(f-842)//20);k=step(f-842-i*20)
  for h in reversed(range(i+1,5)):
   u,v=pos(h);box(u+5,v+6,196,144,S);im.paste(slip(h,u,v),(u,v));prep(im)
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
   box(u+4,v+5,196,144-cut,S);im.paste(slip(i,u,v,cut),(u,v));prep(im)
  if f>=942:
   t=(f-941)/5;ax,ay=mix(576,900,t),mix(216,267,t)-round(64*math.sin(math.pi*t));mode='return'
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
 box(x+7,y+8,264,180,N);box(x,y,264,180,T,N,3)
 box(x+10,y+7,243,166,'#e6deed',V)
 im.paste(hand,(x+11,y+8),hand)
 box(x+12,y+9,48,35,V);label(x+19,y+14,'06',25,T)
 if ry and step(f-982)>=3:
  box(x-28,y+171,320,12,S,N,2);line(x-24,y+174,x+287,y+174,T,2)
 if f<1010:arrow(ax,ay)
 else:ax=ay=''
 if f>=1015:pin(im,f)
 assert int(trial[f]['grip_freeze'])==(mode=='hold') and int(trial[f]['pin_from_1015'])==(f>=1015)
 row=dict(F=f,local=f-842,sample=f*1470,phase=mode,archived=n,grip=grip,arrow_x=ax,arrow_y=ay,card6_x=x,card6_y=y,tip_x=x+239,tip_y=y+26,rail_x=644+rx if ry else '',rail_y=ry or '',A02=int(860<=f<=1040),pin_x=808 if f>=1015 else '',pin_y=236 if f>=1015 else '',event=trial[f]['event'])
 return im,row
if __name__=='__main__':
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a:0','-map_metadata','-1','-af',f'atrim=start_sample={842*1470}:end_sample={1052*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','256k','-c:v','libx264','-preset','veryfast','-threads','3','-crf','13','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart','54.mp4']
 with sp.Popen(cmd,stdin=sp.PIPE) as proc,open('frames.csv','w',newline='',encoding='utf-8-sig') as out:
  for f in range(842,1052):
   im,row=frame(f)
   if f==842:w=csv.DictWriter(out,row.keys());w.writeheader()
   if f in (842,1051):im.save(f'F{f:04}.png')
   w.writerow(row);proc.stdin.write(im.tobytes())
  proc.stdin.close();assert proc.wait()==0



