from pen import *
sys.path.insert(0,str(ROOT.parent/'WSY_IV_V_Motion_R3'))
import boards as b,style,act4 as g,desktop as d
def clean(i,f):d.bed(f,0,.1)
zer=b.render(lambda f:style.scene(5,f,clean),3709,scale=1)
I.fromarray(zer[125:615,385:847]).save(ROOT/'art/platen.png')
I.fromarray(src(3756)[125:615,385:847]).save(ROOT/'art/finalpalm.png')
I.fromarray(src(3708)[125:615,385:847]).save(ROOT/'qa/start.png')
for f in [3694,3702]:
 I.fromarray(src(f)[145:280,700:844]).save(ROOT/f'art/glint{f}.png')
print(g.h.palm().getbbox())
