from pathlib import Path
import csv,hashlib,json
import numpy as np
from PIL import Image
import finish_v4_1 as fx
D=fx.D
def im(f):
 return Image.open(D/str(52 if f<635 else 53 if f<842 else 54)/f'F{f:04d}.png').convert('RGB')
def crop(f,box):return np.asarray(im(f).crop(box))
def checkrange(lo,hi,box):
 a=crop(lo,box);return [f for f in range(lo+1,hi+1) if not np.array_equal(a,crop(f,box))]
checks={'card_and_pointer_diff_frames':checkrange(841,842,(636,267,941,447)),'card_hold_diff_frames':checkrange(964,981,(536,230,864,425)),'pin_diff_frames':checkrange(1027,1051,(766,194,854,278)),'eye_contact_diff_frames':checkrange(593,612,(565,200,760,365))}
def measure(f,box,dark=False):
 a=np.asarray(im(f).crop(box).convert('L'));mask=(a<90 if dark else a>175)
 return int(mask.any(axis=1).sum())
checks['heights']=[measure(555,(52,36,530,70)),measure(700,(20,305,278,370),True),measure(842,(1044,683,1242,709))]

yy=round(392-108*.5)
checks['heights'][1]=measure(700,(20,yy-22,278,yy+22),True)
checks['hand_sources']={q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in fx.A.glob('*.png') if q.name.startswith(('A_hover','B_card'))}
checks['frames']=sum(1 for n in ('52','53','54') for p in (D/n).glob('F*.png'))
def table(seq,name,w=480,cols=3):
 h=round(w*9/16)
 sheet=Image.new('RGB',(w*cols,h*((len(seq)+cols-1)//cols)))
 for i,f in enumerate(seq):
  sheet.paste(im(f).resize((w,h),fx.L),(i%cols*w,i//cols*h))
 sheet.save(D/name)
table([569,593,629,665,700,738,840,841,842,964,990,1031],'review.jpg',480)
table([840,841,842],'joins.png',640,1)
print({k:v for k,v in checks.items() if k!='hand_sources'})
(D/'joints.json').write_text(json.dumps(checks,indent=2))

