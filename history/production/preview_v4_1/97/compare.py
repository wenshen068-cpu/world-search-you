from press import *
import hashlib
cool='#644896';wash='#aa94c6';sienna='#a35531';hot='#edac38';coal='#29213f'
def crosshair(b,x,y,c,r=13):
 dot(b,x,y,r,None,c,1)
 for a in (0,90,180,270):ln(b,[polar(x,y,r*.51,a),polar(x,y,r+7,a)],c,1)
def dashpath(b,pts,c,w=1):
 for j in range(0,len(pts)-1,7):ln(b,pts[j:j+4],c,w)
def cell(b,x,y,w,h,light=False):
 box(b,x+4,y+5,w,h,K)
 box(b,x,y,w,h,PAPER if light else N,steel,2)
 box(b,x+4,y+4,w-8,h-8,None,B)
def measure(b,x,y,r,angle,right):
 tone='#eac197' if right else '#c1a9f6'
 for rad,c in [(r+6,K),(r+4,S),(r+3,W),(r+1,J),(r,K),(r-6,B),(r-10,K),(r-21,J),(r-23,K)]:
  dot(b,x,y,rad,c)
 dialring(b,x,y,r-8,0,steel)
 for i in range(0,360,30):
  dot(b,*polar(x,y,r-24,i),1,G)
 for j in (0,1,2):ID.Draw(b).arc((x-r+4+j,y-r+4+j,x+r-4-j,y+r-4-j),212,267,W)
 ID.Draw(b).arc((x-r+17,y-r+17,x+r-17,y+r-17),130,round(angle),tone,3)
 poly(b,[polar(x,y,6,angle-90),polar(x,y,r-9,angle),polar(x,y,6,angle+90),polar(x,y,18,angle+180)],tone,N)
 riv(b,x,y,7)
@lru_cache(None)
def bench():
 b=deck(13).copy()
 for side in (0,1):
  x=79+1122*side
  cell(b,x-68,104,136,507)
  for u in [x-58,x+58]:
   for y in (115,600):riv(b,u,y,5)
  box(b,x-48,185,96,7,F);knurl(b,x-47,527,94,54)
  for u in (x-42,x+42):
   ln(b,[u,391,u,512],F,2)
   for i in range(0,119,4):ln(b,[u-5,391+i,u+5,391+i],G)
  tx(b,x,143,['NOW','PAST'][side],28,W)
  tx(b,x,169,['REHEARSED','RAW'][side],17,G if not side else '#f4bea3')
 machined(b,144,92,992,537)
 box(b,155,103,970,514,N)
 # Optical projection ground, engraved in two directions.
 b.paste(old.crop((163,108,1117,612)),(163,108))
 for i in range(170,1111,10):
  ln(b,[i,111,i,118 if i%50 else 124],B)
  ln(b,[i,608,i,600 if i%50 else 593],B)
 for i in range(140,600,10):
  for x,d in ((166,1),(1114,-1)):ln(b,[x,i,x+d*(11 if i%50 else 19),i],B)
 for i in range(200,1100,40):ln(b,[i,126,i,592],'#d8d4d1')
 for i in range(140,601,40):ln(b,[185,i,1096,i],'#d8d4d1')
 for r in [52,101,148,151,194,199,207]:
  dot(b,640,380,r,None,'#b4acb4')
 for j in range(180):ln(b,[polar(640,380,199,2*j),polar(640,380,186 if j%5==0 else 195,2*j)],'#a899a4')
 for x in [193,1087]:
  for y in [139,580]:
   crosshair(b,x,y,B,9);riv(b,x+(-41 if x<500 else 41),y,6)
 for y in (190,379,510):
  for i in range(204,1078,14):ln(b,[i,y,i+6,y],'#a49da8')
 for u in [168,836]:
  for k in range(20):ln(b,[u+42+k*11,572,u+42+k*11,566 if k%4 else 561],S)
 for u in [183,813]:
  for i in range(24):
   x=u+12*i;box(b,x,639,10,19,J,F)
 box(b,0,39,1280,54,K)
 for x in [10,1260]:
  for y in (49,82):riv(b,x,y,5)
 return b
def records(b,f):
 # All syllable entries stay on the indexing rail; lower plane is reserved for code.
 if 6009<=f<=6093:
  tx(b,93,66,"I'm",38,H)
  for j,(t,u) in enumerate([(6018,6032),(6044,6058),(6070,6084)]):
   x=172+357*j
   ink=W if f<t+26 else '#c4b9db'
   if f>=t:
    txt(b,x,66,'searching',37,ink)
    if f>=u:txt(b,x+216,66,'for'+(',' if j<2 else ''),37,ink)
    v=x+(211 if f>=u else -10)
    if f<t+26:poly(b,[(v,60),(v+6,66),(v,72)],G)
   if j<2:ln(b,[x+332,49,x+332,84],F)
 elif f>=6098:tx(b,640,66,'My',40,W)
 else:
  for i in range(3):
   x=221+i*348
   for n in range(32):box(b,x+n*5,62,3,9,J if f<6095 else F)
def instruments(b,f):
 t=prog(f,5997,6008)
 for j in (0,1):
  x=79+j*1122;c='#efb878' if j else '#c7a4f1'
  r=(prog(f,6044,6068) if j else prog(f,6070,6078))
  k=round(130+68*(1-t)+226*r+(11*sin(f*1.25)*max(0,1-r) if j else 0))
  measure(b,x,267,56,k,j)
  tx(b,x,356,('B / 02' if j else 'A / 01'),20,c)
  for i in range(9):
   yy=398+13*i
   box(b,x-31,yy,62,8,B)
   if i<=r*8:box(b,x-30,yy+1,60,6,c)
  u=round(r*24)
  for i in range(24):
   box(b,(813 if j else 183)+12*i,639,10,19,c if i<u else J,steel)
 tx(b,640,648,'L-PAPER    /    1 : 1',18,F)
 if f<6070:
  r=seq(f,5997,42,6007,0);tx(b,316,139,'NOW // REHEARSED',20,cool);tx(b,904,139,'PAST // RAW',20,sienna)
  for x,d in [(640-r,-1),(640+r,1)]:
   poly(b,[(x-7,119),(x+7,119),(x,130)],cool if d==-1 else sienna)
 if f<6095:
  for j in range(2):
   x=464+j*353
   box(b,x,636,3,24,G)
def shift(z,d):
 q=I.new('RGBA',z.size)
 q.alpha_composite(z,(d,0));return q
@lru_cache(None)
def specimen(n):
 if n=='body':
  a=fit('person').copy();a.alpha_composite(fit('arms'))
 elif n=='cat':
  a=fit('cat').copy();a.alpha_composite(fit('ink'))
 else:a=fit(n)
 # Two colour negatives from homologous hatching, driven by the same marks.
 r=np.asarray(a);alpha=r[:,:,3];g=cv.cvtColor(r[:,:,:3],cv.COLOR_RGB2GRAY)
 shade=cv.Canny(g,52,130);shade=cv.max(shade,cv.Canny(alpha,35,107))
 y,x=np.ogrid[:520,:920]
 z=[]
 for i,ink in enumerate([cool,'#aa5439']):
  v=I.new('RGBA',a.size,ink)
  density=np.uint8((.17+.56*(1-g/255.)) *alpha)
  v.putalpha(I.fromarray(cv.max(shade,density)));z.append(v)
 return a,z,shade
@lru_cache(None)
def screens():
 y,x=np.ogrid[:520,:920]
 return (x%6-3)**2+(y%6-3)**2,((x+y)%12<6)
def exposed(b,n,f,cut):
 if f>=cut+6 or (n=='body' and f>=cut):return
 a,z,edge=specimen(n);dots,dashes=screens()
 if f>=cut:
  m=np.uint8(edge*dashes*(1-prog(f,cut,cut+6)))
  ghost=I.new('RGBA',a.size,U);ghost.putalpha(I.fromarray(m))
  put(b,ghost,180,100)
  return
 reg=1-prog(f,5997,6008);lift=prog(f,cut-9,cut)
 if not (reg or lift):
  put(b,a,180,100);return
 # On alignment the two plates print as a unit. On subtraction their ink
 # breaks into an ordered dot screen, then only dashed contours remain.
 base=a.copy();alpha=np.asarray(a)[:,:,3].astype('f')
 base.putalpha(I.fromarray(np.uint8(alpha*(1-.52*reg)*(dots<20*(1-lift)**1.65))))
 put(b,base,180,100)
 d=round(17*reg+8*sin(pi*lift))
 for i in range(2):
  v=z[i].copy();m=np.asarray(v)[:,:,3]
  v.putalpha(I.fromarray(np.uint8(m*(.84*reg+.71*sin(pi*lift)))))
  put(b,v,180+(-1 if i==0 else 1)*d,100)
def development(b,f):
 if f<6018:
  # Draw behind the wood just as the master is assembled.
  z=fit('person')
  put(b,z,180,100)
  exposed(b,'wood',f,6018)
  put(b,fit('arms'),180,100)
  if f<6008:
   for j,z in enumerate(specimen('body')[1]):
    q=z.copy();t=1-prog(f,5997,6008)
    q.putalpha(q.getchannel('A').point(lambda a:int(a*t*.72)));put(b,q,180+round(17*t*(2*j-1)),100)
 else:
  exposed(b,'wood',f,6018)
  exposed(b,'body',f,6070)
 exposed(b,'cat',f,6044)
 for i,(a,e) in enumerate([(6009,6018),(6035,6044),(6061,6070)]):
  if a<=f<=e:
   y=round(579-420*prog(f,a,e))
   for x,d in [(168,1),(1110,-1)]:
    poly(b,[(x,y-9),(x,y+9),(x+26*d,y)],U)
    ln(b,[x+30*d,y,x+95*d,y],U,2)
    for k in range(14):dot(b,x+(102+k*6)*d,y,1,U)
 if f<6044:arrow(b,572,380)
 if f<6070:crosshair(b,640,380,U,12)

@lru_cache(None)
def trace():
 # Nonuniform cubic stroke, resampled in arc length. Jitter is baked into the engraving.
 p=np.array([[640,380],[644,389],[642,426],[664,396],[699,348],[680,317],[760,297],
             [870,269],[793,217],[917,210],[982,206],[1006,169],[1023,131]],float)
 a=[]
 for i in range(0,len(p)-1,3):
  for t in np.arange(0,1,.005):
   u=1-t
   a.append(np.array([u**3,3*t*u*u,3*t*t*u,t**3])@p[i:i+4])
 a=np.array(a+[p[-1]])
 l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
 d=np.linspace(0,l[-1],500)
 q=np.stack([np.interp(d,l,a[:,j]) for j in (0,1)],axis=1)
 normal=np.gradient(q,axis=0)[:,::-1]*[1,-1]
 env=np.sin(pi*d/l[-1])**.55
 z=(np.sin(d*.155)+.49*np.sin(.41*d)+.21*np.sin(d*.80))*env
 return q+normal*z[:,None]*1.65,normal,env
def hook(g):
 u=prog(g,2817,2825)
 return (round(748-108*u+3-2*(g>=2826)-(g>=2828)),round(364+17*u))
def stroke(b,f):
 q,n,env=trace()
 k=round(499*prog(f,6044,6070))
 from PIL.ImageColor import getrgb
 a=np.array(b)
 def draw(p,c,w):
  cv.polylines(a,[np.int32(np.rint(p*8))],False,getrgb(c),w,cv.LINE_AA,3)
 for offset,c,w in [(0,coal,15),(0,'#a04a26',11),(0,hot,7),(-1.85,'#fff3cc',2)]:
  draw((q+n*offset)[:k+1],c,w)
 for j in range(41,k,38):
  draw((q+n*(7+5.5*env[:,None]))[j:min(k,j+23)],sienna,2)
  draw(np.array([q[j]-n[j]*11,q[j]-n[j]*18]),sienna,2)
 b.paste(I.fromarray(a))
 x,y=map(round,q[k])
 dot(b,x,y,11,coal);dot(b,x,y,8,hot);dot(b,x,y,3,W)
 if f>=6070:
  for r in [15,20]:dot(b,x,y,r,None,sienna,2)
  ln(b,[x+19,y+15,x+38,y+34,x+38,232,1040,232],sienna,2)
  box(b,911,217,134,31,coal);tx(b,978,232,'03:22.33',21,'#ffda96')
  ln(b,[655,415,700,469,772,469],sienna,2)
  box(b,770,453,136,31,coal);tx(b,838,468,'03:21.47',21,'#ffda96')
  for i in range(5):
   j=(round((f-6070)*16.1)-i*4)%500
   x,y=map(round,q[j])
   dot(b,x,y,3 if not i else 1,W)
def vernier(b,f,g):
 # A linear vernier reads only the last 3 px. No third history.
 x,y=367,353
 for r,c in [(146,N),(143,steel),(141,W),(139,N),(129,B),(126,PAPER),(121,cool),(119,'#e4dfee')]:dot(b,x,y,r,c)
 for j in range(120):
  ln(b,[polar(x,y,137,3*j),polar(x,y,128 if j%5==0 else 133,3*j)],W if j%5==0 else F)
 for j in range(4):riv(b,*polar(x,y,133,45+j*90),5)
 for yy in range(320,394,8):
  ln(b,[x-102,yy,x+102,yy],'#bdb4d2')
 for i in range(31):
  xx=x-90+6*i
  ln(b,[xx,341,xx,355 if i%10 else 373],cool,1 if i%10 else 2)
  if not i%10:tx(b,xx,313,3-i//10,17,N)
 tx(b,x,272,'A  /  60:1',19,cool)
 tx(b,x,434,'3 px',21,N)
 dx=hook(g)[0]-640
 u=x+90-60*min(dx,3)
 if dx<=3:
  poly(b,[(u,346),(u+9,373),(u,391),(u-9,373)],cool,N,2);dot(b,u,373,3,W)
  ln(b,[x-90,401,u,401],U,3)
 for xx in (x-90,x+90):ln(b,[xx,394,xx,408],U,2)
def readings(b,f):
 if f<6044:return
 stroke(b,f)
 if f<6071:return
 g=min(2831,2818+f-6071)
 vernier(b,f,g)
 for yy in (330,427):dash(b,505,yy,640,381,cool)
 points=[hook(i) for i in range(2818,g+1)]
 for c,w in [(W,18),(coal,13),('#7753c7',9),('#d9cbff',2)]:ln(b,points,c,w)
 for x,y in points[:-1]:
  if x>646:box(b,x-4,y-4,9,9,W,cool,2)
 x,y=points[-1]
 dot(b,x,y,10,cool,N,2);dot(b,x,y,4,W)
 for a in range(0,360,90):
  v=a+3*(min(f,6094)-6071)
  ID.Draw(b).arc((x-18,y-18,x+18,y+18),v,v+57,cool,3)
 ln(b,[747,348,747,321,769,321],cool,2)
 box(b,767,306,113,31,cool)
 tx(b,823,321,f'F{g}',20,W)
@lru_cache(None)
def locked():return press(5996)
def difference(f):
 b=bench().copy()
 instruments(b,f);records(b,f);development(b,f);readings(b,f)
 chrome(b,f,'OPTICAL DIFF',True)
 if f==5997:
  b.paste(locked().crop((0,39,1280,93)),(0,39))
  b.paste(locked().crop((0,626,1280,674)),(0,626))
 if f<6008:
  u=round(283*prog(f,5997,6008))
  for j in (0,1):
   x=0 if not j else 997+u;w=283-u
   if w:b.paste(locked().crop((x,93,x+w,626)),(x,93))
   if w>4:machined(b,x+1 if j else x+w-13,93,12,533,True)
 if f>=6095:
  box(b,259,530,762,68,N)
  for x in [266,1000]:
   for j in range(5):ln(b,[x,545+j*9,x+11,540+j*9],G,3)
  tx(b,640,564,'return world.search(old_self);',38,W)
 return b

