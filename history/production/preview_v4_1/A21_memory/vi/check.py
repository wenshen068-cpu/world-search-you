from pathlib import Path
import sys
from PIL import Image, ImageDraw
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scene
ff=(5382,5385,5389,5391,5395,5400,5421,5454,5470,5471,5472,5473,5474,5475,5476,5477,5478,5479,5480,5494,5508,5509,5517,5535,5559,5593)
can=Image.new('RGB',(4*400,7*225),'#efece6')
focus=Image.new('RGB',(4*240,3*206),'#efece6')
for i,f in enumerate(ff):
 im=scene.render(f)
 im.save('F%d.png'%f)
 can.paste(im.resize((400,225),Image.Resampling.LANCZOS),((i%4)*400,(i//4)*225))
 ImageDraw.Draw(can).text(((i%4)*400+4,(i//4)*225+2),str(f),fill='#47265a')
 if 5470<=f<=5480 or f==5509:
  j=f-5470 if f<5509 else 11
  focus.paste(im.crop((538,250,778,456)),((j%4)*240,(j//4)*206))
  ImageDraw.Draw(focus).text(((j%4)*240+4,(j//4)*206+2),str(f),fill='#47265a')
  print(f,np.sum(np.all(np.array(im)[333:381,682:687]==scene.LINE_COLOR,axis=-1)))
can.save('contact.png');focus.save('focus.png')

