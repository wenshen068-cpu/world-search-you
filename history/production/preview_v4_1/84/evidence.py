from pathlib import Path
import csv,json,hashlib,subprocess as sp,cv2 as cv,numpy as np
from crown import comb
cv.setNumThreads(1)
D=Path('evidence');D.mkdir(exist_ok=True)
src='../82/82.mp4';dst='84.mp4'
def ff(*args):
 return sp.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1',*args])
def audio(path):return hashlib.sha256(ff('-i',path,'-map','0:a','-c:a','copy','-f','adts','-')).hexdigest()
def hashes(path):return [t.split(',')[-1].strip() for t in ff('-i',path,'-map','0:v','-f','framemd5','-').decode().splitlines() if not t.startswith('#')]
def clip(name,start,end,rect):
 lo=start-3292;hi=end-3291
 args=['-vf',f'trim=start_frame={lo}:end_frame={hi},setpts=PTS-STARTPTS,crop={rect}','-af',f'atrim=start_sample={lo*1470}:end_sample={hi*1470},asetpts=PTS-STARTPTS']
 path=str(D/(name+'_1x.mp4'))
 ff('-y','-i',dst,*args,'-threads','2','-c:v','libx264','-qp','10','-c:a','aac','-b:a','320k','-movie_timescale','44100',path)
 c=cv.VideoCapture(path);assert c.get(7)==hi-lo and c.get(5)==30;c.release()
sets={'U4':([3980,4005,4009,4010,4021,4034,4045,4088],(300,82,735,375)),
      'type':([4055,4088,4090,4101,4108,4112],(644,28,1264,199)),
      'U7':([4328,4329,4339,4350,*range(4366,4373),4382,4395,4401,4414,4427,4428,4429,4430],(696,260,1020,509)),
      'cuts':([3906,3907,4009,4010,4112,4113,4449,4520,4554],(0,0,1280,720))}
slabs={k:[] for k in sets}
a,b=hashes(src),hashes(dst)
assert len(a)==len(b)==1263
c,d=[cv.VideoCapture(p) for p in [src,dst]]
same=json.loads(Path('source_equal.json').read_text())
changed=[];purple={};rows=[]
for i in range(1263):
 f=3292+i
 assert c.grab() and d.grab()
 protected=f<3907 or 4113<=f<=4246
 need=any(f in t for t,_ in sets.values()) or 3993<=f<=4021 or protected and a[i]!=b[i] or f==4554
 if need:
  orig,new=c.retrieve()[1],d.retrieve()[1]
  if 3993<=f<=4021:
   m,j,h=comb(f)
   roi=new[90:j-1,m-6:min(m+344,1280)]
   purple[f]=int(cv.countNonZero(cv.inRange(cv.cvtColor(roi,cv.COLOR_BGR2HSV),(125,85,75),(165,255,255))))
  for name,(ts,(x,y,u,v)) in sets.items():
   if f in ts:
    pair=np.hstack([g[y:v,x:u] for g in (orig,new)])
    bar=np.full((26,pair.shape[1],3),26,np.uint8)
    for n in range(2):cv.putText(bar,'F%d    %d'%(f,82+2*n),(6+n*(u-x),19),0,.56,(238,236,226),1,cv.LINE_AA)
    row=np.vstack([bar,pair])
    if name=='cuts':cv.imwrite(str(D/f'F{f}.png'),row)
    else:slabs[name].append(row)
  if f==4554:tail=new.copy()
 peak=mae=0
 if protected:
  assert same[str(f)]
  if a[i]!=b[i]:
   changed.append(f)
   z=cv.absdiff(orig,new);peak=int(z.max());mae=float(z.mean())
 rows.append([f,protected,same.get(str(f),''),a[i],b[i],a[i]==b[i],peak if protected else '',mae if protected else ''])
c.release();d.release()
for name,images in slabs.items():
 if images:cv.imwrite(str(D/(name+'_compare.png')),np.vstack(images))
with open('compare.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow('F protected source_equal yuv82 yuv84 decoded_equal protected_peak protected_MAE'.split());w.writerows(rows)
nextclip=cv.VideoCapture('../83/83.mp4')
first=nextclip.read()[1];nextclip.release()
cv.imwrite(str(D/'F4554-4555.png'),np.hstack([tail,first]))
import render as r
def jump(x,y):return float((np.abs(r.luma(x[:,:,::-1].copy())-r.luma(y[:,:,::-1].copy()))>=.1).mean())
stats=dict(protected=sum(t[1] for t in rows),changed=changed,peak=max(t[6] for t in rows if t[1]),max_mae=max(t[7] for t in rows if t[1]),comb_purple=purple,aac=[audio(src),audio(dst)],tail_source=same['4554'],tail_decode=a[-1]==b[-1],seam_decode=jump(tail,first),seam_source=jump(cv.imread('keys/IV-j/F4554.png'),cv.imread('../83/keys/V-a/F4555.png')))
Path('compare.json').write_text(json.dumps(stats,indent=2))
print(stats)
assert stats['aac'][0]==stats['aac'][1] and stats['protected']==749 and stats['tail_source']
clip('comb',3906,4113,'880:488:240:32')
clip('outlet',4299,4431,'600:534:664:106')
clip('array',4246,4431,'1280:720:0:0')

