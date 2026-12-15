"""The clock still traverses exactly 150 frames. The replay cel has a three-call closing gesture."""
from core23 import *
sys.path.insert(0,str(show/'Revision_R4'))
import ix as dog
dog.newclock()
os.environ['NUMBA_CACHE_DIR']=str(d/'cache')
e=dog.ep
clock={int(i):k for i,k in json.loads((a22/'qa/IX_pose_map.json').read_bytes()).items()}
for f in clock:assert clock[f]==dog.timecode(f)
def key(k):
 return k+63 if 8365<=k<8414 else k
def animation():
 audit={};debug={}
 for f,z in native(9,8482,8709):
  k=clock[f];j=key(k)
  audit[f]=dict(clock=k,pose=j)
  if j!=k:
   b=e.mix(e.late,e.mid,1.-e.play(f)) if f<8560 else e.mid.copy()
   # Recompose on the proper empty paper. Leave the pointer, track, type and hair outside the matte.
   test=b.copy()
   dog.left(test,f)
   sl=np.s_[230:627,:512]
   err=int(cv.absdiff(z[sl],test[sl]).max())
   assert err<2,(f,k,err)
   a=dog.pose(j)
   e.alpha(b,a,0,230)
   z[sl]=b[sl]
   if f<8560:debug[f]=(k,j)
  yield f,z
 print('reverse',debug,flush=True)
 assert [audit[f]['pose'] for f in [8665,8678,8691]]==[8433,8446,8459]
 assert all(audit[f]['pose']==8336 for f in range(8520,8528))
 assert len(set(k['clock'] for f,k in audit.items() if f>=8560))==150
 (qadir/'dog23.json').write_text(json.dumps(audit,indent=1))
if __name__=='__main__':renderpatch('IX_calls',8482,8709,animation(),[8495,8499,8503,8665,8678,8691])

