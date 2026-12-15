"""Lossless plate provenance and consecutive-frame check. Run python -B selfcheck.py"""
from pathlib import Path
import sys,csv,hashlib
from PIL import Image as I,ImageDraw as D
import numpy as np, cv2 as cv
cv.setNumThreads(1)
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
import scene as s
out=ROOT/'check'
out.mkdir(exist_ok=True)
original=I.open(s.SRC).convert('RGB')
actor=s.body()
actor.save(ROOT/'V8_plate.png')
# The 1:1 crop includes the full head and every tapered tip.
paper=I.new('RGBA',actor.size,'#f2eadc')
s.put(paper,actor)
s.draw_pin(paper,985,274,103)
alpha=actor.getchannel('A')
crop=(630,0,1570,941)
triad=I.new('RGB',(2820,983),'#251b36')
d=D.Draw(triad)
for i,(frame,title) in enumerate([(original,'01   I-P1  /  V8   SOURCE'),(paper,'02   WARM PAPER   +   A PIN'),(alpha,'03   NATIVE ALPHA')]):
    triad.paste(frame.crop(crop),(940*i,42))
    d.text((940*i+22,5),title,font=s.archive.font(28),fill='white')
triad.save(out/'V8_warm_alpha_1to1.png')
orig=np.asarray(original)
rgba=np.asarray(actor)
region=np.ones(alpha.size[::-1],bool)
region[185:372,916:1047]=0
retained=(rgba[:,:,3]==255)&region
assert np.array_equal(orig[retained],rgba[retained,:3])
for x,y in [(800,384),(828,425),(868,487),(864,519),(891,487),(923,492),(1011,416),
        (1065,495),(1139,491),(1185,560),(1133,621),(1217,631),(1184,700),
        (1028,847),(1464,724),(1060,330),(1114,317)]:
    assert rgba[y,x,3]==255,(x,y)
print('V8',hashlib.sha256(s.SRC.read_bytes()).hexdigest(),'preserved opaque RGB pixels outside re-ink:',retained.sum(),flush=True)
rows=[];old=None
sheet=I.new('RGB',(4*444,4*248),'#242334')
picks=[565,570,575,578,580,584,588,591,593,596,598,601,604,607,610,612]
for f in range(555,635):
    im=s.render(f,None)
    assert im.size==(1280,720) and im.mode=='RGB'
    if f in (555,565,578,589,604,612,617,622,625,626,634):
        im.save(out/f'F{f:04d}.png')
    if f in picks:
        i=picks.index(f);x=(i%4)*444;y=i//4*248
        sheet.paste(im.crop((423,401,867,625)),(x,y))
        D.Draw(sheet).text((x+7,y+224),f'F{f:04d}',font=s.archive.font(18),fill='white')
    a=np.asarray(im)
    black=cv.countNonZero(cv.inRange(a,(0,0,0),(0,0,0)))
    red=cv.countNonZero(cv.inRange(a,(225,68,92),(225,68,92)))
    assert black==0 and red==0
    roi=a[20:645,477:1210]
    mean=changed=maxchanged=0
    if old is not None:
        diff=cv.absdiff(old,roi)
        mean=diff.mean()
        changed=100*(diff.mean(axis=2)>25).mean()
        maxchanged=100*(diff.max(axis=2)>25).mean()
    old=roi
    *_,tip=s.gesture(f)
    rows.append([f,round(mean,4),round(changed,4),round(maxchanged,4),black,red,round(tip[0],3),round(tip[1],3),hashlib.sha256(a).hexdigest()])
sheet.save(out/'press.png')
with open(out/'motion1.csv','w',newline='') as fp:
    wr=csv.writer(fp);wr.writerow(['F','mean_diff','changed_mean_gt25_percent','changed_max_gt25_percent','black','red','pad_x','pad_y','rgb_sha256']);wr.writerows(rows)
active=[r[:4] for r in rows if 564<r[0]<613]
print('frames',len(rows),'peaks',max(active,key=lambda r:r[2]),max(active,key=lambda r:r[3]))

