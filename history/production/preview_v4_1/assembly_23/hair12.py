"""Ink the two original full-resolution actor cels before posing, reflections, and disintegration."""
from core23 import *
sys.path[:0]=[str(show/'Revision_R3'),str(show)]
import rule,engine as e,etch
os.environ['NUMBA_CACHE_DIR']=str(d/'cache')
etch.install()
def plane(poly,blur=2):
 a=np.zeros((941,1672),np.uint8)
 cv.fillPoly(a,[np.int32(np.array(poly)*2)],255,cv.LINE_AA)
 return cv.GaussianBlur(a,(0,0),blur)/np.float32(255.)
def design(n,img):
 rgba=np.array(img);r,g,b=rgba[:,:,:3].astype('f').transpose(2,0,1)
 if n==1:
  zone=[(326,0),(788,0),(795,465),(448,465),(453,416),(510,357),(524,323),(514,295),(483,265),(455,256),(440,267),(409,352),(350,360)]
  face=[(397,166),(412,175),(427,193),(434,176),(447,169),(469,176),(478,186),(466,199),(454,207),(438,206),(416,210),(401,205)]
  crown=[(352,9),(545,2),(604,88),(601,182),(561,216),(520,196),(484,234),(450,218),(400,215),(394,225),(337,193)]
  bun=(551,148);root=(460,77)
  paths=[[(468,78),(501,120),(507,187),(477,217)],[(462,80),(473,125),(455,161),(492,189)],[(461,77),(424,94),(419,137),(423,172)],[(461,79),(400,74),(375,142),(395,182)],[(454,75),(374,87),(355,168),(374,188)],[(529,170),(523,222),(566,235),(612,229)],[(485,201),(480,245),(508,272),(588,279)],[(515,173),(529,284),(621,207),(679,262)],[(540,294),(612,282),(652,269),(593,334)],[(655,340),(531,341),(463,354),(478,432)],[(678,380),(557,317),(495,410),(570,447)]]
 else:
  zone=[(306,0),(827,0),(824,466),(500,466),(574,374),(579,352),(536,317),(510,297),(506,277),(467,296),(428,299),(325,278)]
  face=[(392,228),(421,215),(447,243),(461,231),(483,211),(508,211),(514,230),(499,258),(497,255),(432,260)]
  crown=[(310,3),(596,0),(632,121),(601,192),(553,195),(525,272),(483,235),(449,250),(385,271),(325,248)]
  bun=(577,145);root=(451,102)
  paths=[[(452,98),(482,105),(500,166),(507,213)],[(455,98),(523,112),(549,193),(520,244)],[(451,97),(451,154),(449,185),(436,222)],[(449,100),(410,121),(372,175),(411,231)],[(445,100),(351,142),(357,254),(401,260)],[(570,166),(578,222),(610,230),(707,217)],[(568,180),(565,228),(663,228),(710,252)],[(670,216),(730,233),(770,269),(762,335)],[(645,259),(685,305),(654,335),(659,341)],[(655,365),(584,380),(554,424),(608,435)]]
 # Restrict inks to cool pigments. Peak highlights and empty areas use the original alpha.
 weight=plane(zone,5)*(1-plane(face,3))*np.clip((b-g-7)/18,0,1)*np.clip((b-r+8)/15,0,1)
 head=plane(crown,14)
 inside=cv.distanceTransform(np.uint8(rgba[:,:,3]>150),cv.DIST_L2,5)
 # Reserve thin keylines, lift the broader ink areas. The front strands are lighter than the back mass.
 dark=np.uint8((b<110)&(rgba[:,:,3]>100))
 wd=cv.distanceTransform(dark,cv.DIST_L2,5)
 smooth=np.clip((wd-1.1)/4.,0,1);smooth=cv.GaussianBlur(smooth,(0,0),1.4)
 k=np.clip((inside-.2)/2.8,0,1)
 y,x=np.mgrid[:941,:1672].astype('f')*.5
 bx,by=bun;dist=np.hypot(x-bx,y-by)
 knot=np.clip((39-dist)/5,0,1)
 # Retain the fine engraving in the lit locks. Lay curved lines along the old black pools.
 shade=np.clip((b-38)/167,0,1)
 mid=np.clip((g-22)/104,0,1)
 d0=np.clip((.36+.54*head)*smooth*k,0,1)
 if n==1:
  d0*=1-plane([(398,195),(454,219),(439,292),(396,284)],14)*.95
 else:
  weight*=1-plane([(570,335),(640,301),(663,355),(591,376),(565,366)],3)
  weight*=1-plane([(494,390),(544,395),(538,465),(480,466)],18)
  d0*=1-plane([(421,246),(510,258),(493,305),(435,303)],12)*.93
 density=.24+.71*head+.14*np.cos((x-root[0])*.06+(y-root[1])*.019)
 u=np.clip(.052+.72*shade**.8+.267*mid+d0*(.31+.31*density),0,1)
 u=u*k+.07*(1-k)
 u=np.clip(u,0,1)
 strokes=np.zeros_like(dark)
 for j,points in enumerate(paths):
  if j>=5:continue
  a,c1,c2,b1=np.float32(points)
  t=np.linspace(0.,1.,125)[:,None]
  dir=b1-a;perp=np.array([-dir[1],dir[0]])/np.linalg.norm(dir)
  for k1 in range(-5,6):
   offset=perp*k1*(3.7 if j<5 else 4.4)
   p=a*(1-t)**3+3*(c1+offset)*(1-t)**2*t+3*(c2+offset)*(1-t)*t*t+b1*t**3
   cv.polylines(strokes,[np.rint(2*p).astype('i')],False,168,1,cv.LINE_AA)
 phi=np.arctan2(y-by,x-bx)
 whorl=(.5+.5*np.cos(dist*1.76+2*phi+.47*np.sin(3*phi)))**3
 tlines=cv.GaussianBlur(strokes,(3,3),.61).astype('f')/255.
 ink=tlines*(.13*head+.59*smooth)+knot*whorl*(.22*smooth+.15)
 u=np.clip(u-ink,0,1)
 # Calibrate to III/V violet and black-plum hatching. Preserve a subdued paper grain.
 rgb=np.stack([np.interp(u,[0,.16,.42,.68,1],colors) for colors in ([23,53,107,161,207],[8,16,43,72,110],[43,83,154,209,251])],axis=2)
 rgb+=np.random.default_rng(940+n).normal(0,1.65,(*b.shape,1))
 rgba[:,:,:3]=np.clip(np.rint(rgba[:,:,:3]+(rgb-rgba[:,:,:3])*weight[:,:,None]),0,255)
 return I.fromarray(rgba)
def make(n):
 s=e.Session(n);g=s.scene
 if n==1:
  body=design(n,g.body());g.body=lambda:body
 else:
  body,fr=g.scratch_cels()
  body=design(n,body)
  fg=design(n,I.open(v/'74/cache/actor0.png').convert('RGBA'));fg.putalpha(fr.getchannel('A'));fr=fg
  g.scratch_cels=lambda:(body,fr)
 start,full,begin,end,last=e.ranges[n]
 clock=s.native.__globals__['TIME']
 clock[n]=(start-1,start,*clock[n][2:])
 return s
def frames(n,s):
 l,_,_,h,k=e.ranges[n]
 for f in range(l,h):
  yield f,rule.overlay(n,f,s.draw(f))
 yield from native(n,h,k)
if __name__=='__main__':
 for n in (1,2):
  s=make(n);l,_,_,h,k=e.ranges[n]
  if 'bake' in sys.argv:renderpatch('Ink_0'+str(n),l,k,frames(n,s),[l,585,616,1902,1917,h-1])
  else:
   f=585 if n==1 else 1902
   checktile(rule.overlay(n,f,s.draw(f)),'ink'+str(n))

