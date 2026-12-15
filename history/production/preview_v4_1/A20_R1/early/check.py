import sys;sys.path.insert(0,'..')
import scene as s
from PIL import Image as I
o=I.new('RGB',(1600,1125))
for j,f in enumerate([556,583,609,627,1859,1887,1903,1931,3021,3057,3083,3108,3605,3632,3658,3699,5203,5221,5249,5273]):
 i=s.render(f,None);i.save(str(f)+'out.png');o.paste(i.resize((400,225)),(400*(j%4),225*(j//4)))
o.save('out.jpg',quality=91)