from scene import *
from hashlib import sha256
from itertools import groupby
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def png(f):return np.asarray(frame(f))
def digest(a):return sha256(a.tobytes()).hexdigest()
def pcm(p):
 return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-c:a','copy','-f','adts','-'])
def mask(z):return np.asarray(z)[:,:,3]>127
def span(x):return [x[0],x[-1]]
a,b=read('baseline.csv'),read('rgb.csv')
assert len(a)==len(b)==900
for f,r in enumerate(b,5321):assert int(r['F'])==f
changed=[int(r['F']) for r,v in zip(a,b) if r!=v]
ranges=[span([n for i,n in g]) for k,g in groupby(enumerate(changed),lambda v:v[1]-v[0])]
print(ranges)
assert all(5513<=f<=5711 or 5777<=f<=6070 or 6214<=f<=6220 for f in changed)
with open('changes.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','87_RGB','90_RGB','changed'])
 for v,r in zip(a,b):w.writerow([r['F'],v['sourceRGB_sha256'],r['sourceRGB_sha256'],int(v!=r)])
data=dict(changes=ranges,count=len(changed),equal=900-len(changed))
u=pcm('../87/87.mp4');assert u==pcm('90.mp4');data['identical_AAC_ADTS_sha256']=sha256(u).hexdigest()
assert np.array_equal(png(5798),png(5799))
assert np.array_equal(png(5681)[67:122,345:936],png(5682)[67:122,345:936])
assert np.array_equal(png(5683)[67:122,345:936],png(5682)[67:122,345:936])
data['S5_S6_RGB_equal']=True
data['foreleg_overlaps']={}
for f in range(5780,5798):
 t=prog(f,5776,5798);k=1140/1774+(1.48-1140/1774)*t;v=prog(f,5778,5797);dx=round(156*v);dy=-round(548*v)
 cut=max(0,round(380+dy-152*k))
 if cut:
  q=I.new('RGBA',(1280,720));imprint(q,640,380,k);z=I.new('RGBA',q.size);printpart(z,'sleeper',640,380,k,dx,dy);m=mask(q);n=mask(z)
  assert not (m[cut]&~n[cut]).any()
  data['foreleg_overlaps'][f]=int((m[cut:]&n[cut:]).sum())
assert cv.connectedComponents(mask(zoomarm(1.48)).astype('uint8'))[0]==2
results=[]
for f in range(5799,5891):
 ax,ay,px,py=track(f);q=I.new('RGBA',(360,360));imprint(q,px-ax+180,py-ay+180,1.48)
 z=I.new('RGBA',q.size);arrow(z,180,180,seq(f,5847,0,5855,31,5875,42))
 gap=float(cv.distanceTransform((~mask(q)).astype('uint8'),cv.DIST_L2,5)[mask(z)].min())
 assert gap>=4
 results.append((f,ax,ay,px,py,gap))
 if f>=5879:assert np.all(png(f)[214:216,906]==[239,236,230])
with open('contours.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','cursorX','cursorY','pawX','pawY','min_distance_alpha128']);w.writerows(results)
data['min_contour_distance']=min(t[-1] for t in results)
z=I.new('RGBA',(920,520));z.alpha_composite(actor(1).resize((427,292),L),(314,9))
body=mask(z);arms=mask(plate(3));catmask=mask(plate(2))
num,labels,stats,_=cv.connectedComponentsWithStats(arms.astype('uint8'))
assert num==3
data['arms']=[]
for i in [1,2]:
 limb=labels==i
 v={'area':int(limb.sum()),'shoulder_overlap':int((limb&body).sum()),'cat_overlap':int((limb&catmask).sum())}
 assert v['shoulder_overlap']>4000 and v['cat_overlap']>0
 data['arms'].append(v)
# The projected top of the hair is below both lines of typesetting even
# with the resampling filter's two-row reach. No ruler/tabletop in that zone.
y0=np.where(body)[0].min()
data['second_pull']={'hair_min_y':float(444+(y0-280)*1.2),'type_max_y':103,'beat_max_y':119}
assert 444+(y0-280)*1.2>123
for f in range(5929,5968):
 x=seq(f,5929,687,5940,590,5955,690,5967,607)
 m=I.fromarray(np.uint8(body)*255).transform((1280,720),I.Transform.AFFINE,(1/1.2,0,460-x/1.2,0,1/1.2,280-444/1.2),I.Resampling.BICUBIC)
 assert not m.crop((0,0,1280,120)).getbbox()
# Diagram registration, empty ink on 90, and the exact incoming sample.
rows=read('frames.csv')
for f in range(6214,6221):
 assert rows[f-5321]['word']==rows[f-5321]['lyric']==''
 assert np.all(png(f)[611:650,589:692]==[25,30,48])
assert read('vocals.csv')[-2]['display_trigger_F']=='6227'
assert read('vocals.csv')[-1]['display_trigger_F']=='6242'
data['empty_90']=list(range(6214,6221))
Path('mechanics.json').write_text(json.dumps(data,indent=2))
print(data)
