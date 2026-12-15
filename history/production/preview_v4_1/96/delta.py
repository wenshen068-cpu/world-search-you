"""Compare every source frame with 94. Recreate the 153 before-images and verify
their RGB hash before calculating their support. No imports execute in 94."""
from technical import *
import hem
from itertools import groupby
def runs(vals):
 return [[g[0],g[-1]] for k,a in groupby(enumerate(vals),lambda r:r[1]-r[0]) if (g:=[row[1] for row in a])]
def calc():
 baseline=obj('../94/source94')
 rb=Path('detail');rb.mkdir(exist_ok=True)
 keys_extra={7626,7627,7639,7650,7660,7666,7672,7680,7715,7726,7732,7736,7743,7746,7750,7756,7762,7763,7764,7765,7766,7779,7780}
 release,fade=hem.release,hem.fade
 a=hem.knockout()
 allow=np.zeros((720,1280),bool)
 allow[470:541,515:724]=np.asarray(a)>0
 hems=[];tops=[];proof={};diffs={};hold=[];gain={}
 def region(d):
  y,x=np.where(d);return [int(x.min()),int(y.min()),int(x.max()),int(y.max())] if len(x) else []
 for f in range(7626,7781):
  try:
   hem.release=lambda b,under:None;hem.fade=lambda f:1.
   bef=frame(f)
  finally:
   hem.release=release;hem.fade=fade
  assert digest(bef)==baseline[str(f)],f
  aft=frame(f);proof[str(f)]=digest(aft)
  if f in keys_extra:
   aft.save(rb/f'F{f}.png')
  if f>=7766 and f<=7779:hold.append(digest(aft))
  d=np.any(np.asarray(bef)!=np.asarray(aft),2)
  h=d&allow;l=d&~allow
  if h.any():hems.append(f)
  if l.any():
   tops.append(f)
   assert f in (7763,7764) and not l[41:].any() and not l[:,435:].any()
   plate=np.asarray(aft,dtype=float)[l]
   original=np.asarray(bef,dtype=float)[l]
   gain[f]=float(np.linalg.norm(plate-[239,236,230])/np.linalg.norm(original-[239,236,230]))
  if 7627<=f<=7779:
   assert not d[:470 if f not in [7763,7764] else 0].any()
   assert not d[541:].any()
   assert not d[470:494,:531].any()
   assert not d[525:530,710:].any()
   assert not d[470:,724:].any()
  diffs[str(f)]=[int(d.sum()),int(h.sum()),int(l.sum()),region(h),region(l)]
 assert len(set(hold))==1 and hems==list(range(7627,7780)) and tops==[7763,7764]
 assert not np.any(np.asarray(frame(7779))[538:541,515:724]!=np.asarray(old)[538:541,515:724])
 Path('support.json').write_text(json.dumps(dict(source=proof,stats=diffs,hem=runs(hems),top=runs(tops),text_relative_contrast=gain,hold=hold[0]),indent=1))
 print(len(hems),tops,gain,diffs['7779'])
if __name__=='__main__':calc()
