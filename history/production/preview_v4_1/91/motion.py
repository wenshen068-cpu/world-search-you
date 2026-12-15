from scene import *
import pairs,hashlib
def sh(b):return hashlib.sha256(b.tobytes()).hexdigest()
# source-space masks without the central two-cell keylines
vals=[]
for j in range(4):
 for t in range(32):
  extremes=[]
  for side in range(2):
   a=I.new('RGB',(320,72),K);pairs.reach(a,j,t,side)
   y,x=np.where(np.any(np.asarray(a)!=np.array([20,25,40]),axis=2))
   extremes.append(int(x.max()) if not side else int(x.min()))
  left,right=extremes;assert left<158 and right>162
  vals.append([j,t,left,right,right-left-1])
with open('hand_gap.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['row','phase','left_max','right_min','blank_px']);w.writerows(vals)
print('gap',min(v[-1] for v in vals),max(v[-1] for v in vals))
r=list(csv.DictReader(open('gestures.csv')))
for i in range(1,5):
 a=[len(set(v['face_pair_rgb_sha256'] for v in r if int(v['quadrant'])==i and int(v['row'])==j and int(v['back_window'])==0)) for j in range(1,5)]
 print('pair stages',i,a)
 assert min(a)>10
old=json.loads(Path('../88/source88.json').read_text())
new=json.loads(Path('source91.json').read_text())
for f in range(6869,7013):assert new[str(f)]==old[str(f)]
with open('registration.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['F','hair_top_y','star_center_x','star_center_y','index_alpha_pixels_9x9','violet_at_center','scene_delta_area'])
 prev=None
 for f in range(6574,6627):
  k=1 if f<6593 else 3 if f<6607 else 4
  a=art('p1').resize((579,579),L) if f<=6591 else knock.actor(f)
  star=art('s'+str(k)).resize((579,579),L);l,u,r,b=star.getbbox()
  z=frame(f);assert sh(z)==new[str(f)]
  n,t,_,_,_,tip,lift=knock.state(f)
  m=0
  if n>=2:
   theta=[0,0,8,24,35,43][n]-lift*.14
   scale=[1,1,.84,.82,.80,.79][n]
   layer=I.new('RGBA',(724,724))
   knock.place(layer,art('r3_2'),(484,420),tip,theta,scale)
   q=np.asarray(layer.resize((579,579),L))[481:490,428:437,3]
   m=int((q>=128).sum())
   if f in (6595,6602,6603,6604,6605):assert m==0
  y=a.getbbox()[1]+95
  area=0 if prev is None else np.mean(np.max(cv.absdiff(np.array(a),np.array(prev)),axis=2)>30)
  w.writerow([f,y,328+(l+r)/2,95+(u+b)/2,m,int(z.getpixel((760,580))==(102,67,131)),area])
  if f in [6591,6592,6593,6594,6595,6596,6605,6606,6607]:print(f,y,m,round(area,4))
  assert abs(y-108)<6
  if f in (6596,6606):assert m>0
  prev=a

