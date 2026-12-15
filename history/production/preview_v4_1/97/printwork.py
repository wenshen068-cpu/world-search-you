from ui import *
parts=json.loads(Path('parts/map.json').read_text())
@lru_cache(None)
def group(which):
 layers={'finger':['left_cuff','index'],'cradle':['right_cuff_R37','cradle'],'sleeper':['behind_leg','tail_under','curl','ear_far_V','ear_near_V','nose_V','folded_V'],'paw':['loose','heart_toes','front_V'],'over':['fingertips']}
 a=I.new('RGBA',(1774,887))
 for n in layers[which]:
  x,y,*_=parts[n];a.alpha_composite(I.open('parts/'+n+'.png').convert('RGBA'),(x,y))
 x,y,u,v=a.getbbox()
 return a.crop((x,y,u,v)),x-727,y-454
def printpart(b,name,x,y,s,dx=0,dy=0,rot=0,trim=0):
 z,u,v=group(name)
 if trim:
  z=z.crop((0,0,trim,z.height))
  a=np.asarray(z).copy();yy,xx=np.mgrid[:z.height,:z.width]
  a[:,:,3]*=(xx<trim-65)|(((xx-trim+65)/64)**2+((yy-86)/54)**2<1)
  z=I.fromarray(a)
 if rot:
  z=z.crop((0,0,z.width,413))
 w,h=round(z.width*s),round(z.height*s)
 if not rot:
  x0=round(x+dx+u*s);y0=round(y+dy+v*s)
  if y0>=b.height or y0+h<0:return
  b.alpha_composite(z.resize((w,h),L),(x0,y0))
 else:
  c=cos(radians(rot))*s;d=sin(radians(rot))*s
  mat=np.array([[c,-d,x+dx+c*u-d*v],[d,c,y+dy+d*u+c*v]])
  b.alpha_composite(I.fromarray(cv.warpAffine(np.asarray(z),mat,b.size,flags=cv.INTER_CUBIC)))
def curve(p,n=40):
 a,b,c,d=np.array(p,float)
 return [tuple(np.rint(a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3).astype(int)) for t in np.linspace(0,1,n)]
@lru_cache(None)
def foreleg():
 # The lower 112 source rows retain the original heart, pads and fur. The
 # proximal contour continues across a curved overlap rather than a butt joint.
 z,dx,dy=group('paw');b=I.new('RGBA',(350,540));ink='#153678'
 left=curve([(75,439),(94,349),(144,206),(156,-4)],160)
 right=curve([(144,439),(187,346),(259,131),(272,-4)],160)
 poly(b,left+right[::-1],'#f5f3ee')
 for t in range(7,95,4):
  pts=[]
  for i in range(161):
   r=i/160;v=431-int(436*r)
   ids=[min(p,key=lambda a:abs(a[1]-v))[0] for p in (left,right)]
   a=int(ids[0]+(ids[1]-ids[0])*t/100+sin(r*17+t*.12)*2)
   if (i+t)%29<22 and (t<28 or t>68 or i%58<12):pts.append((a,v))
   elif pts:
    ln(b,pts,'#a3acbf' if t%3 else '#879abb');pts=[]
 ln(b,left,ink,2);ln(b,right,ink,2)
 # Cut inside the fur at variable heights, retaining a continuous outer silhouette.
 a=np.array(z);yy,xx=np.mgrid[:z.height,:z.width]
 a[:,:,3]*=yy>=np.rint(35+2*np.sin(xx*.25)+2*np.cos(xx*.36))
 b.alpha_composite(I.fromarray(a),(99+dx,539+dy))
 for x in [75,144]:
  ln(b,[(x+(6 if x==75 else 12),413),(x+2,433),(x,439)],ink,2)
 for j in range(10):
  u=82+j*6
  ln(b,curve([(u,437-(j*11)%17),(u+2,420),(u+4,416),(u+9,405-j%3*10)]),'#8497bd')
 return b
