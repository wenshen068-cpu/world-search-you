"""Sample the actual in-work 4:2:0 replacements, not the vector test drawings."""
from pathlib import Path
import sys
import cv2 as cv
import numpy as np

ROOT=Path(__file__).resolve().parent
WORK=ROOT.parent/'work'
cv.setNumThreads(1)
specs=[
    ('blueprint',1284,(162,223,1162,617)),
    ('blueprint',1509,(161,220,1161,614)),
    ('aubergine',1679,(190,45,919,405)),
    ('aubergine',1787,(55,75,1075,587)),
    ('aubergine',1848,(564,86,1215,559)),
    ('aubergine',1974,(210,300,605,660)),
    ('horology',5000,(285,128,724,533)),
    ('horology',5354,(27,134,349,568)),
    ('vi',5515,(338,4,926,513)),
    ('vi',5651,(474,11,1256,687)),
    ('vi',5708,(477,0,1117,361)),
    ('vi',5753,(415,7,939,531)),
]


def frame(label,f):
    for p in WORK.glob(label+'_*.yuv'):
        _,a,b=p.stem.rsplit('_',2)
        a,b=int(a),int(b)
        if not a<=f<=b:continue
        assert p.stat().st_size==1382400*(b-a+1)
        with p.open('rb') as stream:
            stream.seek((f-a)*1382400)
            v=np.frombuffer(stream.read(1382400),np.uint8).astype(np.float32)
        y=(v[:921600].reshape(720,1280)-16)*(255/219)
        cb,cr=[(cv.resize(ch.reshape(360,640),(1280,720),interpolation=cv.INTER_CUBIC)-128)*(255/224)
              for ch in np.split(v[921600:],2)]
        return np.uint8(np.clip(np.stack([y+1.5748*cr,y-.187324*cb-.468124*cr,y+1.8556*cb],axis=2).round(),0,255))
    raise FileNotFoundError(label,f)


if __name__=='__main__':
    frames=[]
    for label,f,(l,t,r,b) in specs:
        v=frame(label,f)[t:b,l:r]
        scale=min(460/v.shape[1],287/v.shape[0])
        v=cv.resize(v,(round(v.shape[1]*scale),round(v.shape[0]*scale)),interpolation=cv.INTER_AREA)
        card=np.full((324,480,3),[18,23,40],np.uint8)
        y=28+(287-v.shape[0])//2;x=(480-v.shape[1])//2
        card[y:y+len(v),x:x+v.shape[1]]=v
        cv.putText(card,f'F{f}',(12,18),cv.FONT_HERSHEY_DUPLEX,.47,(246,210,143),1,cv.LINE_AA)
        frames.append(card)
    z=np.vstack([np.hstack(frames[i:i+3]) for i in range(0,len(frames),3)])
    cv.imencode('.jpg',z[:,:,::-1],[cv.IMWRITE_JPEG_QUALITY,97])[1].tofile(ROOT/'qa'/'craft_final.jpg')

