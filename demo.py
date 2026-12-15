"""WSY / VI • 40-frame grid transition. Run python demo.py [first.png second.png]."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageOps

def ink(c,step=6):
 return np.rint(np.clip(np.rint(c/step)*step,[20,23,37],[255,248,255])).astype('uint8')

def boundaries(d,n):
 # Align the cell centres or edges symmetrically about the optical axis.
 # A nondivisible size shares the integer remainder between the two full outer cells.
 count=int(round(d/n))
 extra=d-count*n
 assert extra%2==0
 a=np.arange(count+1)*n+extra//2
 a[0]=0;a[-1]=d
 assert np.array_equal(a,d-a[::-1])
 assert np.diff(a).min()>=.74*n
 return a

def measure(z,n):
 x=boundaries(1280,n);y=boundaries(720,n)
 v=np.add.reduceat(np.add.reduceat(z.astype('f'),y[:-1],axis=0),x[:-1],axis=1)
 v/=np.diff(x)[None,:,None];v/=np.diff(y)[:,None,None]
 return v,(x[:-1]+x[1:])[None,:]/2.,(y[:-1]+y[1:])[:,None]/2.

def pixels(v,n):
 x=boundaries(1280,n);y=boundaries(720,n)
 return np.repeat(np.repeat(ink(v),np.diff(y),axis=0),np.diff(x),axis=1)

def reveal(n,t,smooth,desk):
 src,X,Y=measure(smooth,n)
 m=src.mean(axis=2,keepdims=True)
 a=m+1.26*(src-m)+.22*(m-83)
 a[(abs(X-640)<40)&(abs(Y-346)<40)]=[55,33,83]
 b,_,_=measure(desk,n)
 return pixels(a*(1.-t)+b*t,n)

SIZES = [10,20]+[40]*7+[56,68]+[80]*10+[68,56]+[40]*13+[30,20,12,6]
WEIGHTS = [0]*36+[.35,.65,.90,1.]

def plates():
    sky = Image.new("RGB",(1280,720),"#241a42")
    d = ImageDraw.Draw(sky)
    for x in range(40,1280,80):
        for y in range(40,720,80):
            d.ellipse((x-3,y-3,x+3,y+3),fill="#b5a0df")
    for r in (160,245,305):
        d.ellipse((640-r,360-r,640+r,360+r),outline="#9774c6",width=9)
    d.polygon([(640,90),(700,300),(920,360),(700,420),(640,630),(580,420),(360,360),(580,300)],fill="#ffd88b")
    table = Image.new("RGB",sky.size,"#f1d5a5")
    d = ImageDraw.Draw(table)
    for i,c in enumerate(("#604381","#a64754","#397976","#d98d4e")):
        x,y = 24+i%2*640,24+i//2*360
        d.rounded_rectangle((x,y,x+592,y+312),32,c)
        d.ellipse((x+190,y+50,x+402,y+262),outline="#ffe9bd",width=32)
    return np.asarray(sky), np.asarray(table)

def render(a,b,folder):
    folder.mkdir(parents=True,exist_ok=False)
    cache = {}
    for i,key in enumerate(zip(SIZES,WEIGHTS)):
        if key not in cache:
            cache[key] = Image.fromarray(reveal(*key,a,b))
        cache[key].save(folder/f"{5469+i}.png")
    strip = Image.new("RGB",(1280,180))
    for i,f in enumerate((5469,5483,5506,5508)):
        with Image.open(folder/f"{f}.png") as im:
            strip.paste(im.resize((320,180)),(320*i,0))
    strip.save(folder/"preview.png")

if __name__ == "__main__":
    if len(sys.argv) not in (1,3):
        sys.exit("python demo.py [first.png second.png]")
    def load(path):
        with Image.open(path) as im:
            return np.asarray(ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"),(1280,720)))
    a,b = plates() if len(sys.argv)==1 else map(load,sys.argv[1:])
    render(a,b,Path("frames"))
