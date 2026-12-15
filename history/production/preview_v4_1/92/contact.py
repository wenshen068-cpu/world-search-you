import render as r,numpy as np,csv,cv2 as cv,math
from crown import crown,comb,portrait,rest,source,retry_tuft
from PIL import Image
from pathlib import Path
def bbox(z):
 yy,xx=np.where(np.asarray(z)[:,:,3]>115)
 return [int(t) for t in (xx.min(),yy.min(),np.ptp(xx)+1,np.ptp(yy)+1)]
print('source,neutral,print',bbox(source()),bbox(crown(3980,510,245,31.8,0)[0]),bbox(retry_tuft()))
assert source().resize((768,768),r.L).crop((224,7,323,85)).tobytes()==retry_tuft().tobytes()
assert source().resize((390,390),r.L).tobytes()==crown(3980,510,245,31.8,0)[0].tobytes()
body=np.asarray(portrait())[:,:,3]
def check(f):
 X,Y=510,245
 a=r.angle(f)
 z,(x,y)=crown(f,X,Y,a,r.angle(f-2)-a)
 alpha=np.asarray(z)[:,:,3]
 gap=cv.distanceTransform((body[21:31,156:166]<80).astype('uint8'),cv.DIST_L2,5)[alpha[21:31,156:166]>80].min()
 contact=int(alpha[y-218,x-348])
 assert gap<=1.5 and contact>115,(f,gap,contact)
 hit=ear=''
 if 3998<=f<=4021:
  l,j,h=comb(f,z,X,Y)
  m=Image.new('L',(1280,720))
  for i in range(24):
   v=l+14*i
   h=62 if i==23 else 42
   r.poly(m,[(v,j+20),(v+10,j+20),(v+6,j+h-5),(v+1,j+h)],255)
  k=np.asarray(m)[218:608,348:738]>0
  hit=int((k&(alpha>64)).sum())
  ear=int((k&(body>115)).sum())
  assert hit>0 and ear==0,(f,hit,ear)
 dx=round(5*math.sin(3*f)) if 4103<=f<=4112 else 0
 tip=''
 if f>=4080:
  m=Image.new('RGBA',(1280,720))
  r.arrow(m,x+dx,y,24)
  k=np.asarray(m)[y-5:y+6,x-5:x+6,3]
  jj,ii=np.ogrid[-5:6,-5:6]
  tip=int(k[(ii**2+jj**2)<=25].max())
  assert tip>=128
 return [f,a,x,y,contact,hit,ear,dx,tip,gap,*bbox(z)]
with open('contact.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['F','deg','shoulder_x','shoulder_y','shoulder_alpha','teeth_overlap_px','teeth_body_px','tremor_dx','tip_alpha_on_disc','root_distance_px','local_x','local_y','width','height'])
 rows=[check(f) for f in range(3944,4113)]
 w.writerows(rows)
 print('max gap',max(t[9] for t in rows),'comb',[t[5] for t in rows if t[5]!=''])
with open('entry.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','actor_top','rail_left','rail_right','visible_alpha_pixels'])
 for f in range(3907,3919):
  y=round(672-454*r.prog(f,3909,3944))
  d=round(286*r.prog(f,3907,3914))
  yy,xx=np.where(np.asarray(rest())[:max(0,608-y),:,3]>0)
  if len(xx):assert xx.min()+348>=552-d and xx.max()+348<552+d
  if f<=3912:assert len(xx)==0
  w.writerow([f,y,552-d,552+d,len(xx)])
