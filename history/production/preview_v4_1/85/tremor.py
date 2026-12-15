import render as r, importlib.util,hashlib,json,csv,math
import numpy as np
from pathlib import Path
spec=importlib.util.spec_from_file_location('old','../84/render.py')
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
def sha(a):return hashlib.sha256(a.tobytes()).hexdigest()
def capture(m,f):
 orig=m.arrow
 seen=[]
 def call(b,x,y,a):
  mask=r.I.new('RGBA',b.size)
  orig(mask,x,y,a)
  seen.append((x,y,a,sha(b),np.asarray(mask)[:,:,3],np.asarray(b)))
  orig(b,x,y,a)
 try:
  m.arrow=call
  frame=np.asarray(m.frame(f))
 finally:m.arrow=orig
 assert len(seen)==1
 return frame,seen[0]
with open('tremor.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['F','dx','x84','x85','y','deg','changed_px','outside_arrow','bbox_inclusive','tip_alpha_near_ruler','sha84','sha85'])
 for f in range(4103,4113):
  a,(x,y,t,h,u,b)=capture(old,f)
  c,(p,q,s,k,v,d)=capture(r,f)
  dx=round(5*math.sin(3*f))
  assert (x,y,t,h)==(p-dx,q,s,k) and (x,y,t)==(562,164,-24) and r.angle(f)==31.8
  assert np.array_equal(np.roll(u,dx,axis=1),v)
  diff=np.any(a!=c,axis=2)
  outside=int((diff & (u==0)&(v==0)).sum())
  assert not outside and bool(diff.any())==bool(dx)
  j,i=np.where(diff)
  box=[int(i.min()),int(j.min()),int(i.max()),int(j.max())] if len(i) else []
  # Visible dark rim of 7px ruler pointer after hair compositing.
  assert all(tuple(d[j,563,:3])==(20,25,40) for j in (166,167))
  contact=int(v[165:169,562:565].max())
  assert contact>=64
  row=[f,dx,x,p,y,r.angle(f),len(i),outside,box,contact,sha(a),sha(c)]
  print(row[:-2]);w.writerow(row)
