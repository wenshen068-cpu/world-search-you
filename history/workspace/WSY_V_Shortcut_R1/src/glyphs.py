"""The five silhouettes, in the 146 x 40 source screenshot's coordinates.
The arrow uses one compound path with an actual counter. No replacement font.
"""
from functools import lru_cache
import plate as p
from plate import sk
CX,CY=108.5,16.6
L='M 90.57 9.12 L 92.56 9.12 C 90.76 11.39 89.75 13.80 89.75 16.62 C 89.75 19.56 90.85 22.08 92.58 24.08 L 90.56 24.08 C 88.67 22.03 87.58 19.47 87.58 16.60 C 87.58 13.62 88.68 11.00 90.57 9.12 Z'
CTRL='M 92.52 15.62 L 95.31 10.17 L 97.73 10.17 L 100.54 15.62 L 98.28 15.62 L 96.54 12.03 L 94.80 15.62 Z'
SHIFT='M 106.04 10.62 L 111.13 16.05 L 108.62 16.05 L 108.62 23.01 L 103.39 23.01 L 103.39 16.05 L 100.95 16.05 Z M 106.04 12.28 L 103.59 14.85 L 104.65 14.85 L 104.65 21.85 L 107.38 21.85 L 107.38 14.85 L 108.50 14.85 Z'
M='M 111.61 22 L 111.61 10.17 L 114.51 10.17 L 117.61 19.55 L 120.77 10.17 L 123.64 10.17 L 123.64 22 L 121.49 22 L 121.49 15.46 Q 121.49 14.62 121.63 13.05 L 118.74 22 L 116.47 22 L 113.61 13.05 Q 113.75 14.62 113.75 15.46 L 113.75 22 Z'
R='M 126.58 9.12 L 124.56 9.12 C 126.36 11.39 127.45 13.80 127.45 16.62 C 127.45 19.56 126.34 22.08 124.55 24.08 L 126.58 24.08 C 128.45 22.03 129.59 19.47 129.59 16.60 C 129.59 13.62 128.47 11.00 126.58 9.12 Z'
@lru_cache(None)
def paths():
    return tuple(p.svg(st) for st in (L,CTRL,SHIFT,M,R))

def draw_face(x,y,unit,color):
    with p.tr(x,y,0,unit):
        with p.tr(-CX,-CY):
            for shape in paths():p.path(shape,color)

def audit():
    # Compare the drawing reduced to the hint's actual subpixel grid, keeping the
    # reference unmodified. Also check the entire counter in an enlarged drawing.
    import numpy as np
    import cv2 as cv
    from PIL import Image
    from pathlib import Path
    src=np.asarray(Image.open(Path(__file__).parent/'Gemini.png').convert('L'))[8:25,86:131]/238
    sf=32
    surface=sk.Surface(45*sf,17*sf)
    p.b=surface.getCanvas()
    p.b.clear(sk.ColorBLACK)
    p.b.scale(sf,sf);p.b.translate(-86,-8)
    draw_face(CX,CY,1,'#ffffff')
    large=surface.makeImageSnapshot().toarray()[:,:,0]
    im=cv.resize(large,(45,17),interpolation=cv.INTER_AREA)/255
    def metric(a,b):
        return (float(np.minimum(a,b).sum()/np.maximum(a,b).sum()),float(np.corrcoef(a.ravel(),b.ravel())[1,0]))
    # Interior samples in the full size compound path
    hole=large[round(8.2*sf):round(13.65*sf),round(18.85*sf):round(21.2*sf)]
    n,labels,stats,centers=cv.connectedComponentsWithStats((large>127).astype('uint8'))
    return dict(zip(('coverage_IoU','luma_correlation'),metric(src,im)))|dict(parts=n-1,
        source_box=[86,8,131,25],glyph_boxes_in_source_px=[list(np.round(x[:4]/sf+[86,8,0,0],3)) for x in sorted(stats[1:],key=lambda v:v[0])],
        hole_opaque_pixels=int((hole>0).sum()))
if __name__=='__main__':print(audit())

