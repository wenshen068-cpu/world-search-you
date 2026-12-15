from pathlib import Path
import os,sys,json,csv
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scene as s
from PIL import Image,ImageDraw
import cv2 as cv,numpy as np
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
os.environ['A21_LOG']=str(D/'stars.jsonl')
(D/'stars.jsonl').write_text('')
samples=[[3611,3628,3642,3647,3650,3654,3658,3666,3675,3676,3679,3687,3692,3693],
         [5211,5226,5230,5237,5246,5247,5248,5249,5250,5251,5252,5253,5265,5266]]
ends=[(3599,3702),(5198,5275)]
for idx,(a,b) in enumerate(ends):
 last=None; whole=None; logs=[]; vid=[]
 sheet=Image.new('RGB',(3*414,6*298),'#232338')
 selection=list(range(3641,3653))+list(range(3672,3678)) if idx==0 else list(range(5237,5255))
 for f in range(a,b+1):
  im=s.render(f,None)
  if f in samples[idx]:im.save(D/f'F{f}.png')
  if f in selection:
   k=selection.index(f);x=(k%3)*414;y=(k//3)*298
   reg=im.crop((253,49,1057,582) if idx==0 else (442,272,996,636));reg.thumbnail((414,277))
   sheet.paste(reg,(x,y));ImageDraw.Draw(sheet).text((x+8,y+274),str(f),fill='#f6f1eb',font=s.old.font(17))
  v=np.asarray(im)
  roi=v[43:578,244:1099] if idx==0 else v[50:638,389:1192]
  diff=0 if last is None else np.mean(np.mean(cv.absdiff(roi,last),2)>25)*100
  frame_change=0 if whole is None else np.mean(np.mean(cv.absdiff(v,whole),2)>25)*100
  whole=v.copy()
  black=np.sum(np.all(v==0,2));red=np.sum(np.all(v==[225,68,92],2))
  hsv=cv.cvtColor(v,cv.COLOR_RGB2HSV)
  gold=np.mean((hsv[:,:,0]>=18)&(hsv[:,:,0]<=30)&(hsv[:,:,1]>=95)&(hsv[:,:,2]>=140))*100
  assert not black and not red,(f,black,red)
  logs.append((f,round(float(diff),3),int(black),int(red),round(float(gold),3),round(float(frame_change),3)))
  last=roi.copy()
 sheet.save(D/f'continuous_{4+idx}.png')
 with (D/f'motion_{4+idx}.csv').open('w',newline='') as fp:
  out=csv.writer(fp);out.writerow(['f','roi_mean_change_gt25_pct','black','red','gold_h18_30_s95_v140_pct','whole_mean_change_gt25_pct']);out.writerows(logs)
 print(4+idx,'gold',max(l[4] for l in logs),'peak ROI during action',sorted([l for l in logs if ((3611<=l[0]<=3679) or (5212<=l[0]<=5253))],key=lambda x:-x[1])[:12],flush=True)

