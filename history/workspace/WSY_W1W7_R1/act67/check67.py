"""Validate the isolated act 6 and act 7 plates against A23."""
from pathlib import Path
import sys
import json

import cv2 as cv
import numpy as np

sys.dont_write_bytecode=True
import effect67 as effect

root=Path(__file__).resolve().parent
source=root.parents[3]/'MV'/root.parents[1].name.removeprefix('MV-')/'production'/'preview_v4_1'/'assembly_23'/'WSY_A23_I-IX_F0000-8856.mp4'

def examine():
    cv.setNumThreads(1)
    cap=cv.VideoCapture(str(source))
    assert cap.isOpened(), source
    log={}
    for start,stop in effect.RANGES:
        cap.set(cv.CAP_PROP_POS_FRAMES,start-1)
        changed=[]
        edges=[]
        for f in range(start-1,stop+2):
            ok,frame=cap.read()
            assert ok and cap.get(cv.CAP_PROP_POS_FRAMES)==f+1
            base=cv.cvtColor(frame,cv.COLOR_BGR2RGB)
            result=effect.apply(f,base.copy())
            assert result.dtype==np.uint8 and result.shape==(720,1280,3)
            if not start<=f<=stop:
                assert np.array_equal(base,result)
                continue
            d=cv.absdiff(base,result)
            if f<6200:
                y=590 if f<=6110 else 446
                assert not d[:y].any()
                edges.append(round(float(d[y:y+2].mean()),3))
            elif f<6400:
                assert not d[146:].any()
            elif f<6600:
                assert not d[:424].any() and not d[644:].any()
                if f>=6513:
                    assert not d[:500].any() and not d[618:].any()
                    yy,xx=np.where(np.max(d,axis=2)>0)
                    assert np.min(np.hypot(xx-388,yy-346))>224
                    assert np.min(np.hypot(xx-924,yy-362))>226
            else:
                assert not d[90:].any()
            changed.append(int(cv.countNonZero(np.max(d,axis=2))))
        log[f'{start}-{stop}']={'frames':len(changed),'changed_pixels_max':max(changed),'changed_pixels_min':min(changed),'unchanged_frames':[start+i for i,n in enumerate(changed) if not n]}
        if edges:log[f'{start}-{stop}']['max_crop_edge_delta']=max(edges)
    cap.release()
    log['total']=sum(item['frames'] for item in log.values())
    print(log)
    (root/'qa'/'validation.json').write_text(json.dumps(log,indent=2),encoding='utf-8')

if __name__=='__main__':examine()

