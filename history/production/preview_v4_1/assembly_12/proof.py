from localqa import *
from check_local import show
p=D/(full+'.mp4')
assert sha(p)==json.loads((D/(full+'_sources.json')).read_text())['output']
for i,(seg,lo,hi,source) in enumerate(parts):
 assert sha(source)==json.loads((D/(full+'_sources.json')).read_text())['segments'][i]['sha256']
 for f in [lo,hi,(lo+hi)//2]:
  a=next(readcap(p,1,f-3292));b=next(readcap(source,1,f-lo))
  assert np.array_equal(a,b),f
show(p,3292,[4553,4554,4555,4556,4563,4575],'join',None,380,3)
for i in range(4):
 show(p,3292,[a+int(k*(b-a)) for _,a,b in shots[11+i*3:14+i*3] for k in [.17,.52,.87]],'v'+str(i),None,332,3)
show(p,3292,[3292,3659,3850,3996,4088,4366,4430,4520,4554],'iv',None,332,3)
print('streams + seam frames verified')
