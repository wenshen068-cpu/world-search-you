import cv2 as c
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
SRC=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1/assembly_23/WSY_A23_I-IX_F0000-8856.mp4'
import effect4
from PIL import Image as I
def collect(frames):
    video=c.VideoCapture(str(SRC))
    assert video.isOpened()
    video.set(1,min(frames))
    for f in range(min(frames),max(frames)+1):
        video.grab()
        if f in frames:
            ok,frame=video.retrieve()
            assert ok
            rgb=frame[:,:,::-1].copy()
            yield f, rgb, effect4.apply(f,rgb.copy())
    video.release()

def label(a,f,tag='',s=600):
    image=c.resize(a,(s,s*9//16),interpolation=c.INTER_AREA)
    caption=f'{tag} F{f}'
    c.rectangle(image,(0,0),(len(caption)*13+14,24),(26,27,53),-1)
    c.putText(image,caption,(6,18),0,.60,(255,239,185),1,c.LINE_AA)
    return image
if __name__=='__main__':
    frames=[4156,4168,4190,4213,4292,4316,4347,4369,4389,4415,4430,4435]
    seq=[];compare=[]
    for f,before,after in collect(frames):
        seq.append(label(after,f))
        if f in [4156,4213,4316,4415,4430]:
            compare.append(np.hstack([label(before,f,'A23',704),label(after,f,'W3/5/6',704)]))
    sheet=np.vstack([np.hstack(seq[i:i+2]) for i in range(0,len(seq),2)])
    I.fromarray(sheet).save(out/'press-review.jpg',quality=95,subsampling=0)
    I.fromarray(np.vstack(compare)).save(out/'press-ab.jpg',quality=95,subsampling=0)
