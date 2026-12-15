from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'WSY_VI_Pursuit_R3'))
import pursuit as g
import vi_food
vi_food.install(g)
from PIL import Image
for n in sys.argv[1:]:
  z=g.composite(int(n)) if n!='win' else g.window_pic(1).toarray(colorType=g.sk.ColorType.kRGBA_8888_ColorType)[:,:,:3]
  Image.fromarray(z).save(D/(n+'.jpg'),quality=96)

