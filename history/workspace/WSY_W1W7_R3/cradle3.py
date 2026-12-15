"""The cat keeps the original paw breathing cycle and roll-up mask."""
from pen import *
RANGES=[(2565,2622)]
cat=module('felis',PRE/'76/render.py')
@cache(8)
def art(n):return I.open(PRE/f'76/cache/{n}.png').convert('RGBA')
cat.art=art
cel=sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy((ROOT/'art/cradle_ink.png').read_bytes()))
@cache(30)
def pose(front,dy):
 p=Page(656,496,2)
 with p.tr(-6,231+dy,0,668/2022):
  def printcel():
   p.c.drawImage(cel,0,0,sk.SamplingOptions(sk.FilterMode.kLinear))
  if not front:
   printcel()
   shade=mat(radial(0,0,1,('#622844',.46),('#7a3c51',.28),('#743d54',0)))
   shade.setBlendMode(sk.BlendMode.kSrcATop)
   for x,y,a,b in [(1155,386,578,191),(631,306,147,119)]:
    with p.tr(x,y,0,a,b):p.c.drawCircle(0,0,1,shade)
  else:
   with p.clip([(600,532),(711,446,799,503,922,435),(1139,240),(1160,437),(1174,453,1169,468,1160,472),(1194,474,1197,512,1188,514),(1166,532),(1210,588),(1285,678),(568,674)]):printcel()
 return p.done()
def apply(f,rgb):
 y=seq(f,2576,0,2585,-1.2,2588,1,2593,0)
 cat.palms=lambda front:pose(front,round(y*4)/4)
 bottom=round(590-140*cat.prog(cat.tick(f,2603),2603,2623))
 img=cat.catpic(f)
 if f<2605:
  p=Page(266,30,3)
  p.r(2,2,262,25,'#f3ecdc',K,1,2)
  p.r(2,2,9,25,K);p.r(255,2,9,25,K)
  p.print(133,14.2,'SCALE: 1:1 // PALM_SIZE',K,16.7)
  lab=p.done()
  img.paste(lab,(195,457),lab)
 rgb[92+274:bottom-2,122:778]=np.asarray(img)[274:bottom-94]
 return rgb

