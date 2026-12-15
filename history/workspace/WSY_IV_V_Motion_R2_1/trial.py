from run import *
import style
from PIL import Image
def sample(fs):
 page=Image.new('RGB',(3*512,((len(fs)+2)//3)*289))
 for k,f in enumerate(fs):
  i=index(f)
  im=Image.fromarray(render(lambda f:style.scene(i,f,draw),f,scale=1)).resize((512,288),Image.Resampling.LANCZOS)
  page.paste(im,(k%3*512,k//3*289))
 page.save(out/'draft.jpg',quality=93)
sample([3296,3390,3436,3576,3835,3896,4048,4112,4135,4180,4426,4463,4617,4675,4734,4960,5037,5091,5144,5292,5351])
