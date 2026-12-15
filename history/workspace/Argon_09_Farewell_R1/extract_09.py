"""Use the original 09 movement as the emission pass. No modifications or writes to the project."""
from plates import *
from functools import lru_cache
dst=out/'Emission'
Y,X=140,512
H,W=720-Y,1280-X
def traceflight(f):
 # Capture native, pre-rounded trajectories on return. Sorting matches the compositor exactly.
 q0,dis,_=load_original()
 z,pt=q0.sitter(f)
 a=I.new('RGBA',z.size)
 rec={}
 def onreturn(frame,event,arg):
  if event=='return' and frame.f_code is dis.flight.__code__:
   for key in ('x','y','xa','ya','xx','yy','u','v','p','radii','live','arrival','start','col','face'):
    rec[key]=frame.f_locals[key]
 old=sys.getprofile()
 try:
  sys.setprofile(onreturn)
  dis.flight(a,z,f,9,pt,(995,342),68,8360,8379,None)
 finally:sys.setprofile(old)
 mask=np.zeros((H,W),np.uint16)
 live=rec['live'];t=rec['p'];r=rec['radii'];x=rec['xa'];y=rec['ya']
 for i in np.flatnonzero(live)[np.argsort(t[live])]:
  mask[max(0,round(y[i]-r[i])-Y):round(y[i]+r[i])-Y,max(0,round(x[i]-r[i])-X):round(x[i]+r[i])-X]=i+1
 j=mask>0
 actual=np.array(a)[Y:,X:]
 assert (actual[j,3]==255).all()
 assert (rec['col'][mask[j]-1,:3]==actual[j,:3]).all()
 static=(actual[:,:,3]>150)&~j
 np.savez_compressed(dst/f'pass_{f}.npz',mask=mask,static=static,**rec)
 print(f,len(t),live.sum(),int(j.sum()),int(static.sum()),flush=True)
if __name__=='__main__':
 for f in range(8360,8379):
  traceflight(f)

