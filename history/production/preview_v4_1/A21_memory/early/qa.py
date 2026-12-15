from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scene as s
from PIL import Image as I
def sheet(name,fs,w=560):
 n=2;h=round(w*.5625)
 b=I.new('RGB',(w*n,h*((len(fs)+1)//2)))
 for j,f in enumerate(fs):
  t=s.render(f,None)
  b.paste(t.resize((w,h),s.A),(w*(j%n),h*(j//n)))
 b.save(name+'.png')
if __name__=="__main__":
 if len(sys.argv)>1:
  for f in sys.argv[1:]:
   s.render(int(f),None).save(f'frame{f}.png')
 else:
  sheet('first',[580,624,1892,1929,3049,3084,3640,3666,5230,5259])
  sheet('pose',[3047,3059,3065,3066,3075,3084,3090,3103])

