"""Uncaptioned PNGs, and annotated index sheets. Frame IDs outside the picture area."""
from package import *
import math
R=ROOT/'review'
def status(k):
 if k>6111:return 'A20', '#8bd6c1'
 if 5978<=k<=5981:return 'EDGE','#8bd6c1'
 if k in (6024,6025,6050,6051,6076,6077):return 'HIT / STOP','#ffbe61'
 if 6009<=k<=6093:
  from kinetics import motion
  t=motion(k)
  return ('LAUNCH' if k<=6017 else 'BREAK' if t.b>=0 else 'LOAD' if t.h>=2 else 'DIVE'),('#8bd6c1' if t.b>=0 else '#fff1df')
 return 'R2.1 LOCK', '#c3afff'
def sheet(path,nums,cols,width,roi=None,title=''):
 w=width
 hh=round(w*9/16) if not roi else round(w*(roi[3]-roi[1])/(roi[2]-roi[0]))
 gap=14;h=hh+49
 b=Image.new('RGB',((w+gap)*cols+gap,h*math.ceil(len(nums)/cols)+88),'#151930')
 d=ImageDraw.Draw(b)
 ft=lambda s:ImageFont.truetype(str(A/'mono.ttf'),s)
 d.text((16,15),'VI    R2.2    /    '+title,fill='#faf1dd',font=ft(28))
 d.text((b.width-16,21),'F%d - F%d    /    %d FRAMES'%(nums[0],nums[-1],len(nums)),fill='#c3afff',font=ft(21),anchor='rt')
 d.line((16,65,b.width-16,65),fill='#64638e',width=1)
 for idx,n in enumerate(nums):
  x=gap+idx%cols*(w+gap);y=72+(idx//cols)*h
  label,col=status(n)
  d.text((x,y),'F%d'%n,fill=col,font=ft(21))
  d.text((x+w-2,y+2),label,fill=col,font=ft(18),anchor='rt')
  im=Image.open(P/f'{n}.png')
  if roi:im=im.crop(roi)
  if im.size!=(w,hh):im=im.resize((w,hh),Image.Resampling.LANCZOS)
  b.paste(im,(x,y+32))
 b.save(path,compress_level=3)
if __name__=='__main__':
 R.mkdir(exist_ok=True)
 sheet(R/'impacts_F6009-6095_all.png',list(range(6009,6096)),6,480,title='LAUNCH   +   THREE IMPACTS')
 for l,h,t in [(6009,6043,'01   /   PRESS   +   MACHINE'),(6044,6069,'02   /   Ar 18'),(6070,6095,'03   /   (you)')]:
  sheet(R/f'impacts_F{l}-{h}.png',list(range(l,h+1)),4,640,title=t)
 sheet(R/'face_F5977-5982.png',list(range(5977,5983)),2,640,title='REGISTER')
 sheet(R/'return_F6109-6112.png',list(range(6109,6113)),1,1024,(128,428,1152,660),'KEY   /   1x')

