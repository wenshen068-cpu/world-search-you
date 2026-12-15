"""Check every #0006 frame at native size without recompressing or editing any source."""
from pathlib import Path
import sys,json
from PIL import Image
import numpy as np,cv2 as cv
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scene
from pin import tile
z,r=tile(scene.HEIGHT,0.,False)
alpha=np.array(z)[:,:,3]
a=alpha==255
p=np.maximum(np.array(z)[:,:,:3].astype(int),[20,25,40])[a]
last=None;drift={}; counts={}; maxes=[]; geometry={}
for f in range(5382,5594):
    im=scene.render(f)
    assert im.size==(1280,720) and im.mode=='RGB'
    q=np.asarray(im)
    lev=cv.cvtColor(q,cv.COLOR_RGB2GRAY)
    if last is not None:maxes.append((round(float(np.abs(lev.astype(float)-last).mean()),2),f))
    last=lev
    d=round(3*scene.prog(f,5509,5517))
    if 5383<=f<=5534:
        area=q[346+d-r:346+d+r,640-r:640+r][a]
        err=int(np.abs(area.astype(int)-p).max())
        if err:drift[f]=err
    count=int(np.sum(np.all(q[333:381,682:687]==scene.LINE_COLOR,axis=2)))
    if count:counts[f]=count
    assert (5476<=f<=5479)==bool(count)
    assert not np.any(np.all(q==[225,68,92],axis=2))
    if f in (5470,5476,5480,5508,5509):
        assert np.array_equal(q,np.array(Image.open(f'F{f}.png')))
result={'frames':212,'range':[5382,5593],'full_pin_pixels':int(a.sum()),'pin_drift':drift,'line_visible':counts,'top_mean_luma_delta':sorted(maxes,reverse=True)[:8]}
print(result)
Path('audit.json').write_text(json.dumps(result,indent=2))

