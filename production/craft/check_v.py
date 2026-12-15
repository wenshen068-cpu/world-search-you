"""Check the watch panel and the two mirrored mechanism cheeks."""
from pathlib import Path
import sys,json,time
import numpy as np,cv2 as cv
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from wbase import decode
import horology as h


def run():
    report={}
    for a,b in h.RANGES:
        start=time.perf_counter()
        pixels=[]
        for f,src in enumerate(decode(a-1,b+1),a-1):
            result=h.apply(f,src.copy())
            assert result.shape==(720,1280,3) and result.dtype==np.uint8
            delta=cv.absdiff(src,result)
            if f<a or f>b:
                assert not delta.any()
                continue
            if f<5200:
                # The resizing cursor sits between the watch and the paper.
                assert not delta[:,max(0,round(h.watch_x(f))+159):].any(),f
            else:
                assert not delta[:,237:1043].any(),f
                if f<5364:
                    assert not delta[:140].any() and not delta[573:].any()
                else:
                    gap=7+h.seq(f,5363,0,5366,9,5370,112,5376,430)
                    assert not delta[round(368-gap):round(364+gap)].any()
            pixels.append(int(cv.countNonZero(cv.cvtColor(delta,cv.COLOR_RGB2GRAY))))
        report[f'{a}-{b}']={'frames':len(pixels),'max_affected':max(pixels),'seconds':round(time.perf_counter()-start,2),'no_op':[i+a for i,p in enumerate(pixels) if not p]}
    print(report)
    (Path(__file__).resolve().parent/'qa'/'v_checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')


if __name__=='__main__':run()

