"""Local scope guard. Replay 90 using its original printwork and unchanged 93 dependencies."""
from scene import *
import types
from hashlib import sha256
def table(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def pixel(z):return sha256(z.tobytes()).hexdigest()
def same(p):assert sha(p)==sha('../90/'+p),p
def audio(p):return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-c:a','copy','-f','adts','-'])
assert sha('../90/90.mp4')=='b8c82559f768b59183fab926dd39df50974455afaf9f65aebbb240e403e424bb'
for p in ['frames.csv','lyrics.csv','vocals.csv','song.mp3','v27.lrc','base.py','ui.py','ink_i1.py','finish_v4_1.py','NotoSansMono-Bold.ttf','F5320.png','F6220.png','pad.png','dial0.png']+['parts/'+n+'.png' for n in parts]:same(p)
adts=audio('93.mp4');assert adts==audio('../90/90.mp4')
base=types.ModuleType('base90');old=sys.modules['printwork']
try:
 v=types.ModuleType('work90')
 exec(compile(Path('../90/printwork.py').read_text('utf-8-sig'),'../90/printwork.py','exec'),vars(v))
 sys.modules['printwork']=v
 exec(compile(Path('../90/scene.py').read_text('utf-8-sig'),'../90/scene.py','exec'),vars(base))
finally:sys.modules['printwork']=old
for j in (0,1,4):assert pixel(plate(j))==pixel(base.plate(j))
assert track(5890)==base.track(5890)
def alpha(i):return np.asarray(i)[:,:,3]
def arm_metrics(p):
 a=alpha(p)>127
 n,lab,stats,cent=cv.connectedComponentsWithStats(np.uint8(a));assert n==3
 person=I.new('RGBA',p.size)
 person.alpha_composite(actor(1).resize((427,292),L),(314,9))
 elbows=[]
 for j in sorted((1,2),key=lambda i:cent[i][0]):
  mask=lab==j
  y,x=np.where(mask)
  front=251+(x-125)*53/669
  elbow=x<=x.min()+20 if cent[j,0]<460 else x>=x.max()-20
  elbows.append(dict(x_extent=[int(x.min()),int(x.max())],contact_actor=int((mask&(alpha(person)>127)).sum()),contact_cat=int((mask&(alpha(plate(2))>127)).sum()),min_front_margin=float((front[elbow]-y[elbow]).min())))
 return elbows
before=arm_metrics(base.plate(3));after=arm_metrics(plate(3))
print(before,after,flush=True)
assert all(z['min_front_margin']>=0 and z['contact_actor']>0 and z['contact_cat']>0 for z in after)
tips=I.new('RGBA',plate(2).size)
printpart(tips,'over',460,280,476/1774)
delta=np.any(np.asarray(base.plate(2))!=np.asarray(plate(2)),axis=2)
assert not (delta&(alpha(tips)==0)).any()
union=np.uint8(((alpha(base.plate(3))>0)|(alpha(plate(3))>0)|delta)*255)
def stencil(f):
 if f<5891 or f>=6070:return np.zeros((720,1280),bool)
 # Two source texels for the bicubic footprint; the arm keyline is itself clipped to the projected arm.
 if f<5968:
  s=3.6 if f<5929 else 1.20
  x=seq(f,5891,906,5902,799,5916,906,5928,786,5929,687,5940,590,5955,690,5967,607)
  y=244 if f<5929 else 444
  u=I.fromarray(cv.dilate(union,np.ones((5,5),np.uint8)))
  return np.asarray(u.transform((1280,720),I.Transform.AFFINE,(1/s,0,460-x/s,0,1/s,280-y/s),I.Resampling.NEAREST))>0
 x=seq(f,5968,577,5972,577,5973,603,5975,662,5977,631,5980,640)
 m=np.zeros((720,1280),bool)
 for q in [0,round(28*(1-prog(f,5997,6007))) if 5997<=f<6008 else 0]:
  m[100:620,x-460+q:x+460+q]|=union>0
 return m
oldrows,newrows=table('../90/rgb.csv'),table('rgb.csv')
assert len(oldrows)==len(newrows)==900
changed=[]
with open('changes.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','90_RGB','93_RGB','changed_pixels','outside_projected_arms','left','top','right_exclusive','bottom_exclusive'])
 for f,(a,b) in enumerate(zip(oldrows,newrows),5321):
  assert int(a['F'])==int(b['F'])==f
  oldh=a['sourceRGB_sha256'];newh=b['sourceRGB_sha256']
  if oldh!=newh:changed.append(f)
  if not 5890<=f<=6071:
   assert oldh==newh
   w.writerow([f,oldh,newh,0,0,'','','','']);continue
  z=base.frame(f);q=frame(f)
  assert pixel(z)==oldh and pixel(q)==newh,f
  d=cv.absdiff(np.asarray(z),np.asarray(q)).max(axis=2)
  outside=np.count_nonzero((d>0)&~stencil(f))
  assert outside==0,(f,outside)
  box1=I.fromarray(d).getbbox() or ('','','','')
  w.writerow([f,oldh,newh,np.count_nonzero(d),outside,*box1])
assert changed==list(range(5891,6070))
stats={}
for tag in ('90','93'):
 rows=table('contrast'+tag+'.csv')
 stats[tag]={c:round(min(float(r['ratio']) for r in rows if r['letter']==c and 5904<=int(r['F'])<=5915),3) for c in 'SEARCHING'}
data=dict(first=changed[0],last=changed[-1],changed=len(changed),unchanged=900-len(changed),outside=0,original_arms=before,arms=after,identical_layers=[0,1,4],tip_changed_px=int(delta.sum()),adts_sha256=sha256(adts).hexdigest(),word_tables_identical=True,min_ratio_F5904_5915=stats)
Path('mechanics.json').write_text(json.dumps(data,indent=2))
print(data)
