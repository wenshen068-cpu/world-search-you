"""Faceted pin. Rendered around the original intersection (86,71), not the bounding box."""
from plates import *
from functools import lru_cache
from math import pi, sin, cos
import skia as sk
import re
cv.setNumThreads(1)
def q(f,a,b):
 k=min(1.,max(0.,(f-a)/(b-a)));return k*k*(3.-2.*k)
def seq(f,*pairs):
 for i in range(0,len(pairs)-2,2):
  x,y,m,n=pairs[i:i+4]
  if f<m:return y+(n-y)*q(f,x,m)
 return pairs[-1]
@lru_cache(128)
def color(hex):
 return np.array(bytes.fromhex(hex).hex() and list(bytes.fromhex(hex)),float)
def C(hex,loss=0,dim='603681',alpha=1):
 a,b,c=np.rint(color(hex)*(1-loss)+color(dim)*loss).astype(int)
 return sk.ColorSetARGB(round(255*alpha),a,b,c)
def brush(co,w=0):
 pt=sk.Paint(AntiAlias=True)
 if isinstance(co,sk.Shader):pt.setShader(co)
 else:pt.setColor(co)
 if w:pt.setStyle(sk.Paint.kStroke_Style);pt.setStrokeWidth(w)
 return pt
def grad(a,b,*cols,stops=None):
 return sk.GradientShader.MakeLinear([tuple(a),tuple(b)],list(cols),stops)
def path(canvas,pts,co,w=0,closed=True):
 st=sk.Path();st.moveTo(*pts[0])
 for p in pts[1:]:st.lineTo(*p)
 if closed:st.close()
 canvas.drawPath(st,brush(co,w))
def line(b,x,y,co,w):b.drawLine(*x,*y,brush(co,w))
def disk(b,x,r,co):b.drawCircle(*x,r,brush(co))
def rgba(s):
 return s.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
def shrink(a,w,h):
 m=a.astype(np.float32);m[:,:,:3]*=m[:,:,3:]/255
 m=cv.resize(m,(w,h),interpolation=cv.INTER_AREA)
 m[:,:,:3]*=255/np.maximum(.001,m[:,:,3:])
 return np.uint8(np.clip(m+.5,0,255))
center=np.array([86.,71.])
pts=np.array([[61,0],[94,51],[145,66],[104,97],[93,173],[64,104],[0,90],[58,51]],float)-center
def inner(tips,groove):
 return pts*np.array([tips,groove]*4)[:,None]
# Small engraved faces, with a warm return edge on the shaded side of the setting.
face=[
 ('cd89f0','8147c4','461d83','502c75','472864',3),
 ('fff5db','ff95ca','d64d9e','cc98e5','8f59aa',0),
 ('9a4ae0','6114ba','3b0f80','633081','432853',4),
 ('f4b4ff','b845e3','6b219f','9c66c3','74428f',2),
 ('7de4f9','69acf6','5352b6','955bc6','603e97',0),
 ('dd94fb','8639d1','4a1b9a','7646ad','563077',3),
 ('e6feff','8adff2','5693da','c296db','8356b1',1),
 ('ffd9db','ee78cc','a94caa','9664c9','673880',0)]
R=48
def jewel(f,S=8):
 t=sk.Surface(2*R*S,2*R*S);b=t.getCanvas();b.clear(0)
 b.scale(S,S);b.translate(R+.5,R+.5);b.scale(68/173,68/173)
 air=q(f,8369,8379)
 gold=q(f,8382,8390)
 if air<1:
  path(b,pts+(2.,5.),C('1e0d2c',alpha=.65*(1-air)))
  path(b,pts+(1.,2.7),C('29112e',alpha=.91*(1-air)))
 path(b,pts,C('381630',gold,'341c49'))
 outer=inner(.952,.946);lip=inner(.793,.774);edge=inner(.746,.693)
 path(b,outer,C('bd702d',gold,'674280'))
 for i in range(8):
  j=(i+1)%8
  p,r=outer[i],outer[j]
  row=['e99a3f','ffe691','b56229','8a3e37','e78c47','df7631','ffe69f','f3ae57']
  vals=[C(h,gold,m) for h,m in [(row[i],'785d91'),('fff1bf','ac85bc'),('cd7235','674783'),('ffdc86','946cb3'),(row[j],'684687')]]
  path(b,[p,r,lip[j],lip[i]],grad(p,r,*vals,stops=[0,.21,.43,.69,1]))
  line(b,p,r,C('fff2ca' if i in [0,1,5,6,7] else 'eaa250',gold,'886a97'),.92)
  line(b,p,lip[i],C('915329',gold,'654670'),.65)
  # tiny chased lines on the turning corners, only inside the brass rim
  for l in range(4):
   u=.65+.075*l
   if not i%2:u=1-u
   start=lip[i]*(1-u)+lip[j]*u
   end=outer[i]*(1-u)+outer[j]*u
   line(b,.9*start+.1*end,.58*start+.42*end,C('6f3d2d',gold,'553962',.58),.65)
 path(b,lip,C('411634',gold,'402052'))
 path(b,edge,C('773fc4'))
 for i,(hl,mid,dark,dmid,dsh,lag) in enumerate(face):
  j=(i+1)%8
  p,r=edge[i],edge[j];a=q(f,8383+lag,8390+lag)
  de=q(f,8393,8403)
  outerpoint=p if not i%2 else r
  inside=r if not i%2 else p
  h0=C(hl,a,'e8bcff' if i in (1,6) else 'ba92e2')
  h1=C(mid,a,dmid)
  h2=C(dark,a,dsh)
  focus=outerpoint*.68+inside*.32
  path(b,[(0.,0.),p,r],grad([0,0],focus,h0,h1,h2,stops=[0,.36,.95]))
  # Polished bevels divided by hand-cut etched bands
  d=outerpoint*.63+inside*.37
  li=C('ffefef',a,'d5b4ee',.19*(1-de))
  path(b,[.19*outerpoint+.04*inside,.6*outerpoint+.39*inside,.38*outerpoint+.39*inside],li)
  for j in range(3):
   u=.20+.16*j
   v=outerpoint*(1-u)+inside*u
   line(b,.22*v,.92*v,C('fddaf4' if i%2 else '482280',a,'8252a3',.32*(1-de)),.53)
  line(b,[0.,0.],p,C('ffe2ff' if i%2==0 else '441060',a,'a774cf' if not i%2 else '492e65',.9),1.12 if i%2==0 else .82)
  line(b,p,r,C('291130',gold,'492059'),1.15)
 # Silver facets, fixed at the four-way junction
 d=q(f,8384,8396)
 glint=1+.31*q(f,8331,8347)*(1-q(f,8352,8361))
 for i in range(4):
  direction=pts[2*i]
  u=direction/np.linalg.norm(direction)
  v0=np.array([-u[1],u[0]])
  path(b,[u*glint*[9,7,11,10][i],v0*2.9,-v0*2.9],C('fffce8',d,'e8c8ff',.9))
 disk(b,[0,0],2.7,C('fffee8',d,'f8dafa'))
 return rgba(t)


def lossgrid():
 keys={}
 for iy in range(-8,11):
  for ix in range(-8,9):
   xy=np.array([ix*5.,iy*5.])
   for j in range(8):
    u,vv=np.linalg.solve(np.stack((pts[j],pts[(j+1)%8]),axis=1)*(68/173),xy)
    if min(u,vv)>=-1.e-6:break
   tip=(j+(j%2))%8//2
   # Different erosion rates for four limbs, never rescaling the silhouette.
   arm=u if not j%2 else vv
   seat=vv if not j%2 else u
   dist=.86*arm+.46*seat
   bias=(1.0,1.035,.89,1.13)[tip]
   margin=.026*sin(ix*7+iy*.8)+.019*sin(ix*2.85-iy*6.66)
   keys[ix,iy]=np.clip((dist+margin)*bias,0,1)
 keys[0,0]=0.
 return keys
cells=lossgrid()
def staticstar(f):
 return 8274 if f<8332 else 8348 if 8347<=f<=8352 else 8362 if 8361<=f<=8369 else 8379 if 8379<=f<=8382 else f
@lru_cache(80)
def smallpin(f):
 return shrink(jewel(f),2*R,2*R)
def erosion(f,long=False):
 # Interleaved colour withdrawal, then chipped loss. Last square holds 9f / 15f.
 if long: f=8380+(f-8380)*25/19
 limit=seq(f,8387,1.22,8389,.852,8393,.60,8397,.398,8401,.233,8404,.147,8405,0)
 return limit
def pin(f,long=False):
 if f<8274 or f>=8414:return None
 s=smallpin(staticstar(f))
 if f<8388:return s
 s=s.copy()
 limit=erosion(f,long)
 for (ix,iy),d in cells.items():
  u,vv=R+ix*5-2,R+iy*5-2
  if min(u,vv)<0 or max(u,vv)>=96:continue
  a=s[vv:vv+5,u:u+5]
  if d>limit+.001:
   a[:]=0
   continue
  if ix==iy==0:
   m=q(f,8398,8405) if not long else q(f,8393,8399)
   hold=np.array([145,77,216,255])
   a[:]=np.rint(a*(1-m)+m*hold)
  elif limit<.54:
   # Individual surviving facets are stamped square at the last stage
   k=q(.54-limit,0,.31)
   n=a[:,:,3]>128
   if n.sum()>=7:
    mean=np.mean(a[n,:3],axis=0)
    a[:]=np.rint(a*(1-k)+np.r_[mean,255]*k)
 return s
hairfile=out.parent/'Argon_Hairline_R1'
hairbase=np.array(I.open(hairfile/'Hair_32x96.png').convert('RGBA'))
template=(hairfile/'Argon_Hairline.svg').read_text('utf8')
def tips(f):
 return (seq(f,8377,0.,8381,2.45,8386,-.58,8390,.17,8393,0.),
         seq(f,8379,0.,8384,-1.42,8388,.43,8393,0.))
def flex(f):
 # Recompute bends in the Bezier handles, leave every centre control point fixed.
 u,v0=tips(f)
 def warp(group):
  def pos(m):
   x,y=map(float,m.groups())
   h=1-q(y,41,242)
   tail=q(y,703,920)
   x+=10*(u*h*(.73+.27*q(x,95,145))+v0*tail)
   y+=2.2*u*h*q(x,99,149)+1.4*v0*tail
   return '%.4f %.4f'%(x,y)
  return ' d="'+re.sub(r'([0-9.]+) +([0-9.]+)',pos,group[1])+'"'
 return re.sub(r' d="([^"]+)"',warp,template)
def compilehair():
 # Match the existing renderer for all 16 frames, including subpixel coverage.
 folder=out/'curl';folder.mkdir(exist_ok=True)
 for f in range(8377,8394):
  (folder/f'{f}.svg').write_text(flex(f),encoding='utf8')
 sp.run(['ffmpeg','-v','error','-y','-nostdin','-c:v','librsvg','-width','512','-height','1536','-start_number','8377','-i',str(folder/'%d.svg'),'-vf','format=rgba,premultiply=inplace=1,scale=32:96:flags=area,unpremultiply=inplace=1,format=rgba','-pix_fmt','rgba','-threads','1','-start_number','8377',str(folder/'%d.png')],check=True)
 comp=np.asarray(I.open(folder/'8393.png'))
 assert np.all(comp==hairbase),np.mean(cv.absdiff(comp,hairbase))
def hair(f):
 if f<8377:return None
 if f>=8393:return hairbase
 return np.asarray(I.open(out/f'curl/{f}.png'))
if __name__=='__main__':
 compilehair()
 I.fromarray(jewel(8348)).save(out/'gold.png')
 print('hair + pin OK')

