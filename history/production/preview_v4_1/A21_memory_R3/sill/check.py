"""Technical source-frame self-check. No encoding or independent QA."""
import sys,os,csv,json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import cv2 as cv
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import scene as s
out=D/'check'
out.mkdir(exist_ok=True)
os.environ['A21_LOG']=str(out/'stars.jsonl')
(out/'stars.jsonl').write_text('')
fs=[3599,3606,3610,3612,3619,3622,3626,3631,3635,3642,3643,3644,3646,3648,3649,3650,3651,3653,3654,3656,3657,3659,3660,3661,3663,3665,3666,3668,3671,3675,3676,3679,3682,3686,3690,3691,3693,3695,3702]
board=Image.new('RGB',(4*416,10*256),'#271636'); pen=ImageDraw.Draw(board)
table=[];prev=None
lut=np.arange(256,dtype=np.float32)/255
lut=np.where(lut<=.04045,lut/12.92,((lut+.055)/1.055)**2.4)
luts=[lut*w for w in (.2126,.7152,.0722)]
for f in range(3599,3703):
 im=s.render(f,None); assert im.size==(1280,720) and im.mode=='RGB'
 if f in fs:
  im.save(out/f'F{f}.png')
  i=fs.index(f);x=i%4*416;y=i//4*256
  board.paste(im.resize((416,234),s.L),(x,y))
  pen.text((x+6,y+234),f'F{f}',font_size=17,fill='#f8d898')
 a=np.asarray(im);roi=a[:552,145:1134]
 y=sum(cv.LUT(c,l) for c,l in zip(cv.split(a),luts))
 if prev is not None:
  diff=cv.cvtColor(cv.absdiff(roi,prev),cv.COLOR_RGB2GRAY)
  mean=round(float(diff.mean()),4); pct=round(float(100*np.mean(diff>25)),4)
  lum=round(float(np.mean(abs(y-light)>=.1)),6)
 else:mean=pct=lum=0
 prev=roi;light=y
 b=cv.countNonZero(cv.inRange(a,(0,0,0),(0,0,0)))
 r=cv.countNonZero(cv.inRange(a,(225,68,92),(225,68,92)))
 g=round(float(cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(16,112,147),(32,255,255)))*100/921600),4)
 table.append([f,s.frame(f)[0],round(s.trail(f)[0],3),pct,mean,b,r,g,lum,hashlib.sha256(im.tobytes()).hexdigest()])
board.save(out/'frames.png')
with (out/'motion.csv').open('w',newline='') as fp:
 w=csv.writer(fp);w.writerow('frame cel pot_center_x roi_change_pct roi_mean black red gold_pct luminance_area rgb_sha256'.split());w.writerows(table)
p=json.loads('['+','.join((out/'stars.jsonl').read_text().splitlines())+']')
assert len(p)==104 and all(q['f']==f and q['n']==4 for f,q in enumerate(p,3599))
summary=dict(size=[1280,720],start=3599,end=3702,frames=len(table),black=sum(a[5] for a in table),red=sum(a[6] for a in table),gold_peak_pct=max(a[7] for a in table),lum_peak=max(a[8] for a in table),line_frames=[q['f'] for q in p if q['line']],roi_xyxy=[145,0,1134,552],roi_top_changes_pct=sorted([(a[3],a[0]) for a in table if 3611<=a[0]<=3679],reverse=True)[:12],source_sha256=hashlib.sha256((D/'scene.py').read_bytes()).hexdigest())
print(summary)
(out/'summary.json').write_text(json.dumps(summary,indent=2))

