"""Numerical checks only. Compare the actual source and decoded matrices."""
from pathlib import Path
import numpy as np, csv,json,hashlib
import render as r
import cv2 as cv
from PIL import Image
def digest(n):return hashlib.sha256(Path(n).read_bytes()).hexdigest()
d={'hashes':{n:digest(n) for n in ('raw.png','side.png','side_layer.py','render.py','80.mp4','frames.csv','lyrics.csv')}}
a,b=[np.asarray(Image.open(n).convert('RGBA')) for n in ['raw.png','side.png']]
assert not b[:10,:,3].any() and not b[:,-22:,3].any()
for name,x,y,w,h in [('eye',300,334,81,77),('stars',386,175,134,166),('costume',392,625,70,42),('root',355,105,12,11)]:
 d[name]=bool(np.array_equal(a[y:y+h,x:x+w],b[y+48:y+48+h,x:x+w]))
 assert d[name],name
d['wide']={}
for stage in ['pre','post']:
 rows=list(csv.DictReader(open(stage+'.csv')))
 assert len(rows)==1263
 d['wide'][stage]={}
 for shot in r.shots:
  group=[(float(v['wide_pct']),int(v['frame'])) for v in rows if v['shot']==shot['id']]
  d['wide'][stage][shot['id']]=[round(np.mean([p[0] for p in group]),4),round(max(group)[0],4),max(group)[1]]
 d[stage+'_seam']=rows[0]
 d[stage+'_4434']=rows[4434-3292]
# Dial clipping test by restoring the entire dial region using the same pre-dial buffer.
src=Path('render.py').read_text(encoding='utf8')
src=src[src.index('def hair('):src.index('@lru_cache',src.index('def hair('))]
scope=vars(r).copy()
exec(src.replace(" box(b,910,465"," b.paste(dial_back)\n box(b,910,465"),scope)
d['dial_changed_pixels']={}
for f in range(4055,4113):
 base=Image.new('RGB',(1280,720))
 z=base.copy();r.hair(base,f);scope['hair'](z,f)
 delta=np.any(np.array(base)!=np.array(z),axis=2)
 n=int(delta[347:377,400:432].sum()+delta[278:344,437:490].sum()+delta[40:108,50:735].sum())
 d['dial_changed_pixels'][f]=n
 assert not n,(f,n)
Path('technical.json').write_text(json.dumps(d,indent=2))
print(d['wide'])
