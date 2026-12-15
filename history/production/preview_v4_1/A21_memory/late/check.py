"""Audit decoded lossless parts against each staged scene. Run once all parts exist."""
import json
from sample import *
import make
def inspect():
    report={}
    for n in (7,8,9):
        first,end=make.RUN[n]
        k=0
        dif=[]
        pending=not make.part(n).exists()
        frames=(render(frame,im) for frame,im in enumerate(make.frames(make.BASE,first,end),first)) if pending else make.frames(make.part(n),0,end-first)
        for f,im in enumerate(frames,first):
            a=np.array(im)
            assert im.size==(1280,720)
            if f in [6504,6528,6546,6602,6619,7759,7763,7792,7802,7810,8359,8378,8414,8426]:
                assert np.array_equal(a,np.asarray(render(f,I.new('RGBA',im.size)))),f
            if 8414<=f<=8426:
                assert np.all(a[298:386,993:998]==[156,106,247]),f
            scale=cv.resize(a,(320,180),interpolation=cv.INTER_AREA)
            if k:dif.append([f,float(np.mean(cv.absdiff(scale,prev)))])
            k+=1
            prev=scale
        assert k==end-first+1
        report[n]=dict(source="render" if pending else "lossless",frames=k,top_mean_change=sorted(dif,key=lambda x:-x[1])[:5])
    z=clear();support['dog'](z,8359)
    b=clear();put(b,z.resize((960,540),L),297,180)
    report['line_9']={'min_pre_alpha':int(np.asarray(b)[298:386,993:998,3].min()),'line_pixels_per_frame':440,'all_13_match':True}
    (HERE/'checks.json').write_text(json.dumps(report,indent=2))
    print(report)
if __name__=='__main__':inspect()

