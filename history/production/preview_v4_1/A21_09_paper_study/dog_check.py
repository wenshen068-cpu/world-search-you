from sequence import *
import hashlib,importlib.util as il
r=D.parent/'A21_memory_R2'/'late'/'scene.py'
src=r.read_bytes()
spec=il.spec_from_file_location('source09',r); mod=il.module_from_spec(spec);spec.loader.exec_module(mod)
target=D/'fresh';target.mkdir(exist_ok=True)
info=[];components=[]
for f in range(8273,8360):
 a=I.new('RGBA',(1280,720));mod.foreground(a,f);a=a.crop((0,230,536,677))
 y=np.asarray(plate(f'p{f}'))
 x=np.asarray(a)
 if not np.array_equal(x,y):info.append([f,int(np.count_nonzero(np.any(x!=y,2)))])
 a.save(target/f'p{f}.png')
 if f>=8327:
    mask=np.uint8(np.asarray(mod.puppy(f))[:,:,3]>127)
    n,_,stats,_=cv.connectedComponentsWithStats(mask)
    components.append([f,sorted([int(v) for v in stats[1:,4] if v>10],reverse=True)])
(target/'pup_sha.txt').write_text(hashlib.sha256(src).hexdigest())
print(len(info),info[:5],info[-5:], [v for v in components if len(v[1])>1])
(target/'difference.json').write_text(json.dumps(dict(changed=info,components=components)))