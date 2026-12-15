"""III-P1 R3. Raw frame coverage and form / contact evidence. No QA verdict."""
from pathlib import Path
import csv,hashlib,sys
import numpy as np
import cv2 as cv
from PIL import Image as I,ImageDraw as D
cv.setNumThreads(1)
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
import scene as s
d=root/'check'
d.mkdir(exist_ok=True)
old=None
def sheet(cols,rows,w,h):
    return I.new('RGB',(w*cols,(h+24)*rows),'#211734')
def place(out,im,i,f):
    w,h=im.size
    x=(i*w)%out.width;y=(i*w//out.width)*(h+24)
    out.paste(im,(x,y))
    D.Draw(out).text((x+6,y+h+1),f'F{f:04d}',font=s.font(19),fill='white')
picks=[3032,3038,3044,3049,3053,3057,3061,3065,3068,3071,3074,3077,3080,3084,3086,3089]
contact=sheet(4,4,525,480)
wrists=sheet(6,4,308,254)
handoff=sheet(4,2,376,304)
images=[3021,3032,3049,3061,3065,3068,3072,3074,3075,3078,3084,3086,3088,3089,3096,3103,3112]
rows=[]
for f in range(3021,3113):
    im=s.render(f,None)
    assert im.mode=='RGB' and im.size==(1280,720)
    a=np.asarray(im)
    if f in images:im.save(d/f'F{f}.png')
    if f in picks:place(contact,im.crop((312,128,837,608)),picks.index(f),f)
    tilt=s.key(f,(3021,-.5),(3047,.65),(3069,-.78),(3086,-1.36),(3091,-1.15))
    pivot=s.xy(811,797)
    pos=s.xy(316,14)+pivot*.71
    shoulder=(s.xy(746,510)-pivot)@s.R(tilt)*.71+pos
    e,w,cap,scale,alpha,beta,gamma=s.state(f,shoulder)
    assert abs(np.linalg.norm(e-shoulder)-np.linalg.norm(s.EL-s.SH)*scale)<.005
    assert abs(np.linalg.norm(w-e)-np.linalg.norm(s.WR-s.EL)*scale)<.005
    if 3058<=f<=3081:
        x,y=map(round,cap)
        place(wrists,im.crop((x-35,y-70,x+119,y+57)).resize((308,254),s.L),f-3058,f)
    if 3082<=f<=3089:
        place(handoff,im.crop((370,141,558,293)).resize((376,304),s.L),f-3082,f)
    if f<=3083:
        tip=cap+s.xy(0,88)@s.R(gamma)*scale
    else:
        tip=s.LANDING
        if f==3084:assert np.linalg.norm(tip-cap-s.xy(0,88)*scale)<.01
    red=cv.countNonZero(cv.inRange(a,(225,68,92),(225,68,92)))
    black=cv.countNonZero(cv.inRange(a,(0,0,0),(0,0,0)))
    assert red==0 and black==0
    roi=a[25:595,310:1220]
    diff=mean=peak=0
    if old is not None:
        dd=cv.absdiff(roi,old)
        diff=dd.mean()
        mean=100*(dd.mean(axis=2)>25).mean()
        peak=100*(dd.max(axis=2)>25).mean()
    old=roi
    rows.append([f,round(diff,4),round(mean,4),round(peak,4),black,red,*[round(float(k),3) for k in (*tip,*w,*e,gamma)],hashlib.sha256(a).hexdigest()])
contact.save(d/'contact3.png')
wrists.save(d/'wrists_F3058-3081_2x.png')
handoff.save(d/'release_F3082-3089_2x.png')
with open(d/'motion3.csv','w',newline='') as fp:
    wr=csv.writer(fp);wr.writerow(['F','mean_diff','changed_mean_gt25_percent','changed_max_gt25_percent','black','red','stem_x','stem_y','wrist_x','wrist_y','elbow_x','elbow_y','hand_degree','rgb_sha256']);wr.writerows(rows)
for l,h in [(3033,3089),(3065,3075),(3084,3089)]:
    active=[r[:4] for r in rows if l<=r[0]<=h]
    print(l,h,len(rows),'peaks',max(active,key=lambda r:r[2]),max(active,key=lambda r:r[3]))

