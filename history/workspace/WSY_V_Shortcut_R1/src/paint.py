"""Rebuild R3 controls, render the replacement in premultiplied layers, then
produce a soft, spatially limited replacement matte for the A23 YUV master."""
import sys, os, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import plate as p
from plate import np,cv,sk,seq,q,box,tr
from device import actor
from motion import panel_motion,state,pointer,FIRST,LAST
ROOT=Path(__file__).resolve().parents[1]
CACHE=ROOT/'work'/'render'
SS=3

def origin(f):
    # Areas under the former R3 controls, including the earlier mouse path.
    if f<4766:
        box(63,567,257,71,'#ffffff')
        x=seq(f,4693,627,4708,863,4723,704,4730,633,4743,939,4754,693,4765,219)
        y=seq(f,4693,426,4708,272,4726,237,4736,121,4750,295,4765,590)
        p.cursor(x,y,-21,1.3,4725<=f<=4729 or f>=4763)
    else:
        y=seq(f,4766,571,4774,382,4781,469,4787,383,4795,406,4806,464,4810,375,4814,470,4819,344,4825,391,4835,387)
        x=seq(f,4766,188,4775,425)
        if f>=4772:
            for d in (-1,1):box(x+d*126-64,y+22,128,634-y-22,'#ffffff')
        with tr(x,y,seq(f,4803,0,4809,-6,4815,6,4824,0)):
            w=seq(f,4766,246,4776,523)
            box(-w/2-2,-58,w+9,128,'#ffffff')
        p.cursor(seq(f,4766,219,4778,392,4813,560,4824,675,4836,625),
                 y-27-183*p.sin(p.pi*q(f,4814,4834)),
                 seq(f,4814,-21,4824,94,4840,4),1.4)
    if 4719<=f<4756:
        old=seq(f,4708,794,4722,706,4732,428,4740,841,4749,684,4756,848)
        y=seq(f,4710,133,4729,154,4737,114,4751,175,4764,88)
        new,_=panel_motion(f,old,y)
        for xx in (old,new):
            box(xx-4,y-2,378,491,'#ffffff')
            box(xx-102,y-4,411,168,'#ffffff')

def layer(f):
    # The new metalwork and cursor are natively built at 3x. Only the active
    # region of that layer is allocated. Area filtering uses premultiplied alpha.
    l,r,b=32,900,663
    if f<4766:r=1100
    top=76 if f<4761 else (322 if f<=4769 else 132)
    s=SS
    saved=p.b
    sf=sk.Surface((r-l)*s,(b-top)*s)
    p.b=sf.getCanvas();p.b.clear(0);p.b.scale(s,s);p.b.translate(-l,-top)
    actor(f)
    assert p.b.getSaveCount()==1
    p.b=saved
    ar=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    a2=cv.resize(ar,(r-l,b-top),interpolation=cv.INTER_AREA)
    assert not any(np.any(edge>2) for edge in [a2[0,:,3],a2[-1,:,3],a2[:,0,3],a2[:,-1,3]]),f
    return a2,l,top

def build(f):
    m=sk.Surface(1280,720)
    p.b=m.getCanvas();p.b.clear(0);origin(f)
    mask=m.makeImageSnapshot().toarray()[:,:,3].copy()
    rgba,x,y=layer(f)
    h,w=rgba.shape[:2]
    cv.max(mask[y:y+h,x:x+w],rgba[:,:,3],dst=mask[y:y+h,x:x+w])
    # Enough extra margin to clear A23's earlier 4:2:0 filter and ringing.
    mask=cv.dilate(np.uint8(mask>1)*255,np.ones((17,17),'uint8'))
    mask=cv.GaussianBlur(mask,(13,13),2.2); mask[:65]=0;mask[674:]=0
    def screen(f):
        p.nightdesk(f)
        p.inputs(f,panel_motion)
        image=sk.Image.fromarray(rgba,colorType=sk.ColorType.kRGBA_8888_ColorType,
                                 alphaType=sk.AlphaType.kPremul_AlphaType)
        p.b.drawImage(image,x,y)
        p.ribbon(f)
    rgb=p.render(screen,f,scale=1)
    # The incoming paper is a foreground object; its track and typography
    # remain those of the source. The two supporting feet recede behind it.
    result=cv.merge((*cv.split(rgb),mask))
    np.save(CACHE/f'{f}.npy',result)
    return f

def paint(frames,workers=3):
    CACHE.mkdir(exist_ok=True,parents=True)
    start=time.monotonic()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,f in enumerate(pool.map(build,frames)):
            if i%20==0 or i==len(frames)-1:print('F%d   %.1fs'%(f,time.monotonic()-start),flush=True)

if __name__=='__main__':
    frames=list(map(int,sys.argv[1:])) or list(range(FIRST,LAST+1))
    paint(frames)

