from splice import *
from PIL import Image, ImageDraw, ImageFont
name=out/'R3_VI_F5321-6220.mp4'
a=[5381,5384,5396,5410,5424,5432,5446,5451,5452,5457,5465,5471,5476,5479,5482,5487,5498,5508,5509,5515]
b=[5521,5534,5535,5548,5558,5559,5571,5593,5594,5609,5621,5635,5648,5656,5664,5667,5672,5676,5681,5682]
c=[5685,5696,5710,5723,5735,5747,5748,5753,5756,5769,5776,5785,5794,5799,5803,5808,5809,5810,5811,5819]
d=[5446,5451,5452,5454]
pts=set(a+b+c+d)
im={}
cap=cv2.VideoCapture(str(name))
q0=[]
for f in range(5321,6221):
 ok,o=cap.read();assert ok
 if f in pts:im[f]=Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGR2RGB))
 if f>=5381 and f<5813:
  y=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY)
  if f!=5381:q0.append((round(float(cv2.absdiff(g,y).mean()),2),f))
  g=y
cap.release()
def grid(at,file,w=380,n=4):
 h=round(w*9/16)
 z=Image.new('RGB',(w*n,(h+21)*(len(at)//n)),(22,21,40))
 d=ImageDraw.Draw(z)
 font=ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',16)
 for k,f in enumerate(at):
  x=k%n*w;y=k//n*(h+21)
  z.paste(im[f].resize((w,h),Image.Resampling.LANCZOS),(x,y))
  d.text((x+9,y+h+1),'F'+str(f),fill='#ffda90',font=font)
 z.save(out/file,quality=95,subsampling=0)
grid(a,'01_Argon.jpg');grid(b,'02_windows.jpg');grid(c,'03_key.jpg');grid(d,'Argon_YOU.jpg',632,2)
print('Mean absolute gray deltas',sorted(q0,reverse=True)[:8])
