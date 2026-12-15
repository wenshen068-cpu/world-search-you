"""WSY R5 — local replacements for the botanical plates in IV and VIII.
All drawing is driven by the owning scene. A differential matte preserves R4 joints,
kinetics, corollas, captions, stars and foreground occlusion outside the new plates.
"""
import sys
from pathlib import Path
DIR=Path(__file__).resolve().parent
_previous_paths=list(sys.path)
sys.path.insert(0,str(DIR.parent))
sys.dont_write_bytecode=True
import pen as p
from pen import *
sys.path[:0]=[str(ROOT.parent/'WSY_IV_V_Motion_R3'),str(ROOT.parent/'WSY_VIII_Wind_R1'),str(ROOT.parent/'WSY_W1W7_R4')]

import act4 as iv
import style,desktop
import garden as viii
import press as ps
hold=p.ROOT
try:
 p.ROOT=ROOT.parent/'WSY_W1W7_R4'
 import lateflower as late
finally:p.ROOT=hold

import random,math
from bisect import bisect_right
import importlib.util
_scenePath=PRE/'A21_memory_R3'
sys.path[:0]=[str(_scenePath),str(_scenePath/'sill')]
_spec=importlib.util.spec_from_file_location('window_r3_garden',_scenePath/'sill/scene.py')
sill=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sill)
sys.path[:]=_previous_paths
RANGES=[(3292,3708),(7015,7451)]
INK='#23233b'
CREAM='#fff1c7'




def recorded(fn):
    @cache(None)
    def art(*args):
        rec=sk.PictureRecorder()
        p=Page.__new__(Page);p.c=rec.beginRecording(sk.Rect.MakeLTRB(-220,-235,220,160))
        fn(p,*args)
        return rec.finishRecordingAsPicture()
    def draw(*args):ps.b.drawPicture(art(*args))
    return draw

def botanical(p,i,edition=0):
    # Three separate silhouettes: a folded lower blade, an upward spear, and the
    # young leaf curving behind the head. Angles are inherited from the exposure.
    base,body,light,rim=(
        ('#1f4054','#34716e','#79ae93','#dfdb99'),
        ('#163c4a','#3f7d66','#9dbd71','#ffdf8a'),
        ('#1f4054','#487676','#6fa699','#ced59f'))[edition]
    rng=random.Random(154+i)
    lean,arch,crease,wid,sgn=[(-6,19,7,34,1),(7,-16,5,32,-1),(-3,9,12,28,-1),(2,-7,-8,32,1)][i%4]
    def pos(t,side=0):
        o=max(0,sin(pi*t))
        w=o**.72*wid*(1.12-.27*t)
        w*=1+.047*cos(17*t+i)+.016*sin(t*28+i)
        u=lean*t+arch*sin(pi*t)+crease*sin(pi*t*2)
        v=-104*t+6*t**6
        if edition==2:
            # Registered to the original bent leaf on the drawn cel.
            return 5.2*o+side*20*o**.8,-100*t
        return u+w*side*(1+.11*side*sin(4*t)),v+w*(.18*abs(side)*cos(3*t)+.12*side)
    def edge(side,a=0,b=1,n=32):
        return [pos(a+(b-a)*k/n,side) for k in range(n+1)]
    shape=edge(1)+edge(-1,1,0)
    p.p(shape,grad(-23,0,19,-98,base,body,light,rim),INK,2.2)
    with p.clip(shape):
        p.p(edge(-1)+edge(.02,1,0),grad(-31,-10,12,-103,(base,.92),(body,.61),(light,.14)))
        p.p(edge(1)+edge(.8,1,0),grad(13,-75,12,-17,(rim,.65),(light,.05)))
        for side in (-1,1):
            for j in range(6):
                t=.055+.126*j+(.031 if side>0 else 0)
                end=min(.987,t+.185+rng.uniform(-.035,.032))
                target=pos(end,side*rng.uniform(.82,.98))
                p.p([pos(t),(*pos(t+.023,side*.4),*pos(t+.043,side*.64),*target),
                     (*pos(t+.069,side*.50),*pos(t+.062,side*.13))],(rim,.25 if side==1 else .145))
                p.l([pos(t),(*pos(t+.009,side*.27),*pos(t+.033,side*.69),*target)],(rim,.72 if side==1 else .53),.85)
                for k in range(3):
                    u=t+.036+.018*k
                    p.l([pos(u,.17*side),(*pos(u+.029,side*.71),*pos(min(.992,u+.113),.96*side))],(base,.38),.55)
            for j in range(12):
                x,y=pos(.1+.07*j,side*rng.uniform(.4,.9))
                p.e(x,y,.66,.4,(CREAM,.72))
        p.p(edge(sgn,.4,1)+[pos(1-.6*k/27,sgn*(1-.17*sin(k*pi/27))) for k in range(28)],
            grad(0,-31,0,-100,body,light,rim),(base,.78),.86)
        p.l(edge(0),base,3.3)
        p.l(edge(0),rim,1.7)
        p.l(edge(.96,.58,.96),CREAM,.89)
    p.l(shape,INK,1.6)

@recorded
def plate(p,i,edition):botanical(p,i,edition)

def terracotta(p,edition=0):
    # Original green insets remain seven on the index plate and six on the
    # smaller prop held in the actor's hands. A curved slip trail links them.
    rng=random.Random(972)
    stage=edition!=2
    count=7 if stage else 6
    if edition==0:
        fired=('#643742','#9c4841','#ce6d4a','#f9c18a','#e49359','#7b413d')
        rim=('#273548','#375e5e','#72a594','#e6d99e','#6ea193','#235050')
    elif edition==1:
        fired=('#532e3d','#963d38','#d06a42','#ffc173','#ed8e43','#782e36')
        rim=('#4b2e37','#a64e36','#e78240','#ffcc87','#d68043','#653142')
    else:
        fired=('#513346','#753d40','#a85744','#e5996b','#bf6a53','#793f43')
        rim=('#603846','#925145','#d07e58','#f6bf82','#c0765b','#6f3840')
    if stage:
        p.e(3,-2,109,10,(INK,.2))
        p.p([(-85,-11),(-84,-1,-75,2),(-31,7,55,6,77,1),(83,-1,85,-11)],grad(-85,-7,86,-1,INK,'#725246','#d4824e','#ffbd65','#753e3c',INK),INK,2.1)
        p.e(0,-11,85,7,grad(-83,-9,88,-9,'#502d3a','#bd7e50','#ffe1a0','#793b3b'),INK,1.7)
        p.e(0,-10,69,5,'#4c2f39')
        p.l([(-80,-9),(-48,-2,44,-1,78,-8)],CREAM,1.05)
    shape=[(-94,-105),(94,-105),(87,-73,78,-31,64,-13),
           (57,-5,24,-5,-43,-7),(-64,-8,-64,-10,-68,-19),(-79,-39,-90,-84,-94,-105)]
    if not stage:shape=[(-100,-105),(100,-105),(75,2),(-75,2)]
    p.p(shape,grad(-90,-40,94,-54,*fired),INK,2.5)
    def band(y,c,t=1):
        p.l([(-100,y),(-46,y+10,45,y+10,100,y)],c,t)
    with p.clip(shape):
        p.p([(-101,-105),(101,-110),(97,-98),(79,-69,74,-88,65,-80),
            (54,-66,52,-87,48,-77),(37,-51,30,-81,26,-78),(12,-66,-18,-82,-22,-75),
            (-36,-58,-33,-81,-45,-77),(-58,-72,-77,-67,-99,-87)],
            grad(-80,-90,91,-80,'#4a2840','#99463e','#d7653b','#ffbe77','#a34736'))
        for k in range(40):
            band(-95+2*k,('#733a39',rng.uniform(.06,.23)),rng.uniform(.45,1.2))
        for k in range(18):
            x=-84+k*1.6
            p.l([(x,-78), (x+8,-62,x+14,-24)],('#542139',.38),.65)
        for k in range(82):
            p.e(rng.uniform(-81,81),rng.uniform(-95,-7),rng.uniform(.3,1.6),rng.uniform(.2,.73),(rng.choice([INK,CREAM,'#723139']),.38))
        for y,c,w in [(-84,'#6e3743',1.4),(-82,CREAM,1),(-39,'#93423c',1.7),(-35,CREAM,.9),(-29,'#6b343d',1.3),(-20,'#823e3e',1.1)]:
            band(y,c,w)
        # Underglaze inlays, thrown to follow the pot belly.
        for k in range(count):
            t=(k-(count-1)/2)
            x=22*t if stage else 24*t
            y=-53-.0013*x*x
            with p.tr(x,y,-.084*x,1-.028*t*t,1):
                p.p([(0,-19),(3,-11,11,-7,10,0),(9,6,3,10,0,16),(-4,9,-10,7,-10,0),(-11,-6,-5,-12,0,-19)],
                    grad(-11,-5,9,-1,INK,'#276163','#345568',INK),INK,1.25)
                p.l([(-2,-12),(-6,-7,-7,0)],('#83ad95',.93),.81)
                star=[(0,-10),(1,-4,3,-3,6,-1),(2,0,1,3,0,8),(-2,3,-3,0,-6,-1),(-2,-4,0,-10)]
                p.p(star,grad(-4,-3,6,1,'#ca7c35',CREAM,'#ffd37d'),INK,.66)
                p.d(0,-1,1.25,'#fff1cd')
            if k<count-1:
                p.l([(x+4,y+11),(x+10,y+18,x+19,y+10)],('#743338',.85),.85)
                p.d(x+11,y-10,1.04,CREAM)
        p.p([(-106,-117),(105,-115),(96,-93),(34,-74,-39,-78,-99,-87)],('#432139',.48))
        p.p([(31,-84),(55,-90),(43,-14),(24,-12),(33,-45,32,-76,31,-84)],(CREAM,.13))
        p.l([(48,-80),(47,-73,47,-70,46,-66)],(CREAM,.9),1.6)
        p.l([(35,-29),(33,-22,30,-18)],(CREAM,.8),2.3)
        p.l([(75,-79),(71,-38,61,-26)],(CREAM,.39),1.6)
    if stage:
        p.e(0,-112,102,17,grad(-95,-112,102,-118,*rim),INK,2.6)
        p.e(0,-112,92,12,grad(-89,-127,80,-104,INK,'#5e393a','#995339','#4a2634'),INK,1.3)
        p.e(0,-110,89,9,grad(-81,-106,78,-110,'#4c2d3f','#8b4a3d','#764032','#532f3c'))
        for k in range(64):
            x=rng.uniform(-85,85);y=-109+rng.uniform(-8,6)*sqrt(1-(x/86)**2)
            p.e(x,y,rng.uniform(1,3.9),rng.uniform(.7,2),rng.choice([INK,'#ad6d45','#613748','#39263b','#d3905f']))
        p.p([(-102,-112),(-92,-95,77,-91,102,-112),(103,-102,100,-93,96,-92),(51,-77,-54,-78,-99,-94),(-102,-102,-102,-112)],
            grad(-99,-103,101,-101,*rim),INK,2.5)
        p.l([(-99,-109),(-79,-96,75,-92,100,-109)],CREAM,2)
        p.l([(-99,-103),(-67,-91,69,-89,99,-104)],(INK,.76),1)
        p.l([(-96,-96),(-43,-81,54,-81,98,-97)],'#eba759',1.2)
        for i in range(40):
            x=i*4.8-93.6;y=-91-.001*x*x
            p.l([(x,y),(x-.22,y+2.14)],(INK,.38),.82)
        p.l([(15,-96),(39,-96,56,-98,64,-99)],(CREAM,.76),2.8)
        for x in [33,37,43]:
            p.l([(x,-96),(x-.6,-94)],(CREAM,.86),1.58)
    else:
        p.p([(-103,-118),(104,-118),(104,-91),(-103,-91)],grad(-100,-111,101,-111,*rim),INK,3)
        p.l([(-102,-116),(-50,-110,62,-110,101,-116)],CREAM,1.8)
        p.l([(-101,-112),(-30,-107,56,-106,102,-112)],'#793c3e',1.5)
        p.l([(-101,-99),(-32,-95,73,-95,101,-98)],'#713336',1.5)
        p.l([(15,-109),(49,-110,72,-111)],(CREAM,.61),2.2)
        for i in range(21):
            x=-98+9.2*i
            p.l([(x,-97),(x,-92)],(INK,.36),.85)
@recorded
def potplate(p,edition):terracotta(p,edition)

def paint_stem(pts,tones,weights):
    p=Page.__new__(Page);p.c=ps.b
    for c,w in zip(tones,weights):
        p.l([tuple(pts[0]),tuple(np.array(pts[1:]).reshape(-1))],c,w)
def ivflower(x,y,hgt,bend,opening=0,scale=1):
    global leaf_number,root_iv
    leaf_number=0
    root_iv=[(x,y),(x-48,y-71),(x+bend*.44+53,y-hgt*.82),(x+bend,y-hgt)]
    oldflower(x,y,hgt,bend,opening,scale)
def ivpot(x,y,sc=1):
    with ps.tr(x,y,0,sc):potplate(0)
    with ps.tr():
        ps.clip(x-32*sc,y-130*sc,69*sc,27*sc)
        paint_stem(root_iv,[iv.N,iv.teal,iv.oil],[10,6,2])
def windpic(im,*args,**kw):
    oldwindpic(im,*args,**kw)
    if im is not windpot():return
    with ps.tr():
        x,y=args[:2]
        ps.clip(x+40,y+8,169,27)
        paint_stem(root_viii,[viii.dark,viii.leaf,viii.mint],[11,7,2])
def branch8(f):
    # Use the precise cubic under the turning flower, including its moving foot.
    if f>7420:
        t,pos,foot,bow=late.pose(f)
        turn=q(f,7425,7443)
        c1=foot+late.mix([-43,-39],[-8,-47],turn)
        c2=pos+late.mix([40-late.startX,55],[29,56],turn)
        return np.array([foot,c1,c2,pos])
    opx=seq(f,7194,0,7230,.21,7288,.782,7347,.834,7384,1)
    base=seq(f,7014,0,7055,1,7071,.98,7130,1)
    hy=103+165*base-18*opx
    dr=12*sin((f-7041)*.082)*q(f,7050,7086)+seq(f,7013,0,7081,17,7116,0,7146,-31,7171,16,7210,3,7300,8)
    return np.array([(0,-105),(-43,-144),(40,-hy+55),(dr,-hy)])
@cache(1)
def windpot():
    def draw():
        with ps.tr(124,138):potplate(1)
    return viii.layer(250,160,draw,2)

oldflower=iv.flower
oldwindpic=viii.pic
oldetch=iv.etched
oldpot=iv.planter
oldwind=viii.petal
oldceramic=viii.pot
def ivleaf(x,y,r,ang,pc=iv.plum,light=iv.H,wide=1):
    if pc!=iv.oil:return oldetch(x,y,r,ang,pc,light,wide)
    if r<.1:return
    global leaf_number
    if wide==.70:i=1 if ang>0 else 0
    else:
        i=leaf_number%3
        leaf_number+=1
    with ps.tr(x,y,ang,r*wide/98,r/98):plate(i,0)
def windleaf(x,y,r,ang,col,wide=.86):
    if col!=2:return oldwind(x,y,r,ang,col,wide)
    if r<.05:return
    i=0 if wide==.73 else 1 if wide==.77 else 2
    # Short petioles lock both ends to the deforming branch during the recoil.
    a,b,c,d=root_viii
    t=np.linspace(0,1,42)[:,None];e=1-t
    track=e**3*a+3*t*e**2*b+3*t*t*e*c+t**3*d
    length=np.linalg.norm(track-[x,y],axis=1)
    if length.min()>2.0 and length.min()<39:
        near=track[length.argmin()]
        for col,w in [(INK,5.8),(viii.leaf,3.6),(viii.mint,1.1)]:
            ps.line(*near,x,y,col,w*min(1,r/37))
    with ps.tr(x,y,ang,r*wide/99,r/99):plate(i,1)
def toggle(enabled):
    iv.flower=ivflower if enabled else oldflower
    viii.pic=late.h.pic=windpic if enabled else oldwindpic
    iv.etched=ivleaf if enabled else oldetch
    iv.planter=ivpot if enabled else oldpot
    viii.petal=late.h.petal=windleaf if enabled else oldwind
    viii.pot=late.h.pot=windpot if enabled else oldceramic

def passart(f):
    global root_viii
    if f>=7015:root_viii=branch8(f)
    if f<3599:
        i=0 if f<3395 else 1 if f<3498 else 2
        cues=[[3292,3299,3316,3337,3358,3364],[3395,3413,3427,3445,3465,3484],[3498,3518,3531,3551,3560,3584]]
        j=bisect_right(cues[i],f)-1
        with ps.tr(37,76,0,.942,.914):
            if i<2:desktop.bloom(f,j,i)
            else:iv.window(f,j,i)
    elif f<=7420:viii.garden(f)
    else:late.draw(f)

def differential(f,rgb):
    # Re-run the two vector variants only on the live art region. Unchanged
    # text, original bloom, hand and camera are taken from the input RGB.
    if f<3599:
        l,t,r,b=295,170,613 if f<3498 else 967,585
    elif f<7421:
        l,t,r,b=300,215,609,562
    else:
        l,t,r,b=317,186,842,621
    k=1.5
    old=getattr(ps,'b',None)
    def raster(swap):
        toggle(swap)
        sf=sk.Surface(round((r-l)*k),round((b-t)*k))
        ps.b=sf.getCanvas()
        ps.b.clear(0);ps.b.scale(k,k);ps.b.translate(-l,-t)
        passart(f)
        ar=sf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
        return cv.resize(ar,(r-l,b-t),interpolation=cv.INTER_AREA)[:,:,:3]
    try:
        original=raster(False)
        update=raster(True)
    finally:
        toggle(False);ps.b=old
    mask=cv.cvtColor(cv.absdiff(original,update),cv.COLOR_RGB2GRAY)
    mask=cv.dilate((mask>1).astype('uint8')*255,np.ones((5,5),'uint8'))
    if not mask.any():return rgb
    ix,iy,w,h=cv.boundingRect(mask)
    sl=np.s_[iy:iy+h,ix:ix+w]
    m=mask[sl]
    roi=rgb[t:b,l:r][sl]
    art=cv.add(update[sl],ps.stock()[t:b,l:r][sl],dtype=cv.CV_8U)
    cv.copyTo(art,m,roi)
    return rgb

@cache(1)
def memoryplate():
    """Principally pigment work: the shape registered to the fingers stays fixed."""
    p=Page(150,116,3,75,111)
    with p.tr(0,0,0,.703,.93):terracotta(p,2)
    im=np.array(p.done())
    old=np.array(sill.ware())[:,:,3]
    # Stay one pixel inside the fingertip outline, including the old ceramic heel.
    im[:,:,3]=np.minimum(im[:,:,3],cv.erode(old,np.ones((3,3),'uint8')))
    return im

@cache(1)
def memorygreen():
    # The lean is rigid around the ceramic aperture. Use the exact registered
    # coordinates of the leaf cels and retain the old petal silhouettes.
    p=Page(238,243,3,120,241)
    for j,(y,angle) in enumerate([(261,3.77),(220,5.51),(168,3.85)]):
        length=97-11*j
        with p.tr(1,y-262,math.degrees(angle)+90,1,length/100):
            botanical(p,j,2)
    # Preserve the seven drawn petals. Each gets its own sliver of reflected light.
    for j in range(7):
        length=76-abs(j-3)*6
        with p.tr(-5,-150,(j-3)*.28*180/pi):
            def ribbon(t,edge):
                return ((edge+.26)*21*max(0,sin(pi*t))**.8,-length*t)
            pts=[ribbon(i/24,-1) for i in range(25)]+[ribbon(1-i/24,1) for i in range(25)]
            hue=['#8548a5','#b97bd2','#9150b3'][j%3]
            p.p(pts,grad(-17,-13,17,-31,'#4b2d67',hue,'#cf90dd',hue,'#613779'),INK,1.6)
            with p.clip(pts):
                for k in range(-7,8):
                    tt=k*.16
                    p.l([(0,0),(*ribbon(.29,tt),*ribbon(.8,tt),*ribbon(1.,tt))],
                        (CREAM,.55) if k%3==0 else ('#45234f',.49),.68)
                p.l([ribbon(i/25,.88) for i in range(14,25)],(CREAM,.79),.91)
                p.l([(0,0),(*ribbon(.25,.1),*ribbon(.69,.3),*ribbon(.88,0))],('#ffe4cb',.8),1.)
    im=np.array(p.done())
    m=np.asarray(sill.flower())[:,:,3]
    im[:,:,3]=np.minimum(m,im[:,:,3])
    return I.fromarray(im)
def plant_memory(f,rgb):
    x,u,_,_=sill.trail(f)
    x0=round(x)
    pressed=memoryplate()
    m=pressed[:,:,3].copy()
    if f<=3649:
        z,_,_,_,k=sill.pose(f)
        crop=z.crop((x0-75,438,x0+75,554))
        if k in sill.rims:
            actor=np.array(crop)[:,:,3]
        else:
            actor=cv.inRange(np.array(crop.convert('RGB')),(185,133,121),(255,245,230))
            origin=sill.trail(f)[3]
            actor[:,:round(origin[0]+sill.frame(f)[1][0]+184-x+75)]=0
            actor=cv.dilate(actor,cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5)))
        m[cv.dilate(actor,np.ones((3,3),'uint8'))>9]=0
    region=rgb[438:554,x0-75:x0+75]
    mat=m[:,:,None].astype('f')*(.98/255)
    art=cv.add(pressed[:,:,:3],ps.stock()[438:554,x0-75:x0+75],dtype=cv.CV_8U)
    region[:]=region*(1-mat)+art*mat+.5
    lean=14*(1-u)+3.4*sin(pi*u*2)+2.2*sin(pi*q(f,3642,3654)*2)
    canvas=I.new('RGBA',(340,275))
    sill.expose(canvas,memorygreen(),np.array([50+x-x0,12]),-lean,(120,241))
    composite(rgb,canvas,x0-170,186,.91)
    return rgb

def apply(f,rgb):
    if 3292<=f<=3598 or 7015<=f<=7451:return differential(f,rgb)
    if 3599<=f<=3708:return plant_memory(f,rgb)
    return rgb



