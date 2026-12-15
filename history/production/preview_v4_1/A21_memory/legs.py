from make import *
from foot import socket,mount
def check():
 framesets=[]
 for f,im in enumerate(frames(part(12),84,139),8511):
  x,y,_=socket(f)
  m=im.crop((x-18,y-14,x+18,y+14))
  h=min(28,max(0,674-y+14))
  if h>0:
   assert np.array_equal(np.array(m)[:h],np.array(mount())[:h]),f
  framesets.append([f,x,y,h])
  if f%2==1:
   a=im.crop((258,531,406,711))
   d=ImageDraw.Draw(a);d.rectangle((0,0,46,15),'#241936');d.text((3,1),str(f),fill='#f9db9b')
   if f==8511:out=Image.new('RGB',(148*7,180*4))
   i=(f-8511)//2;out.paste(a,(148*(i%7),180*(i//7)))
 out.save(QC/'legs_8511-8566.png')
 print('first hidden:',next(i for i in framesets if i[-1]==0))
 with (QC/'legs_8511-8566.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['frame','x','y','visible_mount_rows']);w.writerows(framesets)
if __name__=='__main__':check()
