from light import *
def alpha(b,z,x,y):
 h,w=z.shape[:2];area=b[y:y+h,x:x+w];k=z[:,:,3:].astype('f')/255.
 area[:]=np.uint8(area*(1-k)+z[:,:,:3]*k+.5)
@lru_cache(4)
def coverage(f):
 # At emergence the original flying fragments still pass in front of the lock.
 q0,_,_=load_original()
 ground=np.asarray(q0.field(f))[294:390,985:1017,:3]
 plate=read(f)[294:390,985:1017]
 return np.max(cv.absdiff(ground,plate),axis=2)>5
def read(f):
 return cv.imdecode(np.frombuffer((F/f'{f}.png').read_bytes(),np.uint8),cv.IMREAD_COLOR)[:,:,::-1].copy()
def rail(b,f):
 # Aperture is marked at each elapsed second; stops at exactly 03:12:44.
 dim=3
 s=sk.Surface(1140*dim,28*dim);c=s.getCanvas();c.clear(0);c.scale(dim,dim)
 c.translate(-70,-628)
 lx,rx=84,1196
 u=min(1.,(f-8264)/150)
 z=lx+(rx-lx)*u
 line(c,[lx,641.5],[rx,641.5],C('473154',alpha=.64),1.26)
 line(c,[lx,641.5],[z,641.5],C('755196'),2.1)
 for n in range(26):
  x=lx+n*(rx-lx)/25
  main=(n%5==0)
  line(c,[x,639 if main else 641],[x,648 if main else 644],C('634576',alpha=.84 if main else .48),1.4 if main else 1.06)
 for r,col in [(7,'f4eddd'),(5.4,'633d81')]:
  path(c,[(z-r,641.5),(z,641.5-r),(z+r,641.5),(z,641.5+r)],C(col))
 # Keep the rule clear of the remembered hand and the little dog's paws.
 cover=(1-q(f,8359,8380))*ramp((np.arange(720,dtype='f')[670:]-670)/22)
 if cover.max()>.01:
  z=cover[:,None,None]
  base=b[670:,:,:]
  base[:]=np.uint8(base*(1-z)+z*read(8414)[670:,:,:]+.5)
 alpha(b,shrink(rgba(s),1140,28),70,686)
def shot(f,light=True,long=False):
 b=read(f)
 cx,cy=markers[f]
 s=pin(f,long)
 if light:
  gauze(f,b)
  glint(f,b,cx,cy,False)
 if s is not None:
  if light:s=illuminate(f,s,cx,cy)
  alpha(b,s,cx-R,cy-R)
  if light:glint(f,b,cx,cy,True)
 lock=hair(f)
 if lock is not None:
  if f<8379:
   lock=lock.copy();lock[coverage(f),3]=0
  alpha(b,lock,985,294)
 rail(b,f)
 return b
def save(n,z):I.fromarray(z).save(out/n)
def proof():
 fs=[8328,8348,8364,8374,8377,8378,8379,8382,8386,8389,8392,8394,8396,8398,8400,8402,8404,8405,8413,8414]
 a=I.new('RGB',(4*372,5*284),'#292035')
 for i,f in enumerate(fs):
  b=shot(f)
  if f in (8348,8379,8390,8405,8414):save(f'key_{f}.png',b)
  tile=I.fromarray(cv.resize(b[280:412,878:1064],(372,264),interpolation=cv.INTER_NEAREST))
  x,y=372*(i%4),284*(i//4);a.paste(tile,(x,y));ImageDraw.Draw(a).text((x+5,y+265),'F'+str(f),fill='white')
 a.save(out/'kinetic.png')
if __name__=='__main__':proof()
