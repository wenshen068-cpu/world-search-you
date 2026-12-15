from curl import *
@lru_cache(1)
def engraving():
 z=layer();x=689;y=392
 # Keplerian arcs are registered on the paper plane, not on the actor.
 for r in [117,122,161,169,196,205,234,236,250,255,265,277,312,363,421,518]:
  disc(z,x,y,r,None,DUSK,1 if r not in (255,169) else 2)
 for j in range(24):
  a=15*j
  ln(z,[polar(x,y,167,a),polar(x,y,314,a)],B)
  for r in [196,255,312]:disc(z,*polar(x,y,r,a),2,PLUM)
  if j%3==0:star(z,*polar(x,y,277,a),9,IND)
 for r,m in [(117,3),(161,2),(234,1),(254,2),(363,1),(421,3)]:
  axis(z,x,y,r,0,360,m,B,6,13)
 for j in range(17):
  a=j*180/17;co,si=cos(radians(a)),sin(radians(a))
  p=[(x+co*412*cos(q)-si*111*sin(q),y+si*412*cos(q)+co*111*sin(q)) for q in np.linspace(0,2*pi,160)]
  ln(z,p,DUSK)
 for i in range(124):
  xx=60+(i*139)%1150;yy=127+(i*291)%520
  if i%8==0:star(z,xx,yy,8,PLUM)
  else:disc(z,xx,yy,2 if i%3==0 else 1,IND)
 for xx,yy in [(184,465),(1035,427)]:
  for r in (42,65,72,81,110):disc(z,xx,yy,r,None,IND)
  axis(z,xx,yy,81,0,360,4,IND,6,15);ln(z,[xx-132,yy,xx+132,yy],IND)
  ln(z,[xx,yy-124,xx,yy+124],IND)
  for j in range(4):diamond(z,*polar(xx,yy,81,j*90),6,PLUM)
 return z
nodes=[(213,514),(266,485),(339,515),(399,445),(448,453),(501,365),(616,332),(724,294),(814,210),(940,147),(1040,274),(1129,241),(1196,298)]
def celestial(b,f):
 z=layer();ink(z,engraving(),.235)
 center=620,220
 # The two unlettered VI-S9 imprints are constrained to y = 617 - x/2.
 for i in range(26):
  x=672+i*19;y=617-.5*x
  c=OCH if f>=7592+round(hypot(x-620,y-220)/34) else DUSK
  ln(z,[x,y,x+15,y-7.5],c,2)
  for j in range(3):
   v=3+3*j;ln(z,[x+v,y-.5*v,x+v+3,y-.5*v+6],c)
 for k,(x,y) in enumerate(nodes):
  d=hypot(x-620,y-220);q=prog(f,7591+d/40,7594+d/40)
  c='#c99467' if q else DUSK
  if k:ln(z,[nodes[k-1],(x,y)],c,2 if q else 1)
  disc(z,x,y,10,W,c,2);star(z,x,y,7+q*7,BR if q else PLUM)
  if q:
   disc(z,x,y,17,None,OCH)
   for j in range(8):disc(z,*polar(x,y,21,j*45),2,BR)
 for x,y,r in [(184,465,76),(1035,427,75),(689,392,272)]:
  phase=(f-7523)*.51
  for j in [0,123,240]:
   arc(z,x,y,r,phase+j,phase+j+43,'#bf8866' if f>=7600 else S,1)
   diamond(z,*polar(x,y,r,phase+j),4,OCH)
  if f>=7593:
   a=round(353*prog(f,7593+abs(x-620)/48,7605+abs(x-620)/48))
   if a:arc(z,x,y,r-3,-93,-93+a,'#d6ae74',2)
 # Blank margins protect the micro caption and OS.
 ink(b,z.crop((44,116,1236,659)),1-prog(f,7607,7624),44,116)
def approach(f):
 q=prog(f,7536,7575);v=.65*prog(f,7576,7592)+.35*min(1,max(0,(f-7576)/16))
 return round(265+407*q-52*v),round(189+31*q-79*sin(pi*q)-62*q*(1-v))-int(7589<=f<=7591)*2,round(-45-93*q)
def heat(z,f):
 q=prog(f,7532,7548);x,y=687,564
 if not q:return
 for i,r in enumerate([27,20,15,9]):
  disc(z,x,y,max(1,r*q),[IND,'#bf682d','#f4bc53',LIT][i])
 for i,p in enumerate(channels()):
  v=prog(f,7538+i,7576+2*(i%2))
  path=p[:1+round(127*v)]
  if len(path)<=1:continue
  if i==1 and f>=7578:path=path+[(620,220)]
  for w,c in [(12,'#753f38'),(10,'#d97936'),(7,'#eca934'),(4,'#ffd679'),(1,'#fff8c5')]:ln(z,path,c,w)
  for j,(u,vv) in enumerate(path[::3]):
   if j%8==3:disc(z,u,vv,5,LIT,OCH);diamond(z,u,vv,3,BR)
   if (j-f//2-i*3)%11<=2:disc(z,u,vv,3,'#fffae1')
  u,vv=path[-1];disc(z,u,vv,6,BR,OCH);disc(z,u-1,vv-1,3,LIT)
 # Living loop of capillaries printed into the metacarpal fan.
 for k in range(3):
  p=curve([(599+k*20,427+k*16),(635+k*6,447+k*27),(676,447+k*41),(719,455+k*21),(747,451+k*6)])
  n=round(32*prog(f,7549+k*3,7571+k*2))
  if n>1:
   ln(z,p[:n],OCH,4);ln(z,p[:n],'#ffd27f',2)
   for u,vv in p[1:n:7]:disc(z,u,vv,3,LIT,OCH)
def ripples(b,f):
 if f<7592:return
 z=layer()
 for k in range(3):
  delta=f-7592-3*k
  if delta<0:continue
  q=1-(1-min(1,delta/18))**1.47
  r=round(13+q*(386-k*46))
  if delta>17:continue
  for n in range(3):
   rad=r+5*n;nn=round(2*pi*rad/(7+n))
   for j in range(nn):
    a=j*360/nn+n*2
    if (a+228)%360<29 or (j%7==0 and n>1):continue
    x,y=polar(620,220,rad,a)
    if y<120:continue
    size=2 if n==0 and j%3==0 else 1
    disc(z,x,y,size,['#d7832d','#ffce7e','#cb875a'][n])
    if n==0 and j%13==0:star(z,x,y,6,OCH)
  if r<99:disc(z,620,220,r-5,None,'#e29945',2)
  else:arc(z,620,220,r-5,9,170,'#e4bd83',2)
 ink(b,z,.61*(1-prog(f,7605,7614)))
def inkfold(b,n):
 # Transfer the palm outline to a single ink path. Contract all five paths
 # towards one spine while their roots retract, without a fading second hand.
 t=prog(n,7605,7613)
 z=layer()
 outline=max(cv.findContours(np.uint8(np.asarray(palm_mask())>120),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0],key=cv.contourArea)[:,0,:]
 def gather(p):
  x,y=np.array(p).T
  a=x-620;b=y-220
  return list(zip(620+a*(1-t)**1.62-10*t*np.sin(b*.018),220+b*(1-.64*t)+np.minimum(abs(a),81)*t*(1-t)*.71))
 poly(z,gather(outline),'#f5ccaa' if n<7609 else '#e6b2a1' if n<7611 else '#a069be',IND,3)
 for j,p in enumerate(channels()):
  pp=gather(p)
  for w,c in [(12,IND),(9,BR if n<7609 else PLUM),(5,LIT if n<7609 else '#c672ea'),(2,W)]:ln(z,pp,c,w)
  for dx in [-6,7]:ln(z,gather([(x+dx,y) for x,y in p[4:-4]]),OCH if n<7610 else PLUM)
 ink(b,z)
def bridge(b,f):
 u=prog(f,7613,7626)
 target=[(432,321),(396,206),(292,155),(181,181),(93,267),(81,363),(117,414),(161,430)]
 start=[(624,364),(620,324),(611,275),(616,238),(620,222),(623,219),(628,218),(635,218)]
 p=[(x+(l-x)*u,y+(r-y)*u-49*sin(pi*u)) for i,((x,y),(l,r)) in enumerate(zip(start,target))]
 widths=np.array([1,18,20,10,14,13,5,0])*u+np.array([2,10,12,11,10,6,3,0])*(1-u)
 silk(b,p,widths)

def socket(b,n):
 # Copper engraving follows the stellar altitude arc. Front lip holds wrist.
 z=layer()
 x,y=685,388
 for r,col,w in [(253,IND,39),(250,'#ac7960',34),(247,LIT,30),(244,'#ddc191',25),(223,OCH,3),(218,IND,3)]:
  arc(z,x,y,r,57,123,col,w)
 for j in range(59,123):
  ln(z,[polar(x,y,243,j),polar(x,y,229 if j%5==0 else 237,j)],IND,1)
 for a in (57,123):
  for r in [252,242,230,217]:disc(z,*polar(x,y,r,a),2,OCH)
  bolt(z,*polar(x,y,235,a),10)
 for a in [73,107]:bolt(z,*polar(x,y,235,a),6)
 diamond(z,x,623,13,PLUM,IND);diamond(z,x,623,6,LIT)
 ink(b,z,1-prog(n,7605,7610))


def f(frame):
 n=frame;b=field(n);celestial(b,n)
 if n<7543:
  z=layer();gap=seq(n,7529,0,7531,-2,7534,6,7538,6)
  lock73(z,178,174,gap,n==7533)
  if 7532<=n<=7536:
   r=seq(n,7532,4,7533,25,7536,0);star(z,330,179,r,W)
  ink(b,z,1-prog(n,7536,7543),0,-round(30*prog(n,7536,7543)))
 if 7534<=n<=7550:
  q=prog(n,7533,7550)
  for j in range(18):
   v=q-.014*j
   if v>0:disc(b,257+v*430,187+377*v+94*sin(v*pi),max(1,6-j*.29),BR if j%2 else OCH)
 if n<=7605:
  z=layer();put(z,palm(),449,170)
  heat(z,n)
  z.putalpha(I.fromarray(cv.min(np.asarray(z.getchannel('A')),np.asarray(palm_mask()))))
  dx=round(-9*(1-prog(n,7576,7592)))
  ink(b,z,1,dx,0)
 if 7606<=n<=7612:inkfold(b,n)
 if n>=7613:bridge(b,n)
 if n<=7609:socket(b,n)
 ripples(b,n)
 x,y,a=approach(n);q=prog(n,7605,7626)
 arrow(b,x+317*q,y+177*q,a+76*q,1.04 if 7530<=n<=7531 else 1.16)
 furniture(b,n,'f','WARMTH');caption(b,n)
 return b
@lru_cache(1)
def palm_mask():
 z=I.new('L',(1280,720));z.paste(palm().getchannel('A'),(449,170));return z

