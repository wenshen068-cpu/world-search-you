"""A21 R3 | Isolated redraw of III-P1. II-P1 held from R2. 30 Hz drawing in the original cel coordinates."""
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
    # Remove only isolated sleeve overhang outside the curl.
    a=np.array(portrait)
    a[804:881,:648]=0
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
    q=t(f,3049,3084)
    look(a,[(752,359,14,19),(861,393,17,16)],.35-2.2*q,.7-2.7*q)
    pivot=xy(811,797)
    tilt=key(f,(3021,-.5),(3047,.65),(3069,-.78),(3086,-1.36),(3091,-1.15))
    mm=R(tilt)*.71
    pos=xy(316,14)+pivot*.71
    project=lambda p: (arr(p)-pivot)@mm+pos
    tip=articulated_arm(z,f,project((746,510)))
    stamp(z,a,mm,pivot,pos)
    D.Draw(z).rectangle((0,593,1279,719),(0,0,0,0))
    star=project((921,302))
    bun=project((1068,284))
    archive.strand(z,*star,[[(-35,2),(-11,-8),(1,-34),(8,-7),(25,1),(7,10),(1,34),(-10,10)]],.08,-35,35)
    # Transfer from fingertips to cursor. Before the transfer the mushroom is
    # inside the entry cel, after it the mushroom never joins the dispersal.
    finish(b,z,f,3,star,bun)
    if f>=3084:
        place_prop(b)
    poly(b,[(560,597),(591,592),(1279,592),(1279,617),(536,617)],'#cbaf92',N,2)
    for i in range(599,616,4):ln(b,[(612,i),(1279,i)],'#a78978' if i%8==7 else '#dac5af',1)
    ln(b,[(588,595),(1279,595)],W,2)
    for nailx in range(596,1278,8):ln(b,[(nailx,599),(nailx-10,614)],'#987860',1)
    approach=t(f,3021,3046);catch=t(f,3051,3084)
    cursor=xy(273+147*approach,380-120*approach)
    pt=cursor*(1-catch)+LANDING*catch
    if f>=3084:pt=LANDING
    archive.pointer(b,*pt,1.03)
    lyrics(b,f,3)
    return b
def render(f,base):
    if 1856<=f<=1939:b=aubergine(f)
    elif 3021<=f<=3112:b=offer(f)
    else:raise ValueError(f)
    rgb=np.maximum(np.asarray(b)[:,:,:3],np.array([12,10,24],np.uint8))
    return I.fromarray(rgb)


# III-P1 / R3. The full painted arm, including the hem and the actual fingers,
# is an original cel (left.png) made from the locked 03_3084_layer pose.
# No outlines, fingers, joints, cloth or anatomical shapes are drawn in code.
SH=xy(1363,242)
EL=xy(911,807)
WR=xy(403,307)
GR=xy(90,368)
LANDING=xy(414,255.7)
END_SCALE=.332
OFFER=LANDING-xy(0,88)*END_SCALE
def matte_part(source,points):
    return archive.cut(source,points)
def without(source,cut):
    a=source.copy()
    a.putalpha(I.fromarray(cv.subtract(np.asarray(a.getchannel('A')),np.asarray(cut.getchannel('A')))))
    return a
@lru_cache(1)
def cels():
    a=I.open(HERE/'left.png').convert('RGBA')
    assert a.size==(1536,1024)
    prop=matte_part(a,[(26,354),(70,352),(90,345),(113,332),(128,372),(122,379),(116,387),
                 (108,391),(109,466),(41,469)])
    hand=without(a,prop)
    ix=matte_part(hand,[(12,210),(182,201),(189,261),(185,271),(151,278),
               (133,294),(114,321),(104,353),(23,368)])
    th=matte_part(hand,[(96,358),(142,358),(175,348),(210,340),(241,326),
                (253,330),(259,394),(126,425)])
    # Let the source knuckle areas tuck behind the palm at both hinge points.
    base=without(hand,matte_part(ix,[(0,0),(155,0),(167,285),(121,348),(0,374)]))
    base=without(base,matte_part(th,[(92,337),(236,331),(223,405),(63,415)]))
    folded=matte_part(hand,[(134,322),(169,318),(195,314),(209,318),
                 (216,337),(195,346),(154,356),(137,342)])
    prop=matte_part(prop,[(49,354),(74,352),(93,345),(114,342),(128,370),(116,388),
                 (104,390),(109,466),(41,469)])
    return a,base,ix,th,prop.crop((42,328,136,470)),folded
def place_prop(dst):
    ink=cels()[4].resize((47,71),L)
    stamp(dst,ink,R(0)*(2*END_SCALE),(24,20),OFFER)
def state(f,shoulder):
    # The upper arm is attached to the same shoulder as the locked portrait.
    # Screen-space targets drive a two-link inverse kinematic chain with
    # constant native bone lengths, and one wrist pronation angle.
    q=t(f,3048,3084)
    gather=t(f,3028,3043)
    scale=.304+(END_SCALE-.304)*q
    point=xy(571+20*gather+(OFFER[0]-591)*q,305+28*gather+(OFFER[1]-333)*q-62*sin(pi*q))
    if f>=3084:point=OFFER.copy()
    lift=t(f,3084,3090)
    move=t(f,3085,3098)
    cap=point+xy(14*lift+16*move,-10*lift-20*move)
    gamma=key(f,(3021,17),(3034,19),(3049,34),(3061,44),(3084,0),(3093,5))
    wrist=cap+(WR-GR)@R(gamma)*scale
    line=wrist-shoulder
    l=np.linalg.norm(line)
    u=np.linalg.norm(EL-SH)*scale
    v=np.linalg.norm(WR-EL)*scale
    theta=atan2(*line[::-1])-acos(float(np.clip((l*l+u*u-v*v)/(2*u*l),-1,1)))
    e=shoulder+u*xy(cos(theta),sin(theta))
    a=(degrees(theta-atan2(*(EL-SH)[::-1]))+180)%360-180
    b=(degrees(atan2(*(wrist-e)[::-1])-atan2(*(WR-EL)[::-1]))+180)%360-180
    return e,wrist,cap,scale,a,b,gamma
def prepared_hand(f):
    a,base,ix,th,prop,folded=cels()
    if f<3084:return a
    u=t(f,3084,3089)
    z=blank((301,476))
    for src,pivot,degrees_ in ((folded,(257,295),-7.9*u),(ix,(179,252),12*u)):
        stamp(z,src.crop((0,0,301,476)),R(degrees_),pivot,pivot)
    put(z,base.crop((0,0,301,476)))
    stamp(z,th.crop((0,0,301,476)),R(-8*u),(243,359),(243,359))
    joint=base.copy()
    joint.paste(z,(0,0))
    return joint

def projected(pose,src,drag):
    # Exact rigid transforms on the palm and both shafts. Smooth local rotations
    # inside the wrist crease and the pleated elbow only. A delayed fabric weight
    # moves just the hanging hem in gravity's direction, independently of wrist.
    e,wrist,cap,scale,a,b,g=pose
    x,y=src
    if x<500:
        u=t(x,317,500)
        return wrist+(src-WR)@R(g+(b-g)*u)*scale
    u=t(x,708,1142)
    r=e+(src-EL)@R(b+(a-b)*u)*scale
    r+=xy(1.5,7.2)*drag*t(y,673,966)*t(x,500,668)*(1-t(x,1040,1140))
    return r
def plate_patch(dst,src,src_tri,dst_tri):
    mat=cv.getAffineTransform(arr(src_tri),arr(dst_tri))
    x,y,w,h=cv.boundingRect(arr(dst_tri))
    mat[:,2]-=arr([x,y])
    ink=cv.warpAffine(src,mat,(w,h),flags=cv.INTER_LINEAR)
    mask=np.zeros((h,w),np.uint8)
    cv.fillConvexPoly(mask,np.rint((arr(dst_tri)-xy(x,y))*16).astype('i'),255,shift=4)
    cv.copyTo(ink,mask,dst[y:y+h,x:x+w])
def articulated_arm(z,f,shoulder):
    pose=state(f,shoulder)
    e,wrist,cap,scale,a,b,g=pose
    drag=sin(pi*t(f,3049,3070))-.6*sin(pi*t(f,3070,3089))
    # Register the painted cel at 2x and downsample once. Only folded areas use
    # small triangles. Closed hand, digits, mushroom, shoulder and cuff retain
    # all the original painted contour pixels.
    src=np.asarray(prepared_hand(f).convert('RGBa'))
    origin=xy(252,15)
    surface=np.zeros((1500,1550,4),np.uint8)
    # Narrow strips track the two dynamic bends in the painted fabric.
    xs=[18,317,351,382,407,433,463,500,602,708,748,791,829,868,908,949,990,1030,1070,1107,1142,1500]
    for x0,x1 in zip(xs,xs[1:]):
        if x0==18:row=[178,475]
        elif x0<500:row=[175,230,275,307,350,408,456,521]
        elif x0<602:row=[254,473,620,750,878]
        elif x0<708:row=[303,514,675,791,959]
        elif x0<1142:row=[309,424,525,609,677,742,807,879,970]
        else:row=[90,802]
        for y0,y1 in zip(row,row[1:]):
            if not np.any(src[y0:y1,x0:x1,3]):continue
            corners=[xy(x0,y0),xy(x1,y0),xy(x1,y1),xy(x0,y1)]
            dst_points=[2*(projected(pose,p,drag)-origin) for p in corners]
            for ids in ((0,1,2),(0,2,3)):
                src_tri=[corners[i] for i in ids]
                dst_tri=[dst_points[i] for i in ids]
                plate_patch(surface,src,src_tri,dst_tri)
    out=cv.resize(surface,(775,750),interpolation=cv.INTER_AREA)
    put(z,I.fromarray(out,'RGBa').convert('RGBA'),*origin)
    return cap+xy(0,88)@R(g)*scale

