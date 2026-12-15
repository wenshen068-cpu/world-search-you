"""Extract just the R3 screen drawings used by V-c/d, with no import side effects.
The resulting plate.py and local font are sufficient even without the R3 checkout.
Run only to regenerate the source snapshot from the recorded local versions.
"""
import ast, hashlib, json, shutil, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
WORKSPACE=HERE.parents[1]
R=WORKSPACE/'WSY_IV_V_Motion_R3'
PRESS=WORKSPACE/'WSY_VI_Climax_R2'
src={p.stem: p for p in [PRESS/'src/press.py',*[R/(k+'.py') for k in
     ('run','style','fifth','boards','act4','desktop','recovery')]]}
def extract(name, names):
    raw=src[name].read_text('utf-8-sig')
    root=ast.parse(raw)
    ret=[]
    for n in root.body:
        if isinstance(n,ast.FunctionDef) and n.name in names.split():
            start=min([n.lineno]+[i.lineno for i in n.decorator_list])
            ret.append('\n'.join(raw.splitlines()[start-1:n.end_lineno]))
    assert len(ret)==len(names.split()), (name,names)
    return '\n'.join(ret)+'\n'
def cut(name, left,right):
    s=src[name].read_text('utf-8-sig')
    return s[s.index(left):s.index(right,s.index(left))]
head='''"""Read-only extraction of project drawing functions. No upstream imports.
Origins and hashes are listed in inputs.json. The R3 controls outside the drawing area
and both handles are retained from the A23 stream itself.
"""
from pathlib import Path
import sys,os,re
from functools import lru_cache as cache
from contextlib import contextmanager
from math import *
from bisect import bisect_right
AS=Path(__file__).resolve().parent
LOCAL=Path(os.environ.get("WSY_SKIA_LIB",str(AS.parents[1]/"WSY_VI_Climax_R2"/"work"/"libs")))
if LOCAL.exists():sys.path.insert(0,str(LOCAL))
import skia as sk, numpy as np, cv2 as cv
cv.setNumThreads(1)
'''
part=head+cut('press',"N='#151930'","@cache(None)\ndef img")+extract('press','cross cursor')
part+=cut('desktop',"ink0='#1d2439'","def tx")
part+="ivory='#f7f3e9'; sand='#e4d9c6'; milk='#faf7ef'; umber='#624744'; plum='#4a2e64'\n"
part+=extract('style','steelbar')+extract('act4','ly')+extract('desktop','tx panel key meter trace nightdesk')
part+=extract('boards','shade paper')+extract('recovery','darkwin').replace('st.steelbar','steelbar')
raw=extract('recovery','inputs')
# Split the original function before the legacy shortcut and pointer. During
# mask construction a neutral proxy fills the ENTIRE originally occupied area.
body=raw[:raw.index(' if f<4766:\n  key(')]
body=body.replace('def inputs(f):','def inputs(f, adjust=lambda f,x,y:(x,y)):')
body=body.replace(' model=bisect_right',' side,yy=adjust(f,side,yy)\n model=bisect_right')
body=body.replace(' darkwin(side,yy,361,476,', ' darkwin(side,yy,361,476,')
part+=body+' return side,yy,hot,s\n'
# Reuse the original paper as foreground occlusion.
part+='def ribbon(f):\n'+raw[raw.index('  if f>=4834:'):]
part+='\n'
(HERE/'plate.py').write_text(part,encoding='utf8')
shutil.copyfile(PRESS/'assets/mono.ttf',HERE/'mono.ttf')
meta={str(p.relative_to(WORKSPACE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [*src.values(),PRESS/'assets/mono.ttf']}
meta['Gemini.png']=hashlib.sha256((HERE/'Gemini.png').read_bytes()).hexdigest()
(HERE/'inputs.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False),encoding='utf8')

