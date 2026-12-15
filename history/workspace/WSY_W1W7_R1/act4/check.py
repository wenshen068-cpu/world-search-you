"""Run all effect frames against A23. Check for frame number drift and material crossing the RATE_LIMIT sign."""
from review import SRC
import cv2 as c
from time import perf_counter
import numpy as np
import effect4 as module
v=c.VideoCapture(str(SRC)); assert v.isOpened()
allframes=[]; values=[]; changed=[]; times=[]
for a,b in module.RANGES:
    v.set(1,a)
    for f in range(a,b+1):
        ok,frame=v.read()
        assert ok and int(v.get(1))==f+1
        base=frame[:,:,::-1].copy()
        start=perf_counter()
        out=module.apply(f,base.copy())
        times.append(perf_counter()-start)
        assert out.dtype==np.uint8 and out.shape==(720,1280,3)
        delta=c.absdiff(out,base)
        assert not delta[:35,:750].any() and not delta[0:29,1040:].any()
        # central sign and its lettering, excluding the overlaid unframed storm
        if f>=4430:
            dt=f-4430
            y=module.seq(dt,0,-127,4,55,13,365,16,309,21,329)
            a=-7+2*module.exp(-dt*.12)*module.sin(dt*1.3)
            points=module.affine(638,y,1,a)(module.rectangle(-515,-94,514,91))
            m=np.zeros(delta.shape[:2],'uint8')
            c.fillConvexPoly(m,np.rint(points).astype('i'),255)
            assert not c.bitwise_and(delta,delta,mask=m).any()
        if delta.any():changed.append(f)
        allframes.append(f)
        values.append(delta.mean())
    print('done',f,'range cumulative seconds',round(sum(times),2),flush=True)
v.release()
print(len(changed),'frames with differences',len(allframes),'processed')
print('mean ms',round(1000*np.mean(times),3),'peak ms',round(1000*np.max(times),3))
print('mean difference',round(np.mean(values),3),'max',round(np.max(values),3),'at',allframes[np.argmax(values)])
print('no-op frames',[k for k in allframes if k not in changed])

