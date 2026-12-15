from render import *
import hashlib
def digest(b):return hashlib.sha256(b.tobytes()).hexdigest()
def load(p):return I.open(p).convert('RGB')
assert Path('../83/song.mp3').read_bytes()==song.read_bytes()
assert next(csv.DictReader(open('../83/frames.csv',encoding='utf-8-sig')))['sample_in']==str(4555*1470)
a=json.loads(Path('source92.json').read_text())
with open('seams.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['left','right','left_sha256','right_sha256','linear_delta_ge_010_fraction'])
 for f in (3291,3906,4009,4112,4246,4554):
  x=load('F3291.png') if f==3291 else frame(f)
  y=load('../83/keys/V-a/F4555.png') if f==4554 else frame(f+1)
  if f!=3291:assert digest(x)==a[str(f)]
  if f!=4554:assert digest(y)==a[str(f+1)]
  w.writerow([f,f+1,digest(x),digest(y),float((np.abs(luma(np.asarray(x))-luma(np.asarray(y)))>=.10).mean())])
for z in Path('keys').glob('*/*.png'):
 assert digest(load(z))==a[z.stem[1:]]
for f in (*range(3906,3919),3998,4009,4010,4028,4056,4075,4102,*range(4103,4113),4197,4224,4245,4246,4247):
 b=frame(f)
 assert digest(b)==a[str(f)]
 Path('detail').mkdir(exist_ok=True)
 b.save('detail/F%d.png'%f)
import render
with open('spacing.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['F','perfect_bottom_inclusive','for_me_top','empty_rows','gap_to_upper_scale'])
 for f in range(4101,4113):
  seen={}
  def capture(b,x,y,t,h,c):
   z=typeplate(t,h,c)
   l,u,r,d=z.getbbox()
   seen[t]=(round(x-z.width/2)+l,round(y-z.height/2)+u,round(x-z.width/2)+r,round(y-z.height/2)+d)
   title(b,x,y,t,h,c)
  render.title=capture
  try: b=frame(f)
  finally: render.title=title
  assert digest(b)==a[str(f)]
  t=seen['PERFECT'][3]
  u=seen['FOR ME'][1]
  gap=1145-74-seen['PERFECT'][2]
  assert u>t and gap>0
  w.writerow([f,t-1,u,u-t,gap])
print('seams, keys and contact samples consistent')

