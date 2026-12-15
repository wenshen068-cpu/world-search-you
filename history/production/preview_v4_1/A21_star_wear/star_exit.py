"""Wear the mounted star on a fixed screen-space grid. All surviving tiles stay put."""
import numpy as np
from PIL import Image as I
from pin import tile, draw_pin
START={7:6624,8:7816,9:8388}
END={7:6634,8:7831,9:8413}
from functools import lru_cache
# Last frame: partially missing reflection, scattered chips, last chip.
PITCH={7:3,8:7,9:5}
@lru_cache(8)
def initial(h,ang,flip):
    t,r=tile(round(h),round(ang,2),flip)
    z=I.new('RGBA',(172,172));z.alpha_composite(t,(86-r,86-r))
    return z
@lru_cache(4)
def grid(n,h,ang,flip):
    src=np.array(initial(h,ang,flip))
    cell=PITCH[n]
    # Address by enamel facet, using ink nearest the mean RGB within each cell to
    # avoid tan colour bleed from the transparent surround.
    items=[]
    rng=np.random.default_rng(192+n)
    for y in range(86-cell*21-cell//2,161,cell):
        if y<0:continue
        for x in range(86-cell*21-cell//2,161,cell):
            if x<0:continue
            a=src[y:y+cell,x:x+cell]
            if a[:,:,3].max()<5:continue
            pts=a[a[:,:,3]>127,:3]
            ratio=len(pts)/(cell*cell)
            col=None
            if ratio>=.38:
                err=np.linalg.norm(pts-pts.astype(float).mean(0),axis=1)
                col=tuple(pts[np.argmin(err)])+(255,)
            u=(x+cell//2-86)/cell;v=(y+cell//2-86)/cell
            # No distance-to-centre term. Erode by staggered seams and chips
            # spread between opposed tips. The old outline is never scaled.
            r=rng.random()*.72+.17*np.sin(u*1.55+v*.45)+.15*np.cos(v*1.7-u*.36)+.13*np.cos(u*.65-v*.7)
            if abs(u)+abs(v)<1.9:r*=.58
            if abs(u)+abs(v)<.2:r=.21
            if col is None:r=min(r,.29)
            items.append([r,x,y,col,ratio,u,v])
    valid=[t for t in items if t[3]]
    # Keep remnants on the actual limbs so the final silhouette breaks apart
    # across its original footprint. Never draw a small replacement star.
    for j,(u,v) in enumerate([(-2,0),(1,4),(-5,1),(3,-1),(-1,-4),(1,1)]):
        it=min(valid,key=lambda p:(p[5]-u)**2+(p[6]-v)**2)
        it[0]=1.12+.09*j
    ordered=sorted(items,key=lambda a:a[0])
    viable=[p for p in ordered if p[3]]
    return ordered,viable
def stamp(n,f,h,ang,flip):
    if n<6:return initial(h,ang,flip).copy()
    cells,valid=grid(n,h,ang,flip)
    step=PITCH[n]
    # Deliberate holds in the exposure sheet. The shape is already full-size
    # on the first frame and there is no end-of-shot opacity ramp.
    loss={7:[.04,.07,.07,.12,.16,.16,.21,.24,.24,.31,.36],
          8:[.04,.07,.11,.16,.20,.26,.34,.41,.48,.55,.63,.71,.77,.84,.90,.944],
          9:[.025,.05,.05,.09,.14,.14,.18,.22,.26,.26,.36,.40,.44,.51,.51,.56,.63,.70,.76,.81,.85,.89,.92,.944,.962,.99]}[n][f-START[n]]
    left=max(1,round(len(valid)*(1-loss)))
    z=np.array(initial(h,ang,flip))
    erode=valid[-left][0]
    for score,x,y,col,ratio,u,v in cells:
        patch=z[y:y+step,x:x+step]
        if score<erode:patch[:]=0
        elif (loss>=.30 or (loss>.1 and score<erode+.15)):
            patch[:]=col or (0,0,0,0)
    return I.fromarray(z)

def draw_memory_pin(b,n,f,x,y,height,angle=0.,flip=False):
    # Called by disperse.memory after the actor and caret have been composited.
    if n in (1,2,3,4,5) or f<START.get(n,10**8):
        draw_pin(b,x,y,height,angle,1.,flip)
    elif f<=END[n]:
        t=stamp(n,f,height,angle,flip)
        p=(round(x)-86,round(y)-86)
        if b.mode=='RGBA':b.alpha_composite(t,p)
        else:b.paste(t,p,t)
