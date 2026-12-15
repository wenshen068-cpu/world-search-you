from run import *
import act4,style
from PIL import Image,ImageDraw
p=Image.new('RGB',(1536,288*6))
for j,f in enumerate([5276,5283,5318,5338,5345,5351,5357,5362,5365,5368,5371,5374,5376,5378,5379,5380,5381,5382]):
 if f==5382:
  v=cv.VideoCapture(str(src));v.set(1,f);im=Image.fromarray(cv.cvtColor(v.read()[1],cv.COLOR_BGR2RGB))
 else: im=Image.fromarray(render(lambda f:style.scene(index(f),f,draw),f,scale=1))
 im=im.resize((512,288));ImageDraw.Draw(im).text((12,12),str(f),'red')
 p.paste(im,(j%3*512,j//3*288))
p.save(out/'bridge.jpg',quality=92)

