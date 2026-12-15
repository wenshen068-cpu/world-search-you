"""Measurements on the delivered video and exactly the same decoded regions of the return."""
from pack import *
from PIL import ImageFont
import itertools
lut=np.arange(256,dtype='f')/255
lut=np.where(lut<=.04045,lut/12.92,((lut+.055)/1.055)**2.4)
luts=[lut*w for w in (.0722,.7152,.2126)]
def light(a):return sum(cv.LUT(c,l) for c,l in zip(cv.split(a),luts))
regions={1:(450,0,1260,689),2:(234,0,1250,625),3:(205,0,1190,615),4:(145,0,1134,552),5:(245,87,1090,598),7:(70,85,1145,590),8:(360,0,1220,545),9:(0,226,554,662)}
marks={1:[577,595,607],2:[1884,1892,1901],3:[3057,3065,3070,3075,3085],4:[3622,3646,3651,3656,3665,3676],5:[5246,5250],7:[6559],8:[7754,7758,7761,7769,7789],9:[8348]}
times={1:(564,612),2:(1865,1916),3:(3032,3089),4:(3610,3679),5:(5209,5253),7:(6514,6603),8:(7759,7794),9:(8285,8359)}
def span(n,a):
 x,y,r,b=regions[n];return a[y:b,x:r]
def step(im,last):
 a=cv.absdiff(im,last);m=cv.cvtColor(a,cv.COLOR_BGR2GRAY)
 return round(float(m.mean()),4),round(float(cv.countNonZero(cv.threshold(m,25,255,cv.THRESH_BINARY)[1])*100/m.size),4)
def check():
 old=cv.VideoCapture(str(D.parent/'A21_memory_R2/A21_01-05_07-08_R2.mp4'));new=cv.VideoCapture(str(OUT))
 frozen={};data=[];prev=None;keyrows=[];pair=[]
 events=[]
 for n,(s,e,l,h) in WATCH.items():
  l0,l1=RUN[n];u,w=times[n]
  oldp=last=None
  for f in range(l,h+1):
   ok,o=old.read();good,v=new.read()
   assert ok and good and v.shape==(720,1280,3)
   if n in (1,2,5,7) or n==8 and not 7754<=f<=7758:
    if not np.array_equal(o,v):
     frozen.setdefault(n,[]).append([f,round(float(cv.absdiff(o,v).mean()),6)])
   if oldp is not None:ma,ca=step(span(n,o),span(n,oldp));mb,cb=step(span(n,v),span(n,last))
   else:ma=ca=mb=cb=0
   oldp=o;last=v
   black=cv.countNonZero(cv.inRange(v,(0,0,0),(0,0,0)))
   red=cv.countNonZero(cv.inRange(v,(92,68,225),(92,68,225)))
   gold=round(float(cv.countNonZero(cv.inRange(cv.cvtColor(v,cv.COLOR_BGR2HSV),(16,112,147),(32,255,255)))*100/921600),4)
   y=light(v)
   area=round(float(np.mean(np.abs(y-prev)>=.1)),6) if prev is not None else 0
   if area>=.25:events.append((len(data),f))
   prev=y
   row=[n,f,len(data),ma,ca,mb,cb,black,red,gold,area,int(l0<=f<=l1),int(u<f<=w)]
   data.append(row)
   if f in marks[n]:keyrows.append(row)
  print(n,'ACTION ROI',max((x[6],x[1]) for x in data if x[0]==n and x[-1]),'forbidden',sum(x[7]+x[8] for x in data if x[0]==n),'gold peak',max(x[9] for x in data if x[0]==n and x[-2]),flush=True)
 assert old.get(1)==1083 and not new.grab() and len(data)==1083
 header=['memory','global','local','R2_gray_MAD','R2_change_pct','R3_gray_MAD','R3_change_pct','black','alert_red','gold_pct','luminance_change_fraction','memory_span','gesture_span']
 for label,seq in [('frame_metrics',data),('flagged_frames',keyrows)]:
  with (QC/(label+'.csv')).open('w',newline='') as fp:
   wr=csv.writer(fp);wr.writerow(header);wr.writerows(seq)
 (QC/'compression_delta.json').write_text(json.dumps(frozen))
 info=dict(roi_xyxy={n:regions[n] for n in RUN},gesture_spans={n:times[n] for n in RUN},black=sum(a[7] for a in data),red=sum(a[8] for a in data),peak_gold=max(a[9] for a in data if a[-2]),all_peak_gold=max(a[9] for a in data),changes=events,max30=max(sum(s<=i<s+30 for i,f in events) for s in range(len(data))),definition='ROI change % where weighted BGR absolute channel difference > 25. Identical boxes for both versions. Excludes first frame of each clip from motion statistics.')
 (QC/'summary.json').write_text(json.dumps(info,indent=2));print(info)
def boards():
 v=cv.VideoCapture(str(OUT))
 for n,(s,e,l,h) in WATCH.items():
  frameset=sorted({f+j for f in marks[n] for j in range(-4,5)})
  if n==9:frameset=list(range(8335,8363))
  w=416;h2=234
  out=Image.new('RGB',(w*4,((len(frameset)+3)//4)*(h2+26)),'#16142b')
  d=ImageDraw.Draw(out);font=ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',17)
  v.set(1,s+frameset[0]-l)
  for f in range(frameset[0],frameset[-1]+1):
   assert v.grab()
   if f not in frameset:continue
   k=frameset.index(f);x=(k%4)*w;y0=(k//4)*(h2+26)
   im=cv.resize(v.retrieve()[1],(w,h2),interpolation=cv.INTER_AREA)
   out.paste(Image.fromarray(im[:,:,::-1]),(x,y0+26))
   d.text((x+5,y0+3),f'#{n:02}    F{f:04}',fill='#ffcc64' if f in marks[n] else '#fff6ee',font=font)
  out.save(QC/f'motion_{n:02}.jpg',quality=95,subsampling=0)
 v.release()
if __name__=='__main__':
 check();boards()

