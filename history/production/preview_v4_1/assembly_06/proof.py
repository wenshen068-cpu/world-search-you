from assemble import *
from PIL import Image,ImageDraw
files=sorted((D/'QA_UI_108').glob('*/*.png'),key=lambda p:p.stem)[36:]
for k in range(0,72,12):
 sheet=Image.new('RGB',(1200,964))
 for i,p in enumerate(files[k:k+12]):
  x=i%3*400;y=i//3*241
  sheet.paste(Image.open(p).resize((400,225)),(x,y))
  ImageDraw.Draw(sheet).text((x+2,y+225),p.stem)
 sheet.save(D/f'proof{k//12}.jpg',quality=94)

