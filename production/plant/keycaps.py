"""WSY VIII. Repair the misplaced legend on the original orbit plate, and
shade the keyboard in the coordinate system of memory 08. R4 1280x720 RGB.
"""
from pathlib import Path
import sys
import math
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
import random
_paths=list(sys.path)
PTH=Path(__file__).resolve().parent
sys.path.insert(0,str(PTH.parent))
sys.dont_write_bytecode=True
from pen import *
sys.path[:0]=[str(ROOT.parent/'WSY_VIII_Wind_R1'),str(PRE/'A21_memory_R3')]
import air as orbit
import press as ps
spec=spec_from_file_location('mem08keys',PRE/'A21_memory_R3/late/scene.py')
mem=module_from_spec(spec);spec.loader.exec_module(mem)
sys.path[:]=_paths
RANGES=[(7754,7854),(7960,8020)]

# The Orbit plate in the assembly sits at y648. Its white lettering was
# exposed separately, 49 pixels above it. Re-expose clean paper and dial,
# including the tiny orbital engraving that moves behind each old glyph.
def paper(f):
    previous=getattr(ps,'b',None)
    try:
        sf=sk.Surface(384*3//2,56*3//2)
        ps.b=sf.getCanvas()
        ps.b.clear(0);ps.b.scale(1.5,1.5);ps.b.translate(-448,-566)
        orbit.base(f)
        with orbit.group(.355):
            with ps.tr(487+243*q(f,7900,8040),360,(f-7896)*.12):
                ps.pic(orbit.dial(),-325,-325,650,650)
        ar=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
        im=cv.resize(ar,(384,56),interpolation=cv.INTER_AREA)[:,:,:3]
        return cv.add(im,orbit.grain()[566:622,448:832],dtype=cv.CV_8U)
    finally:ps.b=previous

@cache(1)
def legend():
    previous=getattr(ps,'b',None)
    try:
        sf=sk.Surface(384*3,40*3)
        ps.b=sf.getCanvas()
        ps.b.clear(0);ps.b.scale(3,3)
        text='PRIOR // ISOLATION (0016)'
        orbit.track(text,192,21,20,ps.a(ps.N,.6),'m',382)
        orbit.track(text,192,20,20,orbit.milk,'m',382)
        ar=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
        return I.fromarray(ar).resize((384,40),I.Resampling.LANCZOS)
    finally:ps.b=previous

def inscription(f,rgb):
    clean=paper(f)
    tile=rgb[566:622,448:832]
    y,x=np.indices((56,384))
    # Calibrate to the neighbouring unlettered paper after the BT.709 transfer.
    outside=(y<16)|(y>=48)|(x<15)|(x>=372)
    offset=np.median(tile[outside].astype('f')-clean[outside],axis=0)
    replacement=np.clip(clean+offset,0,255)
    w=np.minimum.reduce([x-8,374-x,y-10,55-y])
    m=np.clip(w/8,0,1)[...,None]
    tile[:]=tile*(1-m)+replacement*m+.5
    composite(rgb,legend(),448,628)


# The physical key in memory 08. All coordinates below refer to the existing
# 148x150 cut-out; its spring height and camera rotation come from the same reel.
ivory='#fff7dd'
umber='#774541'
ink='#2e2443'
def rounded(x,y,w,h,r):
    z=sk.Path()
    z.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r)
    return z

@cache(1)
def veneer():
    # The original almond tone is visible beneath thin layers of pearwood.
    p=Page(1280,228,2,0,-468)
    rng=random.Random(83208)
    outer=rounded(22,482,1231,190,22)
    with p.clip(outer):
        p.r(18,480,1240,198,grad(12,480,12,672,
            ('#fff2c4',.58),('#d6aa84',.38),('#b67d62',.35),('#ddac86',.61),('#825245',.7)))
        p.r(18,480,1240,198,grad(8,562,1259,493,
            ('#a57263',.22),('#fbeacb',.35),('#c18665',.21),('#f3daae',.4),('#95625a',.32)))
        for j in range(128):
            x=rng.uniform(-120,1160)
            y=rng.uniform(483,673)
            length=rng.uniform(95,560)
            lean=rng.uniform(-6,6)
            pts=[(x,y),(x+length*.22,y+lean,x+length*.56,y-lean*.9,x+length,y+.2*lean)]
            p.l(pts,(rng.choice([ivory,umber,'#c28554']),rng.uniform(.12,.34)),rng.uniform(.5,1.4))
        # Reflections of the high window in the topcoat.
        for x in [115,514,871]:
            p.p([(x,478),(x+143,478),(x+241,676),(x+61,676)],('#fff7d6',.155))
            p.p([(x+149,478),(x+154,478),(x+260,676),(x+248,676)],('#fff8dc',.19))
        p.r(21,482,1232,190,None,('#fff4c8',.78),5.3,22)
        p.r(26,487,1222,179,None,('#794634',.82),1.45,18)
        p.r(28,489,1218,175,None,('#ffe7a0',.77),1.2,16)
        p.l([(44,669),(1234,669)],('#553443',.94),4.5)
        p.l([(43,669),(1235,669)],('#dfaf68',.97),1.15)
        p.l([(51,484),(679,484)],ivory,1.45)
        p.l([(826,484),(1212,484)],ivory,1.1)
        # Small inset fasteners reutilise the warm rim metal from the orbit ruler.
        for x in [39,1233]:
            for y in [498,652]:
                p.d(x,y+1,6.9,('#5d3341',.47))
                bolt(p,x,y,5.3)
    p.l([(44,682),(1233,682)],('#341e37',.56),1.5)
    p.l([(44,684),(1233,684)],('#fdc978',.67),.95)
    return texture(p.done(),.84,608)

def bevel(p,h=0):
    # Slight dish on the top surface, narrow reflected strips on the uphill edge,
    # and a compressed skirt that retains the etched hatching.
    with p.clip(rounded(13,17+h,122,119-h,13)):
        p.r(12,15,123,123,grad(10,122,138,141,
            ('#4b2b61',.64),('#d8b6d8',.39),('#875692',.44),('#ddb9df',.50),('#49305e',.72)))
        p.l([(24,124+h),(125,124+h)],('#432b49',.72),2.25)
        p.l([(24,134),(119,134)],('#e2b9dc',.63),1.4)
    with p.tr(0,h):
        cap=rounded(17,14,114,104,11)
        with p.clip(cap):
            p.r(17,13,115,106,grad(61,12,62,119,('#fffefa',.8),('#fff6e3',.27),
                ('#ead2b2',.21),('#ebc798',.36),('#975950',.64)))
            p.r(18,15,112,100,grad(19,55,129,59,
                ('#d8a87f',.45),('#fff9e8',.26),('#fff9e8',.01),('#b67373',.32)))
            p.p([(29,5),(56,5),(97,124),(61,124)],('#fffff5',.24))
            p.p([(59,5),(66,5),(109,124),(101,124)],('#fffff5',.27))
            p.r(18,15,112,102,None,('#baa078',.65),1.7,11)
            p.r(20,17,108,98,None,('#824d45',.52),1.3,10)
            p.r(21.5,18.5,105,95,None,('#fffdf5',.84),1.55,9)
            p.l([(20,57),(20,29,20,16,30,16),(98,16)],('#fffdf2',.96),2.15)
            p.l([(25,96),(25,47,24,28,31,24)],('#fffef5',.78),1.65)
            p.l([(37,22),(78,22)],('#fffef4',.91),1.8)
            p.l([(85,22),(99,22)],('#fffef4',.80),1.3)
            p.l([(30,110),(91,110,127,115,124,95)],('#ad6540',.42),1.2)
            p.l([(36,113),(109,113)],('#ffecc2',.68),.95)

@cache(30)
def keysheet(letter,h):
    p=Page(148,150,3)
    bevel(p,h)
    a=p.done()
    # Leave all printed legends in the photographed plate, with a hairline on
    # their lower edge to suggest the debossed ink. Keep the press stroke live.
    glyph=I.new('L',(148,150))
    ID.Draw(glyph).text((74,61+h),letter,255,font=mem.font(78),anchor='mm')
    edge=I.new('RGBA',a.size,'#fffcde')
    edge.putalpha(glyph.point(lambda v:round(v*.97)))
    a.alpha_composite(edge,(1,2))
    arr=np.array(a)
    arr[:,:,3]=np.minimum(arr[:,:,3],255-np.array(glyph))
    return I.fromarray(arr)

def keypair(letter,x,size,angle,h):
    overlay=keysheet(letter,h)
    matte=I.new('L',overlay.size)
    draw=ID.Draw(matte)
    draw.rounded_rectangle((9,21,139,146),17,255)
    draw.rounded_rectangle((9,13+h,139,138),14,255)
    draw.rounded_rectangle((14,11+h,133,120+h),13,255)
    def turn(a):
        z=a.rotate(angle,I.Resampling.BICUBIC,expand=True)
        return z.resize((round(z.width*size/108),round(z.height*size/108)),I.Resampling.LANCZOS)
    a,b=turn(overlay),turn(matte)
    return a,b,(round(x-a.width/2),round(561-a.height/2)-468)
@cache(18)
def deck(angle,h):
    surface=veneer().copy()
    mask=I.new('L',surface.size)
    insert=I.new('RGBA',surface.size)
    for x,letter in zip([116,273,608,765,922,1079,445],['B','N',',','.','/','?','M']):
        cap,shape,where=keypair(letter,x,112 if x==445 else 102,angle if x==445 else 0,h if x==445 else 0)
        mask.paste(shape,where)
        insert.alpha_composite(cap,where)
    shadow=I.new('RGBA',surface.size,ink)
    for size,opacity,offset in [(6,.36,(3,8)),(2.4,.58,(1,4))]:
        shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(size)).point(lambda v:round(v*opacity)))
        sh=I.new('RGBA',surface.size)
        sh.alpha_composite(shadow,offset)
        sh.putalpha(I.fromarray(np.minimum(np.asarray(sh.getchannel('A')),np.asarray(surface.getchannel('A')))))
        surface.alpha_composite(sh)
    surface.paste((0,0,0,0),(0,0,*surface.size),mask)
    surface.alpha_composite(insert)
    return np.array(surface.convert('RGBa'))

@cache(17)
def posed(angle,h,tilt):
    c=cv.getRotationMatrix2D((445,561),-11.5*tilt,1.)
    mat=c.copy()
    mat[:,2]+=mat[:,1]*468
    mat[1,2]-=380
    return cv.warpAffine(deck(angle,h),mat,(1280,340),flags=cv.INTER_CUBIC)

def keyboard(f,rgb):
    lev=q(f,7759,7763);flip=q(f,7764,7768);turn=q(f,7773,7782)
    angle=round(11.5*(1-lev+flip)+4*sin(pi*q(f,7766,7771)),3)
    art=posed(angle,round(6*(lev-flip)),turn)
    roi=rgb[380:720]
    sel=art[:,:,3]>0
    if f<=7778:
        # Rebuild only the original hand holdout, including the unresolved cells.
        C=cv.getRotationMatrix2D((445,561),-11.5*turn,1.)
        hand=mem.pose8(f,C)[1]
        if 7754<f<7759:
            tmp=mem.clear()
            mem.pixel_entry(tmp,hand,f,8,7754,7759)
            hand=tmp
        hold=np.asarray(hand.getchannel('A'))[380:720]
        sel[cv.dilate(hold,np.ones((5,5),'uint8'))>0]=False
    # Preserve the timecode wash and moving marker across the lower border.
    sel[319:327,80:779]=False
    for xx in range(84,776,230):sel[316:331,xx-4:xx+4]=False
    xx=round(84+689*(f-7754)/77)
    for d in range(-11,12):
        span=12-abs(d)
        sel[323+d,xx-span:xx+span+1]=False
    m=art[:,:,3][sel,None].astype('f')/255.
    roi[sel]=np.clip(roi[sel]*(1-m)+art[:,:,:3][sel]+.5,0,255)

@cache(1)
def solo_plate():
    p=Page(148,150,3)
    bevel(p)
    return np.asarray(p.done().convert('RGBa'))
def solo(f,rgb):
    # Match the moving key in air.search, with its existing blue-green plastic.
    k=q(f,7832,7857)
    x=445+195*k;y=561-62*k-41*sin(pi*k)
    mat=cv.getRotationMatrix2D((74,72.5),16*sin(pi*k),1.01*(1-k))
    mat[:,2]+=[x-74-360,y-72.5-376]
    art=cv.warpAffine(solo_plate(),mat,(380,290),flags=cv.INTER_LINEAR)
    roi=rgb[376:666,360:740]
    m=art[:,:,3:4].astype('f')/255
    white=np.clip((roi[:,:,0].astype('f')-140)/85.,0,1)[...,None]*(1-q(k,.73,1.))
    roi[:]=np.clip(roi*(1-m*white)+art[:,:,:3]*white+.5,0,255)

def apply(f,rgb):
    if 7960<=f<=8020:inscription(f,rgb)
    elif 7754<=f<=7831:keyboard(f,rgb)
    elif 7832<=f<=7854:solo(f,rgb)
    return rgb

