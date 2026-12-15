"""Technical scopes and source-matte checks for the act II additions."""
from pathlib import Path
import sys
import json
import time

import numpy as np
import cv2 as cv
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import blueprint, aubergine
from wbase import decode


def run():
    report={}
    src=decode(1230,2039)
    mm=np.indices((291,291))-145
    disc=(mm[0]**2+mm[1]**2)<145**2
    for f,rgb in enumerate(src,1230):
        copy=rgb.copy()
        test=blueprint if f<1634 else aubergine
        now=time.perf_counter()
        z=test.apply(f,copy)
        d=time.perf_counter()-now
        assert z.dtype==np.uint8 and z.shape==(720,1280,3)
        delta=cv.absdiff(rgb,z)
        assert not delta[:41].any() and not delta[665:].any(),f
        if 1856<=f<1940:assert not delta.any(),f
        if f in (1230,1324,1404,1637,2039):assert not delta.any(),f
        if 1829<=f<=1855:
            assert not delta[183:474,725:1016][disc].any(),f
        if 1956<=f<=2018:
            assert not delta[203:494,725:1016][disc].any(),f
        if not any(a<=f<=b for a,b in test.RANGES):continue
        info=report.setdefault(test.__name__,{'frames':0,'seconds':0,'max_pixels_changed':0,'no_op':[]})
        info['frames']+=1
        info['seconds']+=d
        pixels=cv.countNonZero(cv.cvtColor(delta,cv.COLOR_RGB2GRAY))
        if pixels==0:info['no_op'].append(f)
        info['max_pixels_changed']=max(info['max_pixels_changed'],pixels)
    print(report)
    (Path(__file__).resolve().parent/'qa'/'ii_checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')


if __name__=='__main__':run()

