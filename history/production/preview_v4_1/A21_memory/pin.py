"""One physical pin. Pivot is the junction of the four enamel facets."""
from pathlib import Path
from functools import lru_cache
import hashlib, math
from PIL import Image,ImageOps
MASTER=Path(__file__).resolve().parents[2]/'art_fill_v4_1/Argon_STAR_A/Argon_STAR_A.png'
assert hashlib.sha256(MASTER.read_bytes()).hexdigest()=='6a8bb2a149901d90289bc397ef4bac2ce7052dc1a0e048babd73f7e04a7c83f1'
SOURCE=Image.open(MASTER).convert('RGBA')
@lru_cache(maxsize=256)
def tile(px,angle,flip):
    # supersample about the facet junction, guard against a clipped tip
    r=math.ceil(px*.72)+3
    f=px*3/173.
    m=Image.new('RGBA',(6*r,6*r))
    a=SOURCE.resize((max(1,round(146*f)),max(1,round(173*f))),Image.Resampling.LANCZOS)
    m.alpha_composite(a,(3*r-round(86*f),3*r-round(71*f)))
    if flip:m=ImageOps.flip(m)
    if angle:m=m.rotate(angle,resample=Image.Resampling.BICUBIC)
    return m.resize((2*r,2*r),Image.Resampling.LANCZOS),r
def draw_pin(im,x,y,h,angle=0,k=1,flip=False):
    if k<=0 or h<=0:return im
    t,r=tile(max(2,round(h*k)),round(float(angle),2),bool(flip))
    pos=(round(x)-r,round(y)-r)
    if im.mode=='RGBA':im.alpha_composite(t,pos)
    else:im.paste(t,pos,t)
    return im
