from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'WSY_VI_Pursuit_R3'))
import pursuit as g
from PIL import Image
import numpy as np
if sys.argv[1]!='orig':
    import vi_plant
    vi_plant.install(g)
for f in [5559,5574,5588,5593]:
    rgb=g.composite(f) if f!=5593 else g.window_pic(2).toarray(colorType=g.sk.ColorType.kRGBA_8888_ColorType)[:,:,:3]
    Image.fromarray(rgb).save(HERE/(sys.argv[1]+str(f)+'.jpg'),quality=95,subsampling=0)
