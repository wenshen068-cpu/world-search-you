"""A21 R2 | Two tabletop memories. 30 Hz drawing in the original cel coordinates."""
from pathlib import Path
from functools import lru_cache
from math import *
import importlib.util
import cv2 as cv
import numpy as np
from PIL import Image as I, ImageDraw as D, ImageFilter as IF
from disperse import memory
from pin import draw_pin

HERE = Path(__file__).resolve().parent
V = HERE.parents[1]
DUAL = V.parent/'art_fill_v4_1/A20_hands_NAI_R1/DUAL_REVIEW'
# Only common paper, optical frame, type, and the static fringe repair from R1.
spec = importlib.util.spec_from_file_location('paper_archive',V/'A21_memory/early/scene.py')
archive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(archive)
blank, put, ln, text, font, poly, ell, paper, t, W, S, N = (getattr(archive,k) for k in
                'blank put ln text font poly ell paper t W S N'.split())
L=I.Resampling.LANCZOS
def arr(x):
    return np.asarray(x,dtype='f')
def R(a):
    a=radians(a)
    return arr([[cos(a),sin(a)],[-sin(a),cos(a)]])
def xy(x,y):
    return arr([x,y])
def tint(c):
    return tuple(bytes.fromhex(c))+(255,) if isinstance(c,str) else c
def stamp(im,src,m,pivot,loc):
    # Subpixel rigid cel registration in premultiplied colour.
    m=arr(m)
    mat=np.column_stack((m.T,arr(loc)-arr(pivot)@m))
    q=cv.warpAffine(np.asarray(src.convert('RGBa')),mat,im.size,flags=cv.INTER_CUBIC)
    im.alpha_composite(I.fromarray(q,'RGBa').convert('RGBA'))
def spline(p,n=14):
    p=arr(p)
    a=np.linspace(0,1,n)[:,None,None]
    b=1-a
    if len(p)<4:return p
    assert len(p)%3==1,len(p)
    return (p[:-1:3]*b**3+3*p[1::3]*a*b*b+3*p[2::3]*a*a*b+p[3::3]*a**3).transpose(1,0,2).reshape(-1,2)
class Pen:
    """Cubic ink cels. Pen widths in original drawing units."""
    def __init__(self,box,ss=3):
        self.s=ss
        self.o=arr(box[:2])
        self.dim=(box[2]-box[0],box[3]-box[1])
        self.im=np.zeros((self.dim[1]*ss,self.dim[0]*ss,4),np.uint8)
    def ink(self,p,fill=None,line=None,w=2.4):
        path=np.rint((spline(p)-self.o)*self.s).astype(np.int32)
        if fill:cv.fillPoly(self.im,[path],tint(fill))
        if line:cv.polylines(self.im,[path],False,tint(line),max(1,round(w*self.s)))
    def finish(self):
        a=cv.resize(self.im,self.dim,interpolation=cv.INTER_AREA)
        return I.fromarray(a,'RGBa').convert('RGBA')
def key(f,*pts):
    for (a,u),(b,v) in zip(pts,pts[1:]):
        if f<=b:return u+(v-u)*t(f,a,b)
    return pts[-1][1]
def look(im,sets,dx,dy):
    # Only the pigmented irises move. Retain the original ink eyelids and fringe.
    for x,y,r,h in sets:
        box=(x-r,y-h,x+r,y+h)
        a=np.array(im.crop(box))
        m=((a[:,:,0]>132)&(a[:,:,1]<173)&((a[:,:,2]<100)|(a[:,:,2]>a[:,:,1]+60))).astype('uint8')
        m=cv.morphologyEx(m,cv.MORPH_CLOSE,np.ones((7,7),np.uint8))
        border=np.zeros_like(m)
        cv.ellipse(border,(r,h),(r-2,h-2),0,0,360,1,-1)
        m*=border
        mask=cv.GaussianBlur(m*255,(5,5),.8)
        a=cv.warpAffine(a,arr([[1,0,dx],[0,1,dy]]),(2*r,2*h),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
        im.paste(I.fromarray(a),box[:2],I.fromarray(mask))
def finish(b,z,f,n,star,bun):
    memory(b,z,f,n,tuple(map(float,star)),tuple(map(float,bun)),70 if n==2 else 72)
    if f<=(1929 if n==2 else 3102):
        D.Draw(b).rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
        text(b,90,64,'REC',23,'#9e433b')
        ell(b,78,64,6,6,'#9e433b',None)
    archive.optics(b)
def lyrics(b,f,n):
    # Preserve all R1 cue frames. A print rail with scoring marks or a steam curl.
    words,keys=(('Scratchy nail marks on your body',[1837,1861,1875,1900,1911,1920]) if n==2 else
                ('A fillet mignon covered in mushroom sauce',[2992,2998,3011,3043,3058,3070,3100]))
    ink=('#391b4c' if n==2 else '#412633')
    accent=('#74519e' if n==2 else '#a2523e')
    x=90;y=658; d=D.Draw(b)
    for word,k in zip(words.split(),keys):
        if f<k:break
        w=round(font(29).getlength(word))+22
        h=21
        c=accent if f<k+5 else ink
        d.rectangle((x,y-h,x+w,y+h),c)
        d.line((x+1,y-h+2,x+w-2,y-h+2),'#b997ac')
        d.line((x+1,y+h-2,x+w-2,y+h-2),'#907a90')
        text(b,x+10,y-round(3*(1-t(f,k,k+3))),word,29,W)
        d.line((x,y+h+4,x+round(w*t(f,k,k+4)),y+h+4),accent,2)
        x+=w+2
    for j in range(3):
        a=x+5+7*j
        if n==2:
            d.line((a,y+10,a+10,y-8),accent,3)
            d.arc((a+10,y-12,a+16,y-6),180,360,accent,2)
        else:
            d.line([tuple(q) for q in spline([(a,y+9),(a+8,y),(a-6,y+2),(a+2,y-10)])],accent,2)

# II-P1. Character in native 1672 x 941 space. The weight stays on the far elbow.
@lru_cache(1)
def scratch_cels():
    actor=I.open(V/'74/cache/actor0.png').convert('RGBA')
    # Detach the forelock that crosses over the bent sleeve. The original hand
    # and the entire cuff below the chin are taken out of the registration cel.
    front=archive.cut(actor,[(1082,834),(1083,807),(1094,785),(1128,754),(1162,744),(1300,719),
                       (1450,695),(1500,742),(1524,935),(1074,934)])
    d=D.Draw(actor)
    d.polygon([(500,575),(779,575),(800,596),(847,600),(869,601),(949,651),(1020,676),
                (1086,705),(1125,759),(1111,851),(1092,901),(500,901)],(0,0,0,0))
    # Re-ink the narrow exposed join below the hair. This is a hidden underlayer.
    p=Pen((754,560,1180,845),2)
    p.ink([(807,587),(857,581),(894,614),(942,645),
           (1062,711),(1099,680),(1160,757),(1127,812),(1120,814),(1100,837),
           (958,693),(869,631),(807,587)],'240842','130425',2)
    p.ink([(826,586),(841,613),(892,600),(952,660),(915,643),(901,630),(885,619),
            (855,600),(848,625),(826,586)],'7a36b9')
    back=blank(actor.size)
    put(back,p.finish(),754,560)
    put(back,actor)
    return back,front
def scratch(f):
    # Cubic centreline, tip velocity and the highlight share a single parameter.
    v=t(f,1856,1883)
    trail=spline([(375,549),(390,534),(405,504),(421,485)],101)
    last=round(100*v)
    trail=trail[:last+1]
    if f>=1885:
        u=t(f,1885,1896)
        a=np.linspace(0,3.34,101)[:1+round(100*u)]
        trail=np.vstack((trail,np.stack((421+9*(1-np.cos(a))+2*np.sin(a),485-9*np.sin(a)),1)))
    return trail
def nail(f):
    path=scratch(f)
    lift=t(f,1896,1908)
    after=t(f,1908,1916)
    release=xy(42*lift+5*after,-39*lift+10*after)
    target=(path[-1]+release-xy(0,10))/.70
    # Middle digit has its own hinge at the knuckle. The forefinger follows
    # two frames later. Solve the wrist backwards from the nail, not the torso.
    rot=key(f,(1856,-1),(1866,2),(1884,12),(1893,16),(1897,15),(1909,22),(1916,19))
    curl=key(f,(1856,-1),(1868,3),(1885,4),(1890,7),(1896,3),(1906,8),(1916,4))
    m=R(rot)
    j=xy(721,624)
    pivot=xy(594,766)
    def palm(pts):return ((arr(pts)-j)+(j-pivot)@R(curl))@m+target
    def digit(pts):return (arr(pts)-pivot)@R(curl+rot)+target
    def fore(pts):return palm((arr(pts)-xy(700,622))@R(curl*.46+2*sin(pi*t(f,1864,1899)))+xy(700,622))
    p=Pen((424,474,1230,905),3)
    ink='200a3b'; mid='340957'; violet='ae57ed'; skin='ffe6c7'; tone='f7bb89'
    w=palm((854,636))
    x,y=w
    sleeve=lambda a,b:(x+a,y+b)
    # Sleeve outer seam, folded silk band, inner negative space and tension ridges.
    s=sleeve
    p.ink([s(-42,12),s(-29,92), (x-103,817),(x-47,837),
           (x+4,847),(1007,870),(1135,874),(1173,844),(1185,811),(1169,772),
           (1104,695),s(119,-18),s(34,-33),s(9,-43),s(-22,-29),s(-42,12)],'230538','1a052e',4)
    p.ink([s(-33,22),s(-24,100),(x-91,836),(x-7,840),
           (x-58,799),s(-10,87),s(-33,22)],violet)
    p.ink([s(65,-17),s(115,38),(1050,736),(1138,774),
           (1036,745),s(166,22),s(65,-17)],mid)
    p.ink([s(53,-28),s(124,10),(1064,659),(1145,783),
           (1067,704),s(115,29),s(53,-28)],'9c51d7')
    p.ink([s(5,-32),s(61,-72),s(74,72),(x+88,786),
           (x+94,827),(x+108,853),(x+118,855),
           (x+152,861),(x+170,861),(x+182,862),
           (x+143,819),s(155,18),s(47,-32),
           s(29,-42),s(11,-38),s(5,-32)],violet,ink,2)
    p.ink([s(11,-31),s(82,-52),s(110,146),(x+108,832)],None,'d88aff',1.6)
    p.ink([s(28,-35),s(99,-4),s(93,90),(x+142,834)],None,'8b3ebd',1.2)
    p.ink([s(74,-8),s(124,18),(1030,728),(1085,770)],None,'582385',2)
    # Under fingers and folded third and fourth fingers. Finger shapes come
    # from the original II-P1 model sheet, with independent joints and nails.
    def paint(func,pts,c=skin,col=ink,lw=3):
        p.ink(func(pts),c,col,lw)
    paint(fore,[(725,606),(698,608),(680,600),(663,609),(641,626),(628,640),(615,651),
        (608,672),(590,689),(583,705),(611,705),(623,692),(636,667),
        (653,660),(665,646),(675,638),(704,664),(717,658),(725,606)])
    paint(fore,[(584,705),(593,693),(605,669),(610,678),(612,688),(600,702),(584,705)],'ffeed7','966453',1.1)
    paint(fore,[(610,697),(636,658),(618,666),(636,663),(633,682),(624,691),(610,697)],tone,None)
    paint(palm,[(714,632),(711,658),(685,681),(676,702),(683,725),(698,744),(712,739),
        (729,735),(754,720),(766,698),(744,695),(729,702),(714,708),
        (742,689),(750,664),(755,642),(741,615),(727,609),(714,632)])
    paint(palm,[(694,728),(711,742),(722,726),(746,709),(734,704),(713,727),(694,728)],tone,None)
    paint(palm,[(756,616),(743,649),(724,682),(716,709),(724,723),(747,745),(761,727),
        (769,720),(778,707),(788,705),(782,693),(770,691),(756,704),
        (762,685),(780,678),(802,667),(789,638),(785,615),(756,616)])
    paint(palm,[(757,703),(768,694),(779,697),(781,701)],None,'d98566',1.8)
    # The palm rounds into the wrist. Index overlap is hidden at the knuckle.
    paint(palm,[(693,629),(701,609),(708,602),(723,603),(768,601),(822,598),(851,605),
        (894,613),(901,659),(902,719),(889,704),(872,686),(854,675),
        (825,690),(794,687),(780,681),(759,680),(749,652),(693,629)],skin,None)
    paint(palm,[(888,644),(893,681),(890,681),(884,697),(890,705),(896,710),(902,719),
                (900,678),(899,669),(888,644)],tone,None)
    paint(palm,[(696,625),(703,610),(708,602),(723,603),(768,601),(822,598),(851,605),
        (894,613),(901,659),(902,719),(889,704),(872,686),(854,675),
        (825,690),(794,687),(780,681)],None)
    paint(digit,[(708,610),(690,633),(660,658),(641,680),(630,703),(604,734),(594,766),
        (620,764),(632,741),(647,722),(665,702),(693,681),(712,648),
        (722,633),(729,613),(727,611)],skin,None)
    paint(digit,[(709,609),(690,633),(660,658),(641,680),(630,703),(604,734),(594,766),
        (620,764),(632,741),(647,722),(665,702),(693,681),(712,648)],None)
    paint(digit,[(595,765),(602,745),(618,728),(620,743),(620,750),(609,763),(595,765)],'fff1d7','8e6255',1.15)
    for a,b in [(723,631),(752,645)]:
        paint(palm,[(a,b),(a+3,b-8),(a+9,b-10),(a+18,b-10)],None,'7d5e6e',1.4)
    paint(palm,[(852,675),(858,671),(863,670),(869,662)],None,'825c6d',1.5)
    return p.finish(),p.o,path,w

@lru_cache(1)
def egg():
    a=blank((710,380))
    for x,y,angle,r,h,c in [(182,157,3.77,116,19,'#548274'),(182,157,4.7,73,11,'#507464')]:
        archive.leaf(a,x,y,angle,r,h,c)
    for k in ['egg','scratch1','scratch2']:
        a.alpha_composite(I.open(V/f'74/cache/{k}.png').convert('RGBA').crop((70,560,756,940)),(10,0))
    return a
def aubergine(f):
    b=paper(1).copy()
    for y in (421,428,604,610):ln(b,[(0,y),(1279,y+12)],'#946c62',2)
    for i in range(21):ln(b,[(30,431+i*8),(737-13*i,441+i*8)],'#dfbf9f',1)
    body,front=scratch_cels()
    z=blank()
    h,origin,path,w=nail(f)
    a=body.copy()
    roll=key(f,(1897,0),(1912,1.04),(1916,.987),(1920,1))
    look(a,[(974,467,23,18),(864,489,16,13)],-1.9+2.4*roll,1.7-1.9*t(f,1860,1886)+.8*roll)
    v=key(f,(1856,0),(1878,1),(1896,.64),(1914,-.46),(1917,-.4))
    m=R(-.66*v+.42*roll)
    ax=xy(1124,850)
    reg=lambda p: (arr(p)-ax)@m+ax
    # Small nod about the elbow support. Wrist and silk have their own timeline.
    stamp(z,a,.70*m,ax,ax*.70+xy(0,10))
    stamp(z,h,.70*R(0),(0,0),origin*.70+xy(0,10))
    stamp(z,front,.70*R(0),ax,ax*.70+xy(0,10))
    star=reg((1022,328))*.70+xy(0,10)
    bun=reg((1153,284))*.70+xy(0,10)
    archive.strand(z,*star,[[(-39,1),(-14,-10),(-8,-43),(12,-16),(39,-15),(17,5),(14,43),(-7,15),(-35,12)]],.27,-43,44)
    # Surface reflection on the eggplant, never routed into body dispersion.
    ed=egg().copy()
    echo=z.crop((round(star[0])-116,round(star[1])-62,round(star[0])+84,round(star[1])+138))
    draw_pin(echo,116,62,67)
    echo=echo.resize((91,58),L).transpose(I.Transpose.FLIP_TOP_BOTTOM)
    msk=I.new('L',echo.size)
    D.Draw(msk).ellipse((10,7,80,50),round(147*t(f,1856,1865)*(1-t(f,1916,1929))))
    echo.putalpha(I.fromarray(cv.multiply(np.asarray(msk.filter(IF.GaussianBlur(6))),np.asarray(echo.getchannel('A')),scale=1/255)))
    put(ed,echo,486,221)
    # Original egg cel scales to 1200 px wide with its top at -20.
    u=1200/1672
    offset=xy(60,560)
    trail=(arr(path)+xy(0,20))/u-offset
    if len(trail)>1:
        D.Draw(ed).line([tuple(q) for q in trail],'#fff8da',5,joint='curve')
    p=Pen((0,0,710,380),2)
    p.ink([(263,129),(311,98),(413,104),(450,115),(354,104),(295,124),(263,129)],'795484')
    p.ink([(293,120),(332,101),(399,104),(427,110)],None,'ae8bb8',2)
    put(ed,p.finish())
    # Contact patch follows the low point of the rotating hull.
    pivot=xy(397,197)
    dest=(pivot+offset)*u+xy(43*roll,-20)
    r=R(8*roll)*u
    mask=np.asarray(ed.getchannel('A'))
    hull=np.array(max(cv.findContours((mask>140).astype('uint8'),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0],key=cv.contourArea)).reshape(-1,2)
    foot=(hull-pivot)@r
    dest[1]=600-foot[:,1].max()-2.2*sin(pi*roll)
    dest[1]=(pivot[1]+offset[1])*u-20+(dest[1]-((pivot[1]+offset[1])*u-20))*t(f,1896,1900)
    cx=dest[0]+40+42*roll
    shadow=blank((510,80))
    for i in range(9):
        ell(shadow,255,40,211-16*i-2*i*roll,10-.9*i,(50,28,55,48+i*14),None)
    put(b,shadow.filter(IF.GaussianBlur(4)),cx-255,559)
    stamp(b,ed,r,pivot,dest)
    finish(b,z,f,2,star,bun)
    lyrics(b,f,2)
    return b


# III-P1. Palm, index, thumb, and the three folded digits have separate drawings
# in four projected views. Interpolate in mushroom space (no image deformation).
FLESH='ffe3c5';SHADE='f9c39d';BROWN='582b2a';DARK='180322'
VIOLET='dfa0f9';GILT='ffbb88'
def grip_state(f):
    press=t(f,3032,3047)
    prep=t(f,3026,3039)
    sweep=t(f,3049,3084)
    up=t(f,3047,3066)
    ready=t(f,3066,3084)
    handoff=t(f,3084,3089)
    letgo=.55*t(f,3084,3090)+.45*t(f,3089,3098)
    q=key(f,(3047,0),(3061,.98),(3069,2),(3084,3))
    # Cubic Bezier support-to-offer trajectory. The mushroom remains upright.
    a=sweep
    P=xy(535-397*a+17*sin(pi*a),418+10*prep-10*press-112*up-54*sin(pi*up)-9*ready)
    size=1+.24*sweep+.065*sin(pi*sweep)
    offset=xy(38*letgo,-47*letgo)
    def pose(a,b,c,d):
        # Cardinal cubic inbetweening, no mismatch of sleeve or finger scale.
        u=[arr(a),arr(b),arr(c),arr(d)]
        i=min(2,int(q)); r=q-i
        b,c=u[i:i+2]
        v=(c-u[max(i-1,0)])*.5
        w=(u[min(3,i+2)]-b)*.5
        return b+(c-b)*(3-2*r)*r*r+v*r*(r-1)**2+w*r*r*(r-1)
    origin=P+offset
    def joint(*args):return origin+size*pose(*args)
    wrist=joint((-112,74),(-40,115),(60,103),(132,-22))
    shoulder=xy(744-4*sweep,514-7*up)
    arm=wrist-shoulder
    dist=np.linalg.norm(arm)
    A=324;B=285+24*sweep
    a=degrees(acos(np.clip((dist**2+A*A-B*B)/(2*A*dist),-1,1)))
    elbow=shoulder+A*(arm/dist)@R(-a)
    return joint,wrist,elbow,shoulder,P,size,1-press,handoff,letgo,sweep
def normal(d):return xy(-d[1],d[0])
def unit(d):return d/np.linalg.norm(d)
def sleeve(p,f,w,e,s,q):
    # Two anatomical links with an independent cloth silhouette. Front bell
    # swings three frames behind the forearm. It does not stretch to a guide.
    u=unit(e-s);n=normal(u)
    def up(a,b):return s+u*a+n*b
    p.ink([up(-21,-46),up(46,-47),up(154,-42),up(219,-41),up(216,-4),
            up(205,15),up(215,46),up(115,49),up(38,58),up(-22,47),
            up(-34,3),up(-34,-24),up(-21,-46)],FLESH,BROWN,2)
    p.ink([up(78,-44),up(138,-35),up(155,-38),up(163,-45),up(116,-49),
           up(99,-45),up(78,-44)],SHADE)
    def U(pts,*colors):p.ink([up(*pt) for pt in pts],*colors)
    U([(102,-65),(172,-81),(196,-104),(227,-95),(260,-122),(303,-114),(341,-91),
        (395,-24),(401,20),(347,75),(292,97),(211,96),(192,84),
        (173,76),(150,61),(122,66),(106,38),(95,-45),(102,-65)],DARK,'10031b',3)
    U([(192,-94),(248,-28),(271,-20),(345,39),(242,-15),(224,-52),(192,-94)],'411654')
    U([(193,-95),(241,-13),(261,-18),(334,24)],None,VIOLET,3.1)
    U([(185,79),(188,63),(182,28),(199,-14),(184,3),(181,49),(185,79)],VIOLET)
    U([(138,67),(143,47),(153,24),(178,-15)],None,VIOLET,2.5)
    U([(109,-63),(102,-26),(114,28),(126,60)],None,GILT,2.7)
    U([(301,-77),(277,-35),(257,-27),(226,5)],None,VIOLET,2.7)
    U([(217,74),(225,53),(255,49),(266,19),(265,53),(223,60),(217,74)],'be7cdd')
    d=unit(e-w);v=normal(d)
    lag=sin(pi*t(f,3049,3070))-.65*sin(pi*t(f,3071,3091))
    gravity=xy(0,1)
    def c(a,b,g=0):return w+d*a+v*b+gravity*g
    def C(pts,*sty):p.ink([c(*pt) for pt in pts],*sty)
    # Wide cuff faces the underside of the palm. The trailing hem responds to
    # gravity in page space, even while the arm axis tips toward horizontal.
    drop=29*q+6*lag
    C([(84,-52),(110,-85),(135,-75),(161,-86),
       (187,-98),(207,-90),(223,-92),(278,-98),(335,-72),(358,-48),
       (372,18),(358,60),(302,87,9),(245,115,drop*.3),(216,115,drop),(175,104,drop),
       (163,101,drop),(145,89,drop),(127,73,drop*.28),(101,39,3),(82,-14),(84,-52)],
       DARK,'12021e',3)
    C([(206,-86),(228,-57),(242,-49),(300,-18),
        (259,-52),(230,-67),(206,-86)],'562568')
    C([(197,-88),(222,-83),(268,-50),(312,-9)],None,VIOLET,2.6)
    C([(243,-89),(255,-59),(292,-60),(321,-42)],None,'b375d2',2.2)
    C([(195,-17),(238,22),(262,15),(297,64,9),
        (252,29),(239,38),(195,-17)],'31104a')
    C([(208,-9),(250,19),(258,14),(309,78,8)],None,'d687ef',2.7)
    C([(162,73,drop),(170,90,drop),(194,100,drop),(227,101,drop*.8)],None,'cf85e8',2.1)
    C([(165,-50),(184,-43),(179,-9),(171,-4),
        (170,-24),(183,-32),(165,-50)],VIOLET)
    # Open cuff, inner lining, and skin projection. The actual lower arm stops
    # behind the cuff's lip. Its contact angle is continuous throughout the turn.
    C([(62,-37),(72,-2),(113,60),(141,82,drop*.4),(160,84,drop*.4),(166,76),(181,64),
        (156,24),(124,-32),(134,-79),(102,-73),(75,-70),(62,-37)],'1b0429','13031f',2.8)
    C([(62,-37),(69,-19),(98,41),(141,82,drop*.4),(141,59),(121,-30),(88,-52),
           (79,-53),(67,-47),(62,-37)],'090314')
    C([(-15,-22),(17,-30),(52,-27),(81,-30),(97,-21),(104,14),(113,26),
        (68,30),(18,26),(-11,24),(-26,14),(-24,-8),(-15,-22)],FLESH,BROWN,2.2)
    C([(71,-27),(78,-20),(98,11),(97,27),(104,27),(110,26),(113,26),
        (99,-8),(90,-22),(81,-30)],SHADE)
    C([(69,-39),(98,0),(108,46),(142,82,drop*.4),
        (174,80),(181,63),(188,53),(151,0),(147,-36),(129,-70),
        (95,-68),(84,-65),(69,-39)],DARK)
    C([(72,-39),(97,-3),(106,41),(145,80,drop*.4)],None,GILT,3.3)
    C([(136,-65),(143,-22),(155,16),(186,59)],None,'cf86e3',2.1)
    C([(146,-32),(155,-11),(157,-3),(173,24)],None,GILT,2.6)
    return d,v

def hand(p,f,state):
    joint,w,e,s,P,r,hold,release,away,q=state
    d,v=sleeve(p,f,w,e,s,q)
    def J(*args):return joint(*args)
    A=J((-80,-13),(-66,19),(-25,19),(55,-54))  # index metacarpal
    B=J((-36,-31),(-53,-24),(-8,-38),(18,-39))
    C=J((-15,-22),(-23,-32),(7,-29),(7,-18))
    # The proximal link points toward camera during pronation. Shorten its
    # projection instead of leaving a vertical spur in the end-on silhouette.
    foreshorten=sin(pi*t(f,3070,3080))
    B+=xy(8,14)*foreshorten
    A+=xy(17,-4)*foreshorten
    C+=xy(0,5)*foreshorten
    # Lift both knuckles on release before the fingertip extends.
    A+=xy(0,-4)*release
    B+=xy(0,-10)*release
    C+=xy(-5,-11)*release
    tip=J((0,-11),(0,-11),(0,-11),(0,-11))+xy(-2,-2)*hold+xy(-9,-12)*release
    root=J((-70,39),(-21,60),(45,51),(75,2))
    thumb=J((-14,23),(-5,25),(12,19),(14,11))+xy(-1.5,2)*hold+xy(9,14)*release
    # The wrist and the palm are joined before inking. A continuous contour
    # avoids a seam through the middle of the same hand when palm depth turns.
    kn=J((-78,7),(-59,34),(1,38),(69,-34))
    k=unit(kn-w); j=normal(k)
    def stroke(pts,widths,c):
        # Hand-drawn knuckles, rounded joints and a variable radius across each
        # phalanx, not an affine shrink of the finger image.
        for a,b,ra,rb in zip(pts,pts[1:],widths,widths[1:]):
            u=normal(unit(b-a))
            ra*=r;rb*=r
            p.ink([a+ra*u,a+ra*u,b+rb*u,b+rb*u,b-rb*u,b-rb*u,b-rb*u,
                   a-ra*u,a-ra*u,a-ra*u],c)
        for center,radius in zip(pts,widths):
            cv.circle(p.im,tuple(np.rint((center-p.o)*p.s).astype(int)),round(radius*r*p.s),tint(c),-1)
    def limb(pts,widths,ink=True,skin=FLESH):
        if ink:stroke(pts,np.asarray(widths)+1.9,BROWN)
        stroke(pts,widths,skin)
    # Closed fingers are tucked against the palm. Pinky, ring and middle are
    # animated independently and disappear behind the forefinger as it turns.
    digits=[
       [J((-87,16),(-64,52),(-4,53),(73,-21)),J((-63,29),(-49,66),(7,63),(53,-16)),J((-65,44),(-29,57),(24,57),(46,-7))],
       [J((-83,4),(-68,38),(-12,37),(69,-35)),J((-49,15),(-47,52),(6,55),(45,-25)),J((-53,36),(-23,46),(21,41),(35,-7))],
       [J((-77,-8),(-67,22),(-21,25),(55,-44)),J((-39,2),(-43,38),(-7,42),(30,-29)),J((-42,30),(-18,36),(19,35),(26,-10))]]
    # Base contour and then interior cel colour. Preserve a clean crease where
    # fingertips overlap. Reference drawings use warm dark sepia for skin.
    palm=[w,w+36*r*k,kn]
    limb(palm,[25/r,34,30])
    limb([w,root,thumb],[22/r,19,8])
    limb([kn,A,B,C,tip],[17,12,9,8,6.5])
    stroke([w,w+22*d],[23/r,23/r],FLESH)
    stroke(palm,[24.5/r,34,29],FLESH)
    stroke([w,root,thumb],[19/r,19,8],FLESH)
    stroke([kn,A,(A+B)*.5],[17,12,10.5],FLESH)
    for i,pts in enumerate(digits):
        limb(pts,[10,8.6,6.4],True,('fccea6','ffdab8',FLESH)[i])
        stroke([pts[0],.7*pts[0]+.3*pts[1]],[9.7,9.5],FLESH)
    # Thumb pad rounds under the stalk and unwraps only after contact.
    a=unit(thumb-root)
    offset=normal(a)
    limb([root,root*.45+thumb*.55+xy(0,-3),thumb],[13,11,8])
    stroke([root,root*.69+thumb*.31+xy(0,-1)],[15,12],FLESH)
    def crease(center,tan,height):
        across=normal(tan)*height
        p.ink([center-across,center-2*tan,center+across*.5,center+across],None,'985844',1.15)
    crease(root*.45+thumb*.55,a,4)
    crease((w+kn)*.5,k,8)
    # Index in front of the cap. The lower contour of its pad meets the cap.
    limb([A,B,C,tip],[10.5,8.5,7.6,6.3])
    stroke([A,(A+B)*.5],[11,9.2],FLESH)
    # Restore the smooth dorsal surface above each proximal knuckle.
    stroke([A,A*.6+kn*.4],[9.8,9],FLESH)
    a=unit(tip-C);ac=normal(a)
    p.ink([tip-9*a-4*ac,tip-3*a-6*ac,tip+5*a-4*ac,tip+4*a,
        tip+2*a+2*ac,tip-3*a+ac,tip-9*a-4*ac],'fff1db','b57960',.8)
    crease(B*.87+C*.13,unit(C-B),3.1)
    # Cap/stem in their original grip space. Explicitly reveal the lower
    # gills and avoid clipping the stalk over the back of the hand.
    if f<3084:draw_cap(p,P,r)

def draw_cap(p,P,r):
    def cap(pts,*colors):p.ink(arr(pts)*r+P,*colors)
    cap([(-5,4),(-5,18),(-11,33),(0,35),(12,35),(5,16),(5,4)],'ffe6bf',BROWN,2.1)
    cap([(-4,5),(-4,12),(-6,17),(-5,24),(-2,16),(1,16),(5,16),(4,9),(4,5),(-4,5)],'e2a470')
    cap([(-20,4),(-16,-6),(-10,-11),(0,-11),(10,-11),(18,-4),(20,3),
          (22,11),(-23,12),(-20,4)],'e6964c',BROWN,2.4)
    cap([(-16,6),(-7,3),(8,4),(17,5),(8,9),(-10,9),(-16,6)],'a34832')
    cap([(-12,-2),(-10,-6),(-6,-7),(-3,-7)],None,'ffdf9d',2)
    cap([(6,-6),(10,-4),(11,-2),(13,0)],None,'b76339',1.2)
    for i in range(-12,15,5):cap([(i,6),(i*1.2,7.1)],None,'ffc189',1.1)


@lru_cache(1)
def portrait():
    a=I.open(DUAL/'03_3049_layer.png').convert('RGBA')
    # Split under the loose forelock. Draw the moving shoulder and sleeve behind it.
    portrait=archive.cut(a,[(570,0),(570,576),(645,550),(687,490),(693,569),
                          (709,584),(695,622),(666,651),(647,676),(655,704),
                          (673,733),(668,746),(631,810),(640,891),(1376,896),(1376,0)])
    # The buried edge of the far strand is a tapered lock above the moving shoulder.
    p=Pen((624,422,755,825))
    p.ink([(689,437),(669,500),(611,539),(671,581),(633,546),(670,507),(689,437)],'0e0518')
    p.ink([(646,676),(646,697),(653,715),(676,732),(653,705),(642,686),(650,675)],'461453')
    put(portrait,p.finish(),624,422)
    # Round the deltoid behind the lock, extending the original skin up to
    # the moving lower seam, with no exposed vertical crop or floating slivers.
    base=blank(a.size)
    p=Pen((655,459,792,623))
    p.ink([(692,524),(703,500),(718,492),(744,500),(762,521),(719,566),(721,595),
            (700,591),(694,571),(692,555),(688,547),(688,532),(692,524)],FLESH)
    put(base,p.finish(),655,459)
    put(base,portrait)
    portrait=base
    # Remove only isolated sleeve overhang outside the curl.
    a=np.array(portrait)
    a[804:881,:632]=0
    return I.fromarray(a)

@lru_cache(1)
def table():
    b=paper().copy()
    for x in range(116,1240,68):ln(b,[(x,0),(x-106,470)],'#d6c7be',1)
    D.Draw(b).rectangle((0,461,1279,719),'#e8daca')
    ln(b,[(0,460),(1279,460)],N,4)
    for i in range(14):ln(b,[(0,475+15*i),(1279,488+15*i)],'#d4c3b4',1)
    # Roast and platter retain the sear monitor's actual engraved hatch marks.
    ell(b,343,538,310,94,N)
    ell(b,343,527,310,90,W)
    for rr in (286,279,260):ell(b,343,527,rr,round(rr*.28),None,S)
    core=I.open(V/'A20_R1/early/3180.png').convert('RGBA').crop((666,205,1135,498))
    a=np.asarray(core)
    m=((a[:,:,0].astype('i')>a[:,:,1].astype('i')+8)&(a[:,:,1]<150))|(a[:,:,0]<100)
    contours,_=cv.findContours(m.astype('uint8'),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    alpha=np.zeros(m.shape,'uint8')
    cv.drawContours(alpha,[max(contours,key=cv.contourArea)],-1,255,-1)
    core.putalpha(I.fromarray(alpha))
    put(b,core.resize((438,151),L),102,430)
    return b
@lru_cache(1)
def screen():
    y,x=np.indices((394,544),dtype='f')
    return x,y,np.clip((np.sin((x+y)*1.57)+np.cos((x-y)*1.4))*.27+.54,.05,1)
def steam(b,f):
    x,y,dots=screen()
    rise=(f-3021)*2.15
    a=np.zeros_like(x)
    # Unequal convection plumes, moving through a fixed cross-screen.
    for j in range(3):
        u=(394-y)/394
        phase=.041*(y+rise)+2.25*j
        center=116+128*j+u*(39*np.sin(phase*.77)+31*np.sin(phase*.41+j+2))
        width=13+(14+11*np.cos(phase*.32+j))*u
        dense=np.clip((1-u)**.76*(1+.42*np.cos(phase)),0,1)
        a+=np.exp(-((center-x)/width)**2)*dense
        a+=.61*np.exp(-((center+14-x)/7.5)**2)*dense
    a=np.clip(a*(.58+dots*.62)*(130+77*t(f,3077,3100)),0,220)
    vapor=I.new('RGBA',(544,394),'#fffdf3')
    vapor.putalpha(I.fromarray(np.uint8(a)))
    put(b,vapor,38,76)
def offer(f):
    b=table().copy()
    steam(b,f)
    z=blank()
    a=portrait().copy()
    state=grip_state(f)
    _,w,e,s,P,r,hold,release,away,q=state
    look(a,[(752,359,14,19),(861,393,17,16)],.35-2.2*q,.7-2.7*q)
    pivot=xy(811,797)
    tilt=key(f,(3021,-.5),(3047,.65),(3069,-.78),(3086,-1.36),(3091,-1.15))
    mm=R(tilt)*.71
    pos=xy(316,14)+pivot*.71
    project=lambda p: (arr(p)-pivot)@mm+pos
    pen=Pen((0,70,853,920),2)
    hand(pen,f,state)
    stamp(z,pen.finish(),.71*R(0),(0,0),xy(316,14)+pen.o*.71)
    stamp(z,a,mm,pivot,pos)
    D.Draw(z).rectangle((0,593,1279,719),(0,0,0,0))
    star=project((921,302))
    bun=project((1068,284))
    archive.strand(z,*star,[[(-35,2),(-11,-8),(1,-34),(8,-7),(25,1),(7,10),(1,34),(-10,10)]],.08,-35,35)
    # Transfer from fingertips to cursor. Before the transfer the mushroom is
    # inside the entry cel, after it the mushroom never joins the dispersal.
    tip=xy(316,14)+.71*(P+xy(0,35*r))
    finish(b,z,f,3,star,bun)
    if f>=3084:
        # Reconstruct just the prop above the pointer on the transfer plane.
        prop=Pen((100,250,180,350),3)
        draw_cap(prop,P,r)
        stamp(b,prop.finish(),.71*R(0),(0,0),xy(316,14)+prop.o*.71)
    poly(b,[(560,597),(591,592),(1279,592),(1279,617),(536,617)],'#cbaf92',N,2)
    for i in range(599,616,4):ln(b,[(612,i),(1279,i)],'#a78978' if i%8==7 else '#dac5af',1)
    ln(b,[(588,595),(1279,595)],W,2)
    for nailx in range(596,1278,8):ln(b,[(nailx,599),(nailx-10,614)],'#987860',1)
    approach=t(f,3021,3046);catch=t(f,3051,3084)
    cursor=xy(273+147*approach,380-120*approach)
    pt=cursor*(1-catch)+xy(413.98,255.684)*catch
    if f>=3084:pt=tip
    archive.pointer(b,*pt,1.03)
    lyrics(b,f,3)
    return b
def render(f,base):
    if 1856<=f<=1939:b=aubergine(f)
    elif 3021<=f<=3112:b=offer(f)
    else:raise ValueError(f)
    rgb=np.maximum(np.asarray(b)[:,:,:3],np.array([12,10,24],np.uint8))
    return I.fromarray(rgb)

