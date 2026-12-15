from build import *
from motif import BUN
from early import scene as early
from late import scene as late
from vi import scene as vi
src=cv.VideoCapture(str(A))
def raw(n,f):
 src.set(1,f)
 base=Image.fromarray(src.read()[1][:,:,::-1])
 return (early if n<6 else vi if n==6 else late).render(f,base).convert('RGB')
if __name__=='__main__':
 out=Image.new('RGB',(3*340,9*142))
 for n,(x,y,a,e,h) in BUN.items():
  for j,f in enumerate([a-1,a+1,e]):
   im=raw(n,f).crop((x-96,y-70,x+74,y+72))
   out.paste(im,(j*340,(n-1)*142))
   from PIL import ImageDraw
   ImageDraw.Draw(out).text((j*340+178,(n-1)*142+20),str((n,f,x,y)))
 out.crop((0,0,1020,1278)).save('spots.png')

