"""Material response in local object coordinates. All light cues use global frames."""
from functools import lru_cache
import numpy as np
import cv2 as cv
from PIL import Image

def ease(v):
    v=max(0,min(1,v))
    return v*v*(3-2*v)
def band(f,a,b,c,d):
    return ease((f-a)/(b-a))*(1-ease((f-c)/(d-c)))
def rgb(a):
    return Image.fromarray(np.clip(a,2,253).astype('uint8'))
@lru_cache(None)
def grain():
    y,x=np.mgrid[:104,:169]
    n=np.random.default_rng(117).normal(size=(104,169)).astype('f')
    brush=cv.GaussianBlur(n,(17,1),4)
    return x,y,brush*6+n*1.7
def alloy(f):
    x,y,noise=grain()
    tilt=band(f,111,124,134,140)
    u=x+.52*y+noise*.4
    center= -32+132*ease((f-85)/10)+46*tilt+141*ease((f-176)/14)
    h=53*np.exp(-((u-center)/19)**2)+22*np.exp(-((u-center-28)/4)**2)
    h+=12*np.cos(u/24)-19*np.exp(-((u-center+33)/17)**2)+noise
    h+=30*(y<2)+21*(x<2)-31*(y>100)-22*(x>165)
    return rgb(np.array([238,172,53])+h[:,:,None]*[.54,1,1.32])

def optic(base,glare,f):
    y,x=np.mgrid[:168,:168]-83.5
    r=np.hypot(x,y)/84
    sweep=band(f,98,112,125,142)
    lobe=np.exp(-((x+.5*y+35-72*sweep+14*r*r)/13)**2)
    edge=np.exp(-((r-.935)/.045)**2)
    reflection=.55*glare+.13*lobe+.26*edge*np.clip((x+y)/95,0,1)
    a=base*(1-.26*r[:,:,None]**5)
    return rgb(a+(252-a)*reflection[:,:,None])

def impression(area,mask):
    h=cv.GaussianBlur(mask.astype('f'),(5,5),.83)
    bevel=(cv.Sobel(h,cv.CV_32F,1,0)+cv.Sobel(h,cv.CV_32F,0,1))*(-6.2)
    area+=np.round(bevel*(1-.62*h)).astype('int16')[:,:,None]

@lru_cache(None)
def card_light():
    y,x=np.mgrid[198:620,35:790].astype('f')
    u=np.maximum(50-x,x-775);v=np.maximum(219-y,y-593)
    sd=np.maximum(u,v)
    shadow=np.exp(-np.maximum(sd,0)/9)*(sd>0)*(27+12*(x>760)+12*(y>575))
    return x,y,sd,shadow

def cue(scene,f):
    if f<218 or f>=425:return
    # Each reply takes focus for its own beat. Keep foreground controls untouched.
    dim=.48*band(f,218,228,242,252)+.55*band(f,266,277,321,334)
    dim+=.35*band(f,335,342,350,367)
    if dim:
        box=(819,47,1246,622)
        pane=scene.crop(box)
        paper=Image.new('RGBA',pane.size,'#e1dbd1')
        muted=Image.blend(pane,paper,dim)
        # Preserve dark glyphs on bright fills, soften the headline as a unit.
        weight=pane.convert('L').point(lambda v:round(255*(.44+.56*ease((v-62)/78))))
        scene.paste(muted,box[:2],weight)
    if 265<=f<355:
        box=(35,198,790,620)
        a=np.array(scene.crop(box))
        x,y,sd,shadow=card_light()
        load=band(f,265,271,331,354)
        # Raised stock. Gilt strip on the outer ticket border follows the tilt.
        sheen=48*np.exp(-((x+.42*y-120-970*ease((f-265)/20))/88)**2)
        border=(sd<0)&(sd>-12)
        bevel=border*(np.where((x<62)|(y<231),20,-14)+sheen)
        shade=(bevel-shadow)*load
        active=shade!=0
        a[active,:3]=np.clip(a[active,:3]+shade[active,None],3,255)
        scene.paste(Image.fromarray(a),box[:2])
    if 383<=f<425:
        hand=band(f,383,408,418,425)
        box=(35,47,790,622)
        pane=scene.crop(box)
        scene.paste(Image.blend(pane,Image.new('RGBA',pane.size,'#e5dfd6'),.30*hand),box[:2])
