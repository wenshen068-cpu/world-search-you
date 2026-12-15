import render as r, numpy as np,csv,math
from crown import crown,comb,portrait
import cv2 as cv
body=np.asarray(portrait())[0:45,140:182,3]
from PIL import Image
def check(f):
 X,Y=510,245
 a=r.angle(f)
 z,(x,y)=crown(f,X,Y,a,r.angle(f-2)-a)
 alpha=np.asarray(z)[:,:,3]
 tipmask=alpha[141:186,173:215]
 gap=cv.distanceTransform((body<100).astype("uint8"),cv.DIST_L2,5)[tipmask>100].min()
 assert gap<=1,(f,gap)
 root=int(alpha[167:170,193:198].max())
 contact=int(alpha[y-Y+168,x-X+195])
 hit=''
 if 3998<=f<=4021:
  l,j,h=comb(f,z,X,Y)
  m=Image.new('L', (1280,720))
  for i in range(24):
   v=l+14*i
   r.poly(m,[(v,j+20),(v+10,j+20),(v+6,j+h-5),(v+1,j+h)],255)
  hit=int(((np.asarray(m)[77:288,315:530]>0)&(alpha>64)).sum())
 dx=round(5*math.sin(3*f)) if 4103<=f<=4112 else 0
 tip=''
 if f>=4080:
  m=Image.new('RGBA',(1280,720))
  r.arrow(m,x+dx,y,24)
  k=np.asarray(m)[y-5:y+6,x-5:x+6,3]
  jj,ii=np.ogrid[-5:6,-5:6]
  tip=int(k[(ii**2+jj**2)<=25].max())
 return [f,a,x,y,root,contact,hit,dx,tip,gap]
with open('contact.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['F','deg','shoulder_x','shoulder_y','root_max_alpha','shoulder_alpha','teeth_overlap_px','tremor_dx','tip_alpha_on_disc','root_distance_px'])
 rows=[check(f) for f in range(3944,4113)]
 w.writerows(rows)
 print('root shoulder min',min(t[4] for t in rows),min(t[5] for t in rows))
 print('comb',[(t[0],t[6]) for t in rows if t[6]!=''])
 print('contact',rows[-10:])
