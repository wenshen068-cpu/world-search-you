"""VI-VII lyric plates on A23. Only the numbered local overlays are read."""
from pathlib import Path
import cv2 as cv
import numpy as np

PLATES=Path(__file__).resolve().parent/'plates'
RANGES=[(6098,6123),(6311,6338),(6461,6488),(6496,6538),(6676,6945)]

def apply(f,rgb):
    if not any(a<=f<=b for a,b in RANGES):
        return rgb
    z=cv.imdecode(np.fromfile(PLATES/f'{f}.png',np.uint8),cv.IMREAD_UNCHANGED)
    if f<6200:
        rgb[-len(z):]=z[:,:,::-1]
    else:
        # The plates are already premultiplied and antialiased in RGB.
        y0=424 if 6461<=f<=6538 else 0
        v=rgb[y0:y0+len(z)]
        back=(v.astype(np.uint16)*(255-z[:,:,3:4])+127)//255
        v[:]=np.minimum(back+z[:,:,2::-1],255)
    return rgb

