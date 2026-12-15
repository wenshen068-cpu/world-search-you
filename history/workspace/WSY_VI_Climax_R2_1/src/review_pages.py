"""Uncaptioned PNGs, and annotated index sheets. Frame IDs outside the picture area."""
from package import *
import math
R=ROOT/'review'
def status(k):
 if k>6111:return 'A20', '#8bd6c1'
 if 5753<=k<=5809 or 6094<=k<=6111:return 'R2.1','#ffc56b'
 return 'R2  LOCK', '#c3afff'
def sheet(path,nums,cols,width,roi=None,title=''):
 w=width
 hh=round(w*9/16) if not roi else round(w*(roi[3]-roi[1])/(roi[2]-roi[0]))
 gap=14;h=hh+49
 b=Image.new('RGB',((w+gap)*cols+gap,h*math.ceil(len(nums)/cols)+88),'#151930')
 d=ImageDraw.Draw(b)
 ft=lambda s:ImageFont.truetype(str(A/'mono.ttf'),s)
 d.text((16,15),'VI    R2.1    /    '+title,fill='#faf1dd',font=ft(28))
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
 with (R/'index.csv').open('w',encoding='utf-8-sig',newline='') as out:
  wr=csv.writer(out);wr.writerow(['全局帧','上下文版帧号','来源','未标注原图','文件SHA256'])
  for l,r,cols,sz,label in [(5750,5816,5,448,'INK'),(6094,6115,4,544,'RETURN')]:
   dest=R/f'F{l}-{r}';dest.mkdir(exist_ok=True)
   frames=list(range(l,r+1))
   for f in frames:
    src=P/f'{f}.png';dst=dest/f'F{f}.png'
    shutil.copyfile(src,dst)
    assert sha(src)==sha(dst) and Image.open(dst).size==(1280,720)
    wr.writerow([f,f-5559,status(f)[0],dst.relative_to(R).as_posix(),sha(dst)])
   assert len(list(dest.glob('F*.png')))==len(frames)
   sheet(R/f'F{l}-{r}.png',frames,cols,sz,title=label)
   for n in range(0,len(frames),12):
    group=frames[n:n+12]
    sheet(R/f'{label}_{group[0]}-{group[-1]}.png',group,3,640,title=label)
 sheet(R/'F6107-6113_detail.png',list(range(6107,6114)),1,1024,(128,428,1152,660),'KEY     /    1x')
 sheet(R/'F5806-5811_detail.png',list(range(5806,5812)),2,556,(300,299,856,610),'INK    /    1x')
 print('Reviewed file integrity: 67 + 22')
