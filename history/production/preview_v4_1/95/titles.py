from edge import *
lyrics=M['lyrics'][-7:-1]
# v27 mix, checked at 500 samples/frame (15 kHz). No change to the shot cuts.
cues=[([8279,8316,8323,8328],[8290,8322,8327,8339]),([8366,8372,8386],[8371,8385,8405]),([8418,8430,8443,8456],[8429,8439,8452,8466]),([8485,8522,8529,8534],[8496,8528,8533,8549]),([8570,8579],[8578,8606]),([8623,8634,8643],[8633,8642,8680])]
def show(f):
 for i,(starts,ends) in enumerate(cues):
  if starts[0]<=f<=ends[-1]+4:
   return i,lyrics[i]['text'].split()[:sum(f>=t for t in starts)]
 return None,[]
def words():
 with open('lyrics.csv','w',newline='',encoding='utf-8-sig') as o:
  w=csv.writer(o);w.writerow(['shot','LRC','text','word','mix_on_est','mix_end_est','display_in','display_last','carrier'])
  for i,(l,(a,e)) in enumerate(zip(lyrics,cues)):
   assert '['+l['time']+'0]'+l['text'] in Path('v27.lrc').read_text('utf-8-sig') and len(l['text'].split())==len(a)
   for j,(t,f,g) in enumerate(zip(l['text'].split(),a,e)):
    w.writerow([l['shot'],l['time'],l['text'],t,f,g,f,e[-1]+4 if i!=2 else (8432 if not j else 8474),['continuation from IX-1a, same line','tag rail','bark '+str(j) if j else 'header','slope rail','press rail','ink rail'][i]])
def caption(b,f):
 i,parts=show(f)
 if not parts or (i==2 and f>8432):return
 if i==2:parts=['Going']
 a,e=cues[i];t=a[len(parts)-1]
 size=[29,34,32,34,27,27][i];c=[U,C,C,B,U,A][i]
 x,y=(68,122) if i==0 else (66,75)
 p=1-prog(f,8429 if i==2 else e[-1],8433 if i==2 else e[-1]+5)
 y-=round(10*(1-p))
 z=I.new('RGBA',b.size);txt(z,x,y,' '.join(parts),size,N)
 w=round(.6*size*len(' '.join(parts)));k=w-round(.6*size*len(parts[-1]))
 t=prog(f,t-1,t+3)
 h=y+size//2+5
 box(z,x-14,y-size//2,5,size,c)
 box(z,x,h,w,1,B);box(z,x+k,h-1,max(1,round((w-k)*t)),4,c)
 for j in range(len(parts)):box(z,x+w+10+6*j,h-3,3,6,c if j==len(parts)-1 else T)
 if p<1:z.putalpha(z.getchannel('A').point(lambda u:round(u*p)))
 put(b,z,0,0)
def strip(b,f):
 bottom(b,f,'ORBIT' if f<8279 else 'ARCHIVE' if f>=8711 else 'FORM_FILTER')
 if f>=8709:return
 if f<8320:p=prog(f,8273,8280)
 else:p=1-prog(f,8695,8709)
 x=round(1280-242*p);y=24
 s=f//30
 if x<1280:
  box(b,x-8,y-15,250,30,N);box(b,x-4,y-9,4,18,G)
  txt(b,x+10,y,f'{s//60:02}:{s%60:02}.{f%30:02}  /  F{f}',19)
 if f<8320 or 8360<=f<8417 or 8530<=f<=8566:
  t='DOG' if f<8417 else 'TOMATO'
  q=prog(f,8280,8293) if f<8320 else 1-prog(f,8405,8416) if f<8417 else prog(f,8529,8536)*(1-prog(f,8558,8566))
  if q:
   z=I.new('RGBA',(282,40));ID.Draw(z).rounded_rectangle((0,1,280,37),18,fill=N)
   tx(z,152,19,'FORM_FILTER: '+t,20,W);dot(z,21,19,8,G if t=='DOG' else H)
   w=round(282*q);put(b,z.crop((0,0,w,40)),1028-w,4)
 if 8500<=f<=8565:
  box(b,370,636,540,27,N);tx(b,640,649,'PRIOR // tomato: ANTIOXIDANTS',24,W)
  for x in [370,906]:box(b,x,636,4,27,G)
def seal(b,f):
 s='world. search (you);';w='0 results · since you have left'
 # Align punctuation on the same mono baseline, replacing both with original print at 8725.
 r=fx.stamp(s,54,N)[0].copy()
 if f<8725:
  v=fx.stamp(s,54,V)[0]
  for i in [14,18]:
   x=round(i*32.4)
   r.paste(v.crop((x,0,x+32,r.height)),(x,0))
 x,y=157,293
 k=round(r.width*prog(tick(f,8711),8710,8721))
 if k:put(b,r.crop((0,0,k,r.height)),x,y)
 if f>=8721:
  z=fx.stamp(w,30,B)[0].copy();z.putalpha(z.getchannel('A').point(lambda a:round(a*prog(f,8720,8730))))
  put(b,z,x+2,382)
 if f>=8731:
  n=int(f>=8742)+int(f>=8752);z=art('seal'+str(n))
  q=1-prog(tick(f,[8731,8742,8752][n]),[8731,8742,8752][n],[8738,8749,8758][n])
  x,y=877,36
  for off,c in [(1,'#fffef8'),(-1,'#b3a89a')]:
   m=z.getchannel('A').point(lambda a:a*.55)
   b.paste(c,(x,y+off,x+z.width,y+off+z.height),m)
  put(b,z,x,y+round(q*2))
 u=prog(f,8710,8759)
 arrow(b,640+498*u,360+210*u+27*sin(pi*u),-22-16*sin(pi*u),.83)
def shortcut(b,f):
 if f>=8475:return
 t=prog(f,8416,8427);z=I.new('RGBA',(335,40))
 if f<=8464:
  box(z,1,1,192,34,N);tx(z,97,18,'SWITCH_MODEL',22,W)
  if f>=8462:
   for j in range(2):
    for i in range(11):
     if (i*5+3*j)%7<=2*(f-8462)+2:box(z,i*18,j*18,18,18,(0,0,0,0))
 n=round(198*t)
 if n:put(b,z.crop((0,0,n,40)),51,596)
 if f>=8424:
  y=614-seq(tick(f,8462),8462,0,8465,5,8467,5,8472,0) if f>=8462 else 614
  x=273;tx(b,x,y,'(^',26,U);tx(b,x+49,y,'M)',26,U)
  ln(b,[(x+17,y+9),(x+17,y),(x+12,y),(x+21,y-10),(x+30,y),(x+25,y),(x+25,y+9),(x+17,y+9)],U,2)
def bubbles(b,f):
 for j,(a,(x,y)) in enumerate(zip([8430,8443,8456],[(790,451),(1017,365),(975,126)])):
  if not a<=f<=8474:continue
  u=prog(f,a-1,a+3);r=seq(f,a,75,a+2,109,a+5,100,8468,100,8474,75)/100
  z=I.new('RGBA',(216,103))
  pts=[(5,2),(194,2),(209,17),(209,60),(191,74),(52,74),(7,99),(19,71),(5,55)]
  poly(z,[(i+4,k+3) for i,k in pts],N)
  poly(z,pts,[W,G,H][j],N,3);tx(z,106,39,'[ RUFF ]',35,N)
  y+=(1-u)*34
  put(b,z.resize((round(216*r),round(103*r)),L),x-37*(1-u),y)
 shortcut(b,f)

