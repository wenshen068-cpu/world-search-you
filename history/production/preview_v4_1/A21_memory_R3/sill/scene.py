"""Memory 04, animation exposure sheet for the new inked keys.
No procedural character linework. All figure, clothes, eyes and hands are painted cels.
Coordinates are in the registered 768 x 512 field except the final composite."""
import sys,importlib.util
from math import acos as math_acos,sin,cos,radians,pi,atan2
from functools import lru_cache
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2 as cv
from disperse import memory
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('windowsill_paper',D.parents[1]/'A21_memory/early/scene.py')
bg=importlib.util.module_from_spec(spec)
saved=sys.dont_write_bytecode
try:
 sys.dont_write_bytecode=True
 spec.loader.exec_module(bg)
finally:sys.dont_write_bytecode=saved
blank,put,t,ln,text=bg.blank,bg.put,bg.t,bg.ln,bg.text
W,N,U=bg.W,bg.N,bg.U
FIELD=(768,512)
L=Image.Resampling.LANCZOS

def v(x,y):return np.array([x,y],float)
def rot(theta):
 a=radians(theta)
 return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def expose(dst,art,shift=(0,0),angle=0,pivot=(0,0)):
 # Rigid rostrum camera transform only. The exposure is never interpolated between drawings.
 tr=rot(angle);origin=np.asarray(shift)+pivot-tr@pivot
 l,t,r,b=art.getbbox()
 corners=np.array([[l,t],[r,t],[r,b],[l,b]])@tr.T+origin
 lo=np.floor(corners.min(0)-2).astype(int)
 ext=np.ceil(corners.max(0)+2-lo).astype(int)
 mat=np.c_[tr,origin-lo+tr@v(l,t)]
 im=cv.warpAffine(np.asarray(art.crop((l,t,r,b)).convert('RGBa')),mat,tuple(ext),flags=cv.INTER_CUBIC)
 put(dst,Image.fromarray(im,'RGBa').convert('RGBA'),*lo)
 return lambda p:tr@p+origin

@lru_cache(None)
def sheet(i):
 return Image.open(D/(['layout','reach','release','lids','rest','middle','back'][i]+'.png')).convert('RGBA')
@lru_cache(None)
def key(k):
 j,n=divmod(k,4);x=n%2*768;y=n//2*512
 a=sheet(j).crop((x,y,x+768,y+512))
 # Register the star at the sternum and the two ear roots.
 plate=blank(FIELD)
 put(plate,a,[0,30,0,17,30,57,18][j],0)
 return plate

def maskcell(art,points,feather=.42):
 # A holdout matte never supplies color or ink to the cels.
 a=np.zeros((art.height,art.width),'uint8')
 cv.fillPoly(a,[np.int32(points)],255,lineType=cv.LINE_AA)
 if feather:a=cv.GaussianBlur(a,(0,0),feather)
 out=art.copy()
 out.putalpha(Image.fromarray(cv.multiply(a,np.asarray(art.getchannel('A')),scale=1/255)))
 return out

@lru_cache(None)
def face(which):
 a=key(0).copy()
 if which:
  # The natural half-lid, closed lash, gaze and mouth are all full redraws.
  if which==12:
   q=blank(FIELD);put(q,key(12),3,-1)
  else:q=key(which)
  a.alpha_composite(maskcell(q,[(356,169),(415,161),(476,162),(489,190),(484,222),
          (470,240),(450,251),(404,254),(385,240),(366,228)],2.3))
 return maskcell(a,[(275,0),(597,0),(604,196),(527,214),(515,246),
  (491,249),(469,244),(434,267),(408,266),(376,256),(350,242),(302,209)],1.15)
@lru_cache(None)
def back():
 # Back curls and nape retained as one master plate. Bottom hair rests behind the sill.
 return maskcell(key(0),[(286,154),(592,154),(730,253),(738,506),(623,506),(576,407),
                     (533,330),(366,295),(326,381),(289,403),(265,492),(144,503),(151,271)],1.1)
@lru_cache(None)
def core():
 a=key(24)
 return maskcell(a,[(273,262),(340,245),(590,246),(628,380),(637,457),(292,465)],1.1)

# One keyed pose provides each complete gesture. Mattes follow the actual contours
# of each bell sleeve, including the seam under the ruffle.
rims={4:357,21:306,22:279,5:237,6:192,7:134,1:122}
# Foreground negative spaces hand traced from the inked plates. The ink on the
# right side of the departing forearm meets the waist, so it requires its own matte.
outlines={
 4:[(259,431),(273,408),(289,392),(422,391),(453,410),(503,428),(515,426),(532,411),(555,408),(577,417),(597,440),(601,465),(597,485),(577,501),(544,504),(452,505),(417,494),(400,511),(289,511),(274,499),(277,469),(269,453)],
 21:[(224,412),(230,390),(354,382),(374,393),(404,406),(462,410),(487,392),(511,396),(531,405),(532,429),(516,467),(508,484),(490,499),(399,503),(364,496),(337,496),(330,511),(243,511),(228,456)],
 22:[(188,409),(210,386),(317,386),(336,380),(360,388),(378,404),(392,416),(436,414),(472,390),(496,396),(512,409),(521,424),(511,454),(501,472),(493,483),(469,498),(388,507),(353,498),(334,500),(312,511),(213,511),(198,452)],
 5:[(149,410),(164,392),(294,391),(325,378),(343,375),(367,388),(377,400),(378,414),(416,414),(460,386),(478,382),(492,387),(506,397),(512,417),(514,435),(500,474),(483,491),(455,506),(379,509),(336,503),(296,495),(276,510),(173,510),(165,460),(154,454)],
 6:[(96,400),(119,393),(262,390),(286,381),(301,371),(326,369),(350,381),(361,398),(357,419),(402,409),(447,377),(462,377),(479,392),(482,409),(474,438),(457,467),(443,486),(426,496),(384,508),(313,506),(259,500),(235,493),(226,510),(115,510)],
 7:[(38,402),(67,392),(199,390),(265,371),(300,348),(321,352),(340,371),(335,393),(358,393),(393,382),(425,364),(443,363),(457,371),(461,390),(451,426),(436,451),(415,482),(392,495),(350,506),(283,509),(218,503),(185,496),(180,511),(49,511)],
 1:[(22,399),(54,391),(177,389),(230,382),(284,357),(307,355),(327,370),(335,395),(348,413),(400,402),(438,379),(450,377),(464,382),(468,398),(463,428),(441,466),(431,484),(405,495),(367,508),(276,511),(204,502),(178,497),(157,510),(39,510)],
 8:[(41,392),(172,387),(215,383),(265,361),(296,344),(314,344),(333,353),(339,371),(332,398),(389,404),(424,385),(444,372),(459,374),(467,385),(473,402),(461,430),(446,456),(432,475),(407,491),(357,508),(259,511),(178,498),(95,479),(37,451)],
 9:[(136,371),(184,349),(241,362),(269,385),(284,392),(301,393),(327,389),(347,391),(374,407),(391,414),(435,418),(476,410),(496,393),(514,393),(538,405),(554,430),(557,459),(541,493),(510,502),(390,511),(364,508),(351,480),(336,492),(315,502),(222,503),(203,486),(202,447),(206,416),(157,426),(132,414)],
 10:[(187,428),(209,409),(245,393),(276,399),(306,409),(332,418),(353,394),(375,391),(396,398),(408,406),(464,425),(515,423),(538,407),(568,411),(590,432),(602,466),(598,493),(578,501),(445,511),(420,499),(405,495),(378,502),(288,504),(270,481),(266,450),(218,464),(184,466)],
 2:[(241,409),(262,385),(304,385),(342,398),(361,407),(385,399),(417,389),(462,402),(487,421),(524,420),(547,414),(569,415),(594,429),(615,460),(618,477),(606,496),(579,501),(478,503),(447,490),(411,464),(410,490),(394,505),(305,505),(292,491),(287,457),(285,437),(248,433)],
 17:[(263,476),(288,433),(315,413),(360,394),(381,384),(427,381),(463,408),(470,441),(495,442),(524,417),(539,409),(571,414),(596,422),(613,460),(618,486),(594,500),(339,510),(278,499)],
 18:[(255,475),(282,428),(319,412),(357,403),(414,392),(475,412),(514,435),(535,404),(568,406),(593,423),(617,465),(609,492),(589,500),(343,511),(264,498)],
 16:[(275,471),(313,412),(356,397),(388,388),(445,404),(486,403),(519,412),(541,398),(570,404),(601,422),(626,455),(632,496),(547,507),(331,509),(266,496)],
 19:[(259,476),(275,452),(314,414),(330,407),(364,403),(411,420),(464,419),(497,440),(523,415),(552,410),(578,416),(597,434),(616,478),(605,497),(559,507),(384,510),(319,501),(262,491)]}
# Three-dimensional yaw of the sleeve between wrist and elbow.
# All fingers, thumb, wrist and ceramic use their original proportions.
joints={4:(474,579),21:(416,525),22:(387,514),5:(374,497),6:(346,468),
        7:(281,447),1:(270,450),8:(323,455),9:(401,531),10:(455,588),2:(487,596)}
@lru_cache(None)
def action(k):
 a=key(k)
 cut=outlines[k]
 arms=maskcell(a,cut)
 torso=maskcell(a,[(319,242),(553,248),(565,338),(596,419),(561,449),
          (301,443),(235,386),(282,334)],1.2)
 x,y=np.meshgrid(np.arange(768),np.arange(512))
 m=np.ones((512,768),'uint8')*255
 if k in joints:
  cuff,elbow=joints[k]
  # The upper edge of each drawn cuff stays at its elbow, independent of grip travel.
  m[(x<cuff-5)&(y>=390)]=0
  if k==8:m[(x>=199)&(y<411)]=255

  if k in (9,10,2):m[(x<405)&(y>367)]=0
  m[(x<=cuff+8)&(y>399)]=0
  if k==8:m[(x>=188)&(y<419)]=255
  if k in rims:
   u=rims[k]
   m[(x>u+82)&(y<=410)]=255
 else:
  m[y>402]=0
 if k in (9,10,2,16,17,18,19):m[:]=255
 torso.putalpha(Image.fromarray(np.minimum(np.asarray(torso.getchannel('A')),m)))
 # actual curls are kept in the rear plate, behind the counter
 q=np.array(arms)
 r,g,b,al=cv.split(q.astype('i'))
 # Hair behind the sill. Profiles taken against each original exposure,
 # at local ordinates 430,440,450,460,470 and 480.
 edges={
  4:([266,269,274,279,281,286],[595,599,600,599,604,611]),
  21:([215,218,227,232,236,240],[532,531,527,523,516,504]),
  22:([198,199,211,214,219,224],[520,516,513,501,489,482]),
  5:([153,157,163,166,166,170],[504,502,499,494,487,482]),
  6:([111,114,126,132,132,136],[478,475,468,461,452,441]),
  1:([47,50,52,57,56,57],[447,446,435,425,411,398]),
  7:([57,60,68,70,70,70],[443,440,432,424,411,395]),
  8:([45,52,64,105,121,139],[448,446,435,426,416,412]),
  9:([219,220,221,223,227,230],[539,537,533,529,525,522]),
  10:([187,191,201,269,270,274],[578,582,584,588,591,591]),
  2:([296,299,300,300,300,302],[589,594,601,609,619,617]),
  16:([290,285,281,276,275,277],[603,607,610,616,626,628]),
  17:([289,283,276,271,269,269],[604,609,613,619,622,622]),
  18:([291,284,280,275,273,274],[603,607,612,616,622,622]),
  19:([291,284,282,276,275,276],[603,607,611,617,623,623])}
 left,right=edges[k]
 xs=np.arange(430,490,10)
 rq=np.interp(y,xs,right)
 if k in (1,8,7,6,5,21,22,9):
  end={1:390,8:408,7:389,6:436,5:475,21:493,22:482,9:518}[k]
  rq=np.interp(y,[430,445,465,480,490,494,504],right+[end])
  rq[y>494]=np.interp(y[y>494],[494,504],[right[-1],end])
 if k in (4,10,2,16,17,18,19):
  rq=np.interp(y,[430,440,450,460,470,480,490,500],[*right,right[-1]-3,right[-1]-6])
 q[(y>=434)&((x<np.interp(y,xs,left))|(x>rq)),3]=0
 if k==10:
  q[428:460,192:231]=np.asarray(a)[428:460,192:231]
  q[(x>252)&(x<271)&(y>=448),3]=0
 if k==8:
  q[(x>=215)&(x<351)&(y<394),3]=0
  boundary=np.interp(x,[125,170,204,225,267,292,310,329],[404,403,399,390,378,365,353,357])
  q[(x>=138)&(x<=329)&(y<boundary-3),3]=0
 if k in (9,10,2,16,17,18,19):
  # Retain the contiguous middle of the arms at counter height.
  if k in (16,17,18,19):q[428:453,360:543]=np.asarray(a)[428:453,360:543]
  q[y<428,3]=0
 if k==1:q[(y<404)&(x>332)&(x<382),3]=0
 # The clay is supplied by the background; retain only the actual hands.
 if k in rims:
  u=rims[k]
  local=(x>=u-90)&(x<=u+95)&(y>=385)&(y<=508)
  fingers=local&(r>=196)&(g>=128)&(b>=103)&(b>r-98)&(g>r-76)&(y<467)&((x<u-22)|(x>u+7))
  fingers&=(r-g<70)&(g>149)&(r>212)
  n,lab,st,_=cv.connectedComponentsWithStats(fingers.astype('uint8'))
  fing=(st[lab,4]>25)&(lab!=0)
  keep=cv.dilate(np.uint8(fing),cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5)))
  m=(np.abs(x-u)<np.interp(y,[385,421,502,511],[71,70,50,50]))&local
  q[m&(keep==0),3]=0
  q[local&(r>177)&(b<142)&(x<u+72)&(x>u-72)&(y<434)&(keep==0),3]=0
  q[local&(np.abs(x-u)<65)&(y<418)&(keep==0),3]=0
  q[local&(r>109)&(g>60)&(g<=151)&(r-b>43)&(keep==0),3]=0
 # Remove isolated pixels outside the cel.
 n,lab,st,_=cv.connectedComponentsWithStats(np.uint8(q[:,:,3]>3))
 if k in (9,10,2,16,17,18,19):
  q[(st[lab,4]<500)&(lab!=0),3]=0
 if k in rims:
  q[(np.abs(x-u)<33)&(y<405),3]=0
  q[(np.abs(x-u)<20)&(y<419),3]=0
  q[(x<u-88)&(b>r+34)&(g>56)&(y>=380),3]=0
  if k==4:
   q[(x<278)&(y<444),3]=0
   q[(x<=282)&(y>=445)&(y<452),3]=0
   q[(x<285)&(b>r+43)&(r>83),3]=0
   q[(x<439)&(x>378)&(y<409),3]=0
   q[(x<282)&(y>433)&(y<450)&(b>r+21),3]=0
 return torso,Image.fromarray(q)

def project_arm(z,art,k,shift,angle,origin):
 if k not in joints:
  expose(z,art,shift+origin,angle,(441,447))
  return
 cuff,elbow=joints[k]
 span=elbow-cuff
 bone=span+60.0
 phi=math_acos(span/bone)
 psi=math_acos((span-shift[0])/bone)
 # Hand and cuff are on the grip plane, sleeve rolls about a fixed elbow.
 h=blank(FIELD)
 a=art.crop((0,312,cuff,512))
 put(h,a,0,312)
 b=art.crop((cuff,312,elbow,512))
 width=round(cos(psi)/cos(phi)*b.width)
 put(h,b.resize((width,200),L),cuff,312)
 put(h,art.crop((elbow,312,768,512)),cuff+width,312)
 expose(z,h,origin+shift,angle,(441,447))

@lru_cache(None)
def ware():
 # Same terracotta, six jade lozenges and ruled bands as the VIII revisit.
 raw=bg.pot().crop((72,264,299,396)).resize((150,116),L)
 return raw

def trail(f):
 u=t(f,3611,3642)
 # Very small shoulder lead; the old ceramic footprint is stationary in screen coordinates.
 shoulder=t(f,3609,3640)-t(f,3643,3669)
 x=640-255*u
 origin=v(283-6.5*shoulder,50)
 return x,u,shoulder,origin

def frame(f):
 f=min(f,3679)
 x,u,lean,origin=trail(f)
 if f<=3643:
  k=min(rims,key=lambda i:abs(x-origin[0]-rims[i]))
  travel=x-origin[0]-rims[k]
  return k,v(travel,0),0
 for k,a,b,start,end,lift,angle in [
   (8,3644,3650,-22,35,2,1),(9,3650,3654,0,0,0,0),
   (10,3654,3657,0,0,0,0),(2,3657,3660,0,0,0,0),
   (16,3660,3663,0,0,0,0),(17,3663,3666,0,0,0,0),(18,3666,3671,0,0,0,0),(19,3671,3680,0,0,0,0)]:
  if a<=f<b:
   m=t(f,a-1,b)
   return k,v(start+(end-start)*m,-lift*sin(pi*m)),angle*(m-.5)

def pose(f):
 f=min(f,3679)
 x,u,lean,origin=trail(f)
 k,offset,angle=frame(f)
 z=blank()
 torso=blank(FIELD)
 put(torso,back())
 put(torso,core())
 trunk,arms=action(k)
 put(torso,trunk)
 if k in (9,10,2,16,17,18,19):
  put(torso,maskcell(key(k),[(211,344),(331,297),(584,309),(599,457),(203 if k==2 else 100,460),(203 if k==2 else 112,327)]))
 # The edge of the window occludes the waist.
 torso.paste((0,0,0,0),(0,435,768,512))
 # Shared nape and collar, drawn against one jawline.
 put(torso,maskcell(key(21),[(382,245),(392,237),(478,225),(486,252),(478,272),(455,298),(421,296),(398,269)],2))
 expose(z,torso,origin)
 z.paste((0,0,0,0),(round(x)-75,438),ware().getchannel("A"))
 gaze=0 if f<=3644 else 12 if f<=3646 or 3651<=f<=3652 else 2 if f<=3650 else 1 if f<=3659 else 3
 nod=1.2-2.1*lean-1.15*t(f,3642,3648)+2.7*t(f,3649,3664)-1.5*t(f,3665,3679)
 chin=origin+v(0,2.0*lean+sin((f-3600)*.14))
 screen=expose(z,face(gaze),chin,nod,(429,247))
 project_arm(z,arms,k,offset,angle,origin)
 return z,screen(v(485,155)),screen(v(547,137)),nod,k

@lru_cache(None)
def flower():
 return bg.pot().crop((66,21,304,264))
def plant(b,x,f,u):
 # Spring and damping in the stem above the same rigid pot.
 root=v(x,439)
 lean=14*(1-u)+3.4*sin(pi*u*2)+2.2*sin(pi*t(f,3642,3654)*2)
 expose(b,flower(),root-v(120,241),-lean,(120,241))

def line(b,f):
 if f>3698:return
 x=90;y=653
 for wd,k in zip("You're the only perfect flower for me".split(),[3608,3614,3620,3631,3657,3677,3689]):
  if f<k:break
  w=round(bg.font(29).getlength(wd))+19
  m=y-round(3*(1-t(f,k,k+3)))
  bcol=U if f-k<5 else N
  bg.poly(b,[(x,m-21),(x+w-6,m-21),(x+w,m-15),(x+w,m+21),(x,m+21)],bcol,None)
  text(b,x+9,m,wd,29,W)
  ln(b,[(x+4,m+18),(x+w-4,m+18)],'#b685d8' if f-k<5 else '#796a89',2)
  x+=w+1
 if x>90:
  ln(b,[(82,678),(x+3,678)],N,2)
  for i in range(90,x,9):ln(b,[(i,680),(i,685 if (i-90)%36==0 else 682)],bg.S,1)

def render(f,base):
 if not 3599<=f<=3702:raise ValueError(f)
 x,u,lean,origin=trail(f)
 b=bg.wall().copy()
 if f>=3677:
  j=round(2200*t(f,3677,3692))-600
  q=blank();bg.poly(q,[(j,0),(j+392,0),(j+57,585),(j-335,585)],(64,48,95,13),None)
  put(b,q.filter(ImageFilter.BoxBlur(33)))
 bg.leaf(b,530,526,-.3,61,11,'#9b6ac2')
 q=blank()
 bg.ell(q,x,552,96,7,'#af9d90',None)
 put(b,q.filter(ImageFilter.GaussianBlur(3)))
 z,star,bun,angle,k=pose(f)
 # Original clay stays in the physical set while all ink tiles belong to the actor.
 expose(b,ware(),v(x-75,438))
 plant(b,x,f,u)
 if k not in rims:
  matte=ware().getchannel('A')
  if k==8:
   # The far palm slips behind the rim. Near fingers stay in front until fully open.
   crop=z.crop((round(x)-75,438,round(x)+75,554))
   sel=cv.inRange(np.asarray(crop.convert('RGB')),(185,133,121),(255,245,230))
   sel[:,:round(origin[0]+frame(f)[1][0]+184-x+75)]=0
   clear=cv.dilate(sel,cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5)))
   matte=Image.fromarray(cv.subtract(np.asarray(matte),clear))
  z.paste((0,0,0,0),(round(x-75),438),matte)
  shadow=z.getchannel('A').crop((0,472,1280,569)).filter(ImageFilter.GaussianBlur(6))
  shadow=shadow.point(lambda y:round(y*.22*(1-t(f,3680,3686))))
  b.paste('#523044',(2,479,1282,576),shadow)
 if k in rims:
  final=blank()
  plant(final,x,f,u)
  z.paste((0,0,0,0),(0,0),final.getchannel('A'))
 memory(b,z,f,4,star,bun,78,-angle)

 if f<=3692:
  ImageDraw.Draw(b).rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
  text(b,90,64,'REC',23,'#9e433b');bg.ell(b,78,64,6,6,'#9e433b',None)
 bg.optics(b)
 line(b,f)
 a=np.array(b.convert('RGB'));np.maximum(a,np.uint8([15,12,27]),out=a)
 a[np.all(a==[225,68,92],2)]=[224,68,93]
 return Image.fromarray(a)

