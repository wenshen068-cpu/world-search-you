from sixth import *
from PIL import ImageDraw, ImageFont
files=['M06_R2.mkv','M06_R2_context_F5321-5623.mp4']
proof=Im.new('RGB',(4*230,32+2*182),(19,20,38))
d=Dr.Draw(proof); fn=Font.truetype('./inputs/Windows/Fonts/consolab.ttf',16)
for i in range(4):
 d.text((i*230+115,15),'F'+str(5476+i),font=fn,anchor='mm',fill='#f8d396')
stats=[]
for j,name in enumerate(files):
 cap=cv.VideoCapture(str(OUT/name));cap.set(1,5476-(5382 if j==0 else 5321))
 y=32+j*182
 for i in range(4):
  ok,img=cap.read(); assert ok
  z=cv.cvtColor(img,cv.COLOR_BGR2RGB)
  crop=Im.fromarray(z[268:412,889:1103].copy())
  proof.paste(crop,(230*i+8,y+30))
  d.text((i*230+115,y+14),['RGB   1:1','MP4   1:1'][j],font=fn,anchor='mm',fill='#e6ddf3')
  lineY=np.where(np.max(abs(z[300:380,996].astype(int)-z[300:380,989].astype(int)),axis=1)>0)[0]+300
  stats.append([j,5476+i,z[341,996].tolist(),z[341,989].tolist(),[int(lineY.min()),int(lineY.max())]])
 cap.release()
proof.save(OUT/'caret.png')
print(stats)