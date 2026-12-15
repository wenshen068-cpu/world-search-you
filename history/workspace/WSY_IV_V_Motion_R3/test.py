from run import *
import act4,style
from PIL import Image,ImageDraw
def sheet(fs,fn,w=416,col=3):
 h=w*9//16
 p=Image.new('RGB',(col*w,(len(fs)+col-1)//col*h))
 for j,f in enumerate(fs):
  im=Image.fromarray(render(lambda f:style.scene(index(f),f,draw),f,scale=1)).resize((w,h))
  ImageDraw.Draw(im).text((10,13),str(f),'red')
  p.paste(im,(j%col*w,j//col*h))
 p.save(out/(fn+'.jpg'),quality=91)
if __name__=='__main__':sheet(list(map(int,sys.argv[2:])),sys.argv[1])

