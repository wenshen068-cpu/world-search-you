from build import *
from motif import BUN
from PIL import ImageDraw, ImageFont
v=cv.VideoCapture(str(OUT))
def load(f):
 v.set(1,f)
 return Image.fromarray(v.read()[1][:,:,::-1])
font=ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',19)
out=Image.new('RGB',(900,5*218),'#151526')
d=ImageDraw.Draw(out)
for n,(x,y,a,e,h) in list(BUN.items())+[(10,(995,342,1,72,80))]:
 ox=(n-1)%2*450;oy=(n-1)//2*218
 d.text((ox+9,oy+7),f'#{n:02}' if n!=10 else 'BOOT',font=font,fill='#d2b8fb')
 for j,f in enumerate([a-1,a+1,e] if n<10 else [8426,0,73]):
  im=load(f)
  if j==2:
   spine=np.array(im)[y-41:y+42,x-1:x+2].astype(float)
   sat=(spine[:,:,2]-spine[:,:,1]).mean()
   print(n,f,x,y,round(sat,1));assert sat>40
  out.paste(im.crop((x-83,y-76,x+61,y+76)),(ox+3+j*148,oy+34))
  d.text((ox+44+148*j,oy+189),f'F{f:04}',font=font,fill='#dfd8c6')
out.save('A20_position.png')
end=Image.new('RGB',(1280,720))
for j,f in enumerate((8359,8379,8414,0)):
 end.paste(load(f).resize((640,360),Image.Resampling.LANCZOS),(640*(j%2),360*(j//2)))
end.save('A20_loop.png')
