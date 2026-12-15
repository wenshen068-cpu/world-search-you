"""Regenerate the close-up directly from 98 with an independently registered enamel pin."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D.parent),str(D.parents[1]/'98')]
import curl as c
from pin import draw_pin
from PIL import Image as I,ImageDraw as D0,ImageFilter
import numpy as np,cv2 as cv
cv.setNumThreads(1)
def prepare():
    b=c.head().copy()
    # Recover the flowing section behind all three stars, using the smooth line field of the side lock.
    m=I.new('L',b.size)
    pts=[(459,101),(486,132),(522,140),(508,161),(521,176),(507,200),(498,195),(496,219),(465,204),(453,212),(437,199),(439,176),(425,170),(427,161),(455,142)]
    D0.Draw(m).polygon([(round((x-270)*c.ZOOM),round(y*c.ZOOM)) for x,y in pts],255)
    px=np.array(b)
    yy,xx=np.mgrid[:b.height,:b.width].astype('f')
    # The upper arc mirrors the lower right long-hair hatching around a progressively bending centre.
    x=xx/c.ZOOM+270;y=yy/c.ZOOM
    t=x-.28*(y-149)
    shade=np.clip((t-430)/82,.01,1)
    iris=(t+(.0025*(y-128)**2)+np.sin(x*.1)*.5)
    depth=(np.cos(iris*1.19)*.5+.5)**4
    z=np.clip(np.array([193,105,235])+np.stack([8*shade,4*shade,14*shade],2)-depth[:,:,None]*np.array([57,46,46]),0,255)
    px[:,:,:3]=z.astype('uint8')
    px[:,:,3]=255
    b.paste(I.fromarray(px),(0,0),m.filter(ImageFilter.GaussianBlur(2)))
    draw_pin(b, (481-270)*c.ZOOM,152*c.ZOOM,327,5)
    return b
if __name__=='__main__':
    replacement=prepare()
    c.head=lambda:replacement
    target=D/'tuft';target.mkdir(exist_ok=True)
    for f in range(7727,7754):
        c.fx.clean(c.h(f)).save(target/f'{f}.png',compress_level=1)
