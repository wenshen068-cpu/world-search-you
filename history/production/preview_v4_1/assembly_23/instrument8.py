"""Draw on the rail first. Let actual painted metal and the spectrum mask its ink."""
from core23 import *
import inspect,textwrap
sys.path.insert(0,str(show))
import epilogue as ep
a=ep.a
import atelier
code=textwrap.dedent(inspect.getsource(a.bench))
changes=[
 ('if 75<px<1206 and (f>8170 or abs(px-x)>135 or f<7916):','if 25<px<1255:'),
 ('if not s or not 75<px<1206 or (7916<=f<=8170 and abs(px-x)<133) or (8040<=f<=8150 and px<617):continue','if not s or not 25<px<1255:continue')]
for old,new in changes:
 assert code.count(old)==1
 code=code.replace(old,new)
assert 'abs(px-x)' not in code
# Only alter the module in this isolated build. The existing renderer draws the solid carriage last.
exec(compile(code,'A23_bench','exec'),vars(a))
def placed(text,x,y,*args,**kwargs):
 if text.startswith('ATMOS_RATIO'):y=518
 return atelier.track(text,x,y,*args,**kwargs)
a.track=placed
def stream():
 for f in range(7896,8200):yield f,ep.eight(f)
if __name__=='__main__':
 if 'bake' in sys.argv:renderpatch('VIII_instrument',7896,8199,stream(),[7916,7937,7956,7979,7990,8001,8024,8040,8118,8170,8183,8199])
 else:
  for f in (7923,7958,7982,8004,8036,8040,8118,8179):
   z=ep.eight(f);checktile(z,'meter'+str(f))

