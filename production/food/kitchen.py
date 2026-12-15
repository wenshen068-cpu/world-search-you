"""WSY III plates, pan and steak halves. Drawn to the existing camera and lyrics.
No character rasterisation; the recollection uses a small occlusion-safe table inset.
"""
from pen import *
from random import Random
from types import ModuleType

RANGES=[(2903,3218)]
HERE=Path(__file__).resolve().parent
LP=I.Resampling.LANCZOS
INK='#24192d';BLACK='#1a1a2e';CARMINE='#79302c';CAROB='#4d2230';TAN='#df8748'
BUTTER='#ffda96';CREAM='#fff1c3';LIGHT='#fff8e6'
# Borrow the VI print primitives on a private canvas, so the table and the
# eventual spoon are the very same mushroom painting.
pc=module('food_press',ROOT.parent/'WSY_VI_Climax_R2/src/press.py')
pc.window_pic=None
module('food_plate',HERE/'vi_food.py').install(pc)
# Bind only the kitchen props. Keep the upstream timing and re-opening mechanism.
c=module('food_thermal_76',PRE/'76/render.py')
seam=ModuleType('food_cutaway')
seam.c=c
seam.ink=module('food_thermal_w1',OLD/'imprint.py')
src2=ROOT.parent/'WSY_W1W7_R2/cutaway.py'
code='from pen import *\nimport inspect\n'+src2.read_text('utf-8-sig').split("ink=module('thermal',OLD/'imprint.py')",1)[1]
exec(compile(code,str(src2),'exec'),seam.__dict__)
del code

def put(b,img,x,y):
    if b.mode=='RGBA':
        b.alpha_composite(img,(round(x),round(y)))
    else:
        b.paste(img,(round(x),round(y)),img if img.mode=='RGBA' else None)

def draw(p,st,col=None,stroke=None,w=1):
    return p.p(pc.svg(st),col,stroke,w)

def arc(p,x,y,rx,ry,start,end,col,w=1):
    r=sk.Rect.MakeXYWH(x-rx,y-ry,rx*2,ry*2)
    p.c.drawArc(r,start,end-start,False,mat(col,w))

def flare(p,x,y,r,k=1):
    with p.tr(x,y,13,r):
        p.p([(-1,0),(-.1,-.085),(0,-1.34),(.1,-.085),(1,0),(.12,.08),(0,1.32),(-.12,.08)],(CREAM,k))
        p.d(0,0,.175,(LIGHT,k))

@cache(1)
def cap_cel():
    p=Page(320,304,2,160,152)
    pc.b=p.c
    pc.vi_sprout()
    del pc.b
    return p.done()
@cache(77)
def cap_view(w,a):
    # The original handed-off cap in memory is intentionally left untouched.
    z=cap_cel().resize((w,round(.95*w)),LP)
    return z.rotate(a,I.Resampling.BICUBIC,expand=True)
def cap(b,x,y,s=1,a=0):
    z=cap_view(max(5,round(s*67)),round(a+15,1))
    put(b,z,x-z.width/2,y-z.height/2)

# Rounded, uneven chateaubriand, taller on the right. The side is inked separately,
# with a double at the front where the muscle folds back into the fat cap.
loft='M-222 -21 C-220 -44 -203 -61 -181 -70 Q-168 -81 -144 -86 Q-127 -94 -98 -93 C-75 -91 -45 -106 -19 -111 Q6 -120 35 -116 Q75 -121 107 -104 Q127 -101 141 -88 C155 -84 175 -66 181 -55 Q207 -40 217 -20 C233 3 223 24 207 34 C197 48 178 49 169 58 Q151 70 131 74 C112 87 71 101 50 104 Q28 114 5 110 C-21 114 -42 105 -59 106 Q-86 107 -110 97 C-138 94 -168 76 -184 65 C-205 52 -227 30 -222 11 Q-228 -2 -222 -21 Z'
flank='M-222 0 C-230 21 -226 52 -214 69 Q-201 92 -168 103 Q-132 128 -90 133 C-67 141 -49 137 -39 141 Q-15 151 14 146 C30 150 47 145 66 140 C98 136 133 113 158 106 Q191 86 210 75 Q231 53 225 27 L222 -8 L-117 -54 Z'
front='M-224 -12 C-225 19 -205 52 -184 65 C-168 76 -138 94 -110 97 Q-86 107 -59 106 C-42 105 -21 114 5 110 Q28 114 50 104 C71 101 112 87 131 74 Q151 70 169 58 C178 49 197 48 207 34 C223 24 233 3 217 -20'
def fibres(p,rnd):
    draw(p,flank,grad(-220,45,215,35,'#582431','#b44e32','#7a2829','#91312d','#4a1f2d','#703128','#371a29'),BLACK,4.4)
    with p.clip(pc.svg(flank)):
        # Bright stripes at the changing plane of a browned edge.
        for i in range(58):
            x=rnd(-227,224);y=107-78*(x/220)**2
            with p.tr(x,y+rnd(0,19),-x*.18,rnd(.6,1.4)):
                draw(p,'M-14 5 L-6 2 Q-2 4 5 -1 L15 -3 Q11 3 4 3 L7 6 L-4 5 L-7 8 Z',rndcolor(rnd,[('#f28246',.42),(INK,.48),('#faa760',.35)]))
        for i in range(201):
            x=rnd(-230,229);y=102-78*(x/228)**2+rnd(-17,38)
            d=rnd(3,23)
            p.l([(x,y),(x+rnd(-4,6),y+.48*d,x+rnd(-8,3),y+d)],rndcolor(rnd,[(BLACK,.69),(CARMINE,.75),(TAN,.56),('#ffc986',.51)]),rnd(.67,2.05))
        for j in [6,15,19,31]:
            with p.tr(0,j):
                draw(p,front,None,((TAN if j in [6,19] else CAROB),.47),1.45)
        draw(p,'M-226 49 Q-215 67 -181 79 Q-171 82 -153 96 L-138 97 Q-122 107 -100 112 L-85 112 Q-69 117 -49 117 Q-24 116 -6 124 L-25 124 L-21 126 Q-52 121 -71 123 L-90 118 Q-110 118 -126 109 Q-151 107 -174 91 L-185 90 Q-207 78 -226 49 Z',('#f29353',.76))
        draw(p,'M-228 58 Q-177 110 -134 113 Q-114 129 -67 129 Q-46 128 -29 137 C21 150 41 131 74 130 Q134 110 165 90 Q204 75 227 34 L232 148 L-227 155 Z',('#3c192d',.66))
        draw(p,'M76 118 L95 108 L107 108 Q118 98 142 94 L154 86 L175 80 L140 100 L122 102 L106 112 Z',('#ffac64',.81))
        draw(p,'M-189 83 L-177 85 L-163 94 L-160 98 Q-173 96 -189 83 Z M-98 115 L-71 118 L-76 119 L-102 117 Z M11 129 Q38 123 51 126 L28 130 L26 127 Z',BUTTER)

def rndcolor(rnd,cols):
    return cols[int(rnd(0,len(cols)-1e-6))]

def crust(p,rnd,phase):
    fills=[('#f9ac85','#cd6058','#852f44','#71283b'),('#ef955e','#c45937','#963525','#5d2230'),('#e18d4a','#ad4727','#702725','#442132'),('#dc883e','#ad4b25','#6b2522','#472232')]
    draw(p,loft,radial(-47,-61,282,*fills[phase]),BLACK,4.2)
    with p.clip(pc.svg(loft)):
        draw(p,'M-226 -9 Q-207 -71 -140 -69 L-100 -83 Q-60 -77 -22 -97 L24 -104 L51 -101 L91 -112 L45 -127 L-175 -121 Z M-196 56 Q-146 84 -104 80 Q-79 90 -64 84 Q-45 93 6 88 Q43 91 74 75 Q109 69 148 52 Q169 55 217 8 L213 106 L-135 124 Z',('#442032',.42))
        for i in range(117):
            x,y=rnd(-228,227),rnd(-119,110)
            with p.tr(x,y,rnd(-45,33),rnd(.4,1.82)):
                draw(p,'M-11 0 Q-4 -4 -1 -2 L6 -4 L9 -3 L6 0 L15 3 L5 2 L-4 3 Z',rndcolor(rnd,[('#ffb657',.24),('#f7823f',.32),('#78302d',.25),('#ffcc7f',.3),(CAROB,.3)]))
        # Torn, branching marbling. Naturally paler through the centre.
        draw(p,'M-204 -20 Q-177 -47 -143 -48 L-129 -55 L-89 -57 Q-41 -45 -23 -53 Q-41 -46 -59 -46 L-84 -48 L-82 -44 L-99 -52 Q-122 -55 -133 -47 Q-155 -47 -204 -20 Z M66 -109 Q86 -92 89 -68 Q81 -43 62 -33 L48 -9 L60 -2 L50 -4 Q27 16 14 25 Q35 0 46 -10 L57 -35 Q75 -53 76 -67 L70 -74 L82 -70 Z M-100 86 Q-114 61 -104 49 L-102 39 Q-88 28 -64 28 Q-96 34 -96 48 L-78 55 L-93 54 Z M73 78 L118 44 L127 31 L150 24 Q175 14 176 -4 Q188 21 142 28 L127 43 L110 57 Z',('#ffd496',.7-.13*phase))
        for i in range(900):
            x=rnd(-225,225);y=rnd(-120,120)
            r=rnd(.36,1.9)*(1.6 if i%7==0 else 1)
            c=rndcolor(rnd,[(TAN,.6),(CAROB,.66),(BUTTER,.44),(CARMINE,.61),(INK,.6)])
            p.e(x,y,r*1.3,r*.86,c)
            if not i%4:p.l([(x-r*.6,y-r*.84),(x+r*.6,y-r*.72)],(BUTTER,.7),.65)
        heat=(.18,.5,.76,1.)[phase]
        # Arcs and missing segments of the hot grid avoid a tiled lattice.
        for direction in (1,-1):
            with p.tr(0,0,34*direction):
                for j in range(-4,5):
                    x=j*57+rnd(-5,4)
                    with p.tr(x,0,rnd(-2.6,2.6)):
                        d=heat*(1 if direction==1 else .87)
                        p.l([(0,-260),(-6,-84,7,61,1,248)],('#762321',d*.7),19)
                        p.l([(1,-250),(-5,-84,8,61,1,248)],('#341928',d*.66),9)
                        for k in range(31):
                            u=rnd(-9,5);y=rnd(-230,230);h=rnd(6,43)
                            p.p([(u,y),(u+2,y-6),(u+3.6,y+h*.64),(u+1,y+h),(u-1,y+h*.35)],(rndcolor(rnd,[INK,'#491e22','#341927','#682519']),rnd(.5,.98)*d))
                            if not k%3:p.l([(u+5,y),(u+4,y+h*.39)],(TAN,d*.8),rnd(.9,1.7))
                        for k in range(41):
                            p.d(rnd(-11,9),rnd(-220,220),rnd(.7,3.5),(INK,rnd(.33,.9)*d))
        draw(p,'M-224 8 Q-222 -58 -166 -65 Q-145 -86 -103 -79 Q-75 -74 -40 -94 Q-9 -106 13 -103 Q54 -109 104 -92 Q83 -106 37 -113 Q8 -116 -17 -108 Q-44 -106 -82 -91 L-110 -90 Q-153 -88 -174 -74 L-213 -55 Z M-216 13 Q-170 75 -89 83 C-41 90 27 124 129 61 Q177 46 210 13 Q199 47 151 61 L124 71 Q73 99 9 108 Q-15 112 -68 101 Q-119 103 -180 63 Z',('#ec8e4a',.56))
        draw(p,'M-213 -35 Q-185 -73 -148 -69 L-128 -77 L-91 -77 L-74 -82 L-104 -72 L-121 -74 L-139 -67 L-151 -64 Q-183 -62 -213 -35 Z M4 -106 Q37 -118 81 -102 Q61 -109 4 -106 Z M-67 -25 L-51 -29 L-41 -26 L-59 -26 L-76 -16 Z M146 -70 L157 -62 L153 -61 Z',('#ffd488',.92))
        for i in range(141):
            x=rnd(-214,213);y=rnd(-103,106);r=rnd(.5,2.36)
            with p.tr(x,y,rnd(-41,41),r):
                if i%4:
                    p.p([(-1,-.6),(.5,-1),(1.25,.4),(.27,1),(-1,.62)],INK if i%5 else BUTTER)
                    p.l([(-1,-.5),(.5,-.95)],('#fbc16b',.7),.46)
                else:
                    p.p([(-3,0),(-1,-1),(1,-.8),(2,0),(-1,.22)],CREAM)
    draw(p,loft,None,INK,3.1)

@cache(5)
def joint(phase):
    p=Page(512,336,3,256,156)
    rnd=Random(8811).uniform
    fibres(p,rnd)
    crust(p,rnd,phase)
    return texture(p.done(),2.62,3021)

@cache(64)
def steak(r,h,phase):
    src=joint(phase)
    w=round(src.width*r/241);v=round(src.height*h/132)
    z=src if w==512 and v==336 else src.resize((w,v),LP)
    return z,round(w/2),round(156*h/132)
def fillet(b,x,y,r,h,phase,cut=0):
    z,hw,hh=steak(r,h,phase)
    if cut:
        put(b,z.crop((0,0,hw,z.height)),x-hw-cut,y-hh)
        put(b,z.crop((hw,0,z.width,z.height)),x+cut,y-hh)
    else:
        put(b,z,x-hw,y-hh)


def slice_(p,x,y,a,size):
    # Mushroom section through a thin, browned cap and tender crumb.
    with p.tr(x,y,a,size):
        st='M-29 0 C-28 -17 -16 -27 -1 -26 C14 -28 31 -13 30 -2 Q30 5 20 5 L10 3 Q8 6 13 17 L16 22 Q16 26 5 26 L-8 25 Q-14 25 -10 18 L-8 2 Q-23 10 -29 0 Z'
        with p.tr(2,5):draw(p,st,('#541d21',.71))
        draw(p,st,grad(-20,-22,9,24,'#9a4329','#e39453','#ffd087','#955032'),CAROB,2.2)
        draw(p,'M-25 -1 Q-19 -21 -2 -21 C10 -25 24 -11 26 -2 Q24 2 12 -1 L3 -4 L11 21 L-5 21 Q-3 8 -5 -3 Q-20 1 -25 -1 Z',grad(-18,-10,9,16,'#ffedba','#ffe096','#f9bf74','#ffe4a9'))
        draw(p,'M-26 0 Q-28 -8 -18 -9 Q-11 -9 -6 -1 Q-18 -3 -24 2 Z M11 -2 Q15 -9 22 -7 Q27 -3 28 -1 L26 2 Z',CARMINE)
        for j in range(4):
            p.l([(-24+4*j,-3),(-21+4*j,-7)],('#ffb25f',.82),1.3)
            p.l([(10+4*j,-2),(12+4*j,-6)],('#ffb25f',.82),1.1)
        p.l([(-16,-11),(-8,-21,6,-17)],LIGHT,1.77)
        p.l([(0,6),(3,18)],TAN,1.12)
def herb(p,x,y,a,size=1):
    with p.tr(x,y,a,size):
        draw(p,'M-54 8 Q-15 -2 48 -1',None,('#402329',.71),5)
        draw(p,'M-54 5 Q-15 -6 48 -4',None,'#324335',3)
        draw(p,'M-54 5 Q-15 -6 48 -4',None,'#c7c669',1.18)
        for i in range(11):
            v=-33+i*7.4
            for s in [-1,1]:
                with p.tr(v,1-.14*(v+30)+.0012*(v+30)**2,0,1,s):
                    h=(17+6*sin(i*2.7+s))*(1-.045*i)
                    d=18+7*sin(i*.9+s)
                    p.p([(0,-1),(1,-6,d*.47,-h+3,d,-h),(d*.59,-h*.35,4,4,0,1)],grad(0,1,d,-h,'#20433c','#698948','#a8b858'),'#253532',.92)
                    p.l([(3,-1),(d*.37,-h*.43,d*.8,-h*.87)],('#f6ea8e',.71),.86)
def sauce_(p):
    st='M-150 -2 Q-166 -23 -138 -29 C-127 -44 -111 -42 -95 -44 C-72 -37 -78 -61 -56 -63 Q-42 -71 -20 -62 C0 -67 8 -87 47 -78 Q65 -81 82 -67 C103 -60 127 -68 135 -51 Q176 -42 161 -22 Q186 -8 156 7 C153 23 116 14 110 43 Q100 65 72 60 Q60 81 32 71 C20 68 16 83 1 81 C-20 81 -24 104 -39 99 Q-48 96 -50 78 Q-61 62 -82 66 C-97 67 -97 52 -120 52 Q-144 44 -139 32 Q-166 31 -147 16 Z'
    with p.tr(0,5):
        draw(p,st,('#4a1825',.72),('#371924',.65),3.5)
    draw(p,st,radial(-26,-53,174,'#f8b264','#ce783e','#a84e26','#773020'),CAROB,2.35)
    rnd=Random(444).uniform
    with p.clip(pc.svg(st)):
        for i in range(119):
            u=rnd(-160,162);v=rnd(-69,83);d=rnd(.7,2.3)
            with p.tr(u,v,rnd(-26,26),d):
                draw(p,'M-8 0 Q-4 -5 -1 -3 Q7 -5 8 1 Q1 -2 -2 1 Z',rndcolor(rnd,[('#ffe293',.43),('#ffb951',.47),('#692225',.31)]))
        for i in range(180):
            u=rnd(-155,157);v=rnd(-73,77);d=rnd(.35,1.67)
            p.e(u,v,d*1.45,d,rndcolor(rnd,[CAROB,TAN,BUTTER,('#4a3532',.85)]))
    draw(p,'M-146 -21 Q-123 -42 -94 -37 Q-137 -34 -137 -19 Z M-73 -48 Q-52 -68 -23 -56 Q-50 -58 -66 -49 Z M20 -70 Q45 -80 69 -65 Q44 -71 20 -70 Z M117 -54 Q164 -48 153 -25 Q149 -46 117 -54 Z M-143 23 Q-124 10 -94 18 Q-128 16 -143 27 Z M-86 55 Q-68 44 -49 62 Q-66 52 -86 55 Z M-44 68 Q-40 90 -36 88 Q-41 99 -44 68 Z M83 49 Q94 52 102 26 Q102 48 83 49 Z M-4 56 Q30 60 39 41 Q36 62 -4 56 Z',('#fff3ae',.87))
    for a in [(-101,-14,-36,.86),(57,-51,18,.69),(-45,33,66,.73),(81,18,109,.94),(4,-5,-7,1.04),(125,-23,37,.71)]:
        slice_(p,*a)
    for i in range(19):
        x=rnd(-118,118);y=rnd(-39,49)
        with p.tr(x,y,rnd(-91,90)):
            p.p([(-4,-.9),(.5,-1.8),(5,0),(3,1),(-4,1)],'#41532e')
            p.l([(-4,-1),(2,-.52)],'#b4be5e',.85)
    for x,y,r in [(-64,-28,3),(-49,-24,2.7),(27,11,2),(31,16,1.45),(53,37,2.3),(87,-7,1.6),(-1,45,1.9),(-128,5,3.2)]:
        p.e(x,y,1.43*r,r,CREAM)

@cache(1)
def sauce():
    p=Page(390,231,3,195,104)
    sauce_(p)
    return texture(p.done(),1.98,810)
def nappe(b,x,y,r,h,d):
    if d<.018:return
    w=max(3,round(390*r/241*d));v=max(3,round(231*h/132*d))
    z=sauce().resize((w,v),LP)
    put(b,z,x-w/2,y-104*v/231)
    if d>.68:
        k=round(60*(d-.68)/.32)
        if k<3:return
        u=Page(6*k,round(k*2.5),2,3*k,k)
        with u.tr(0,0,-5,.021*k,.013*k):herb(u,0,0,-9,.83)
        put(b,u.done(),x+.12*r-u.w*.5,y-.26*h-k)

# Cast iron. The rivets, rim, and handle move as one rigid piece.
@cache(1)
def iron():
    p=Page(1124,382,2,465,157)
    with p.tr(7,123,0,1,.219):
        p.d(0,0,451,radial(0,0,451,(INK,.8),(INK,.51),(INK,.39),(INK,.32),(INK,0)))
    draw(p,'M360 -12 L446 -53 L477 -58 L647 -139 L672 -90 L490 -12 L453 -5 L376 34 Z',grad(561,-106,586,-53,BLACK,'#677083','#30394b','#1b1d32','#32313f',INK),BLACK,4)
    draw(p,'M456 -48 L655 -136 L663 -110 L459 -25 Z',grad(492,-76,502,-47,'#45222a','#bc602f','#efad62','#7e3b26','#40212a'),INK,2)
    draw(p,'M469 -50 L645 -129 L631 -120 L484 -49 Z M463 -49 L479 -57 L469 -47 L464 -43 Z',CREAM)
    for j in range(6):
        x=474+j*6
        p.l([(x,-57-j*2.6),(x+18,-22-j*2.6)],('#472432' if j%2 else BUTTER),1.75)
    for j in range(2):
        x,y=414+j*24,-20-j*10
        bolt(p,x,y,7.2)
    side='M-420 -2 C-420 14 -396 60 -357 102 C-288 178 -89 186 48 186 C209 181 322 152 364 103 Q407 46 420 -3 Z'
    draw(p,side,grad(-401,25,394,20,'#242c42','#515d6e','#1e2137','#3a4050','#1b1e32','#545668','#1b1d2e'),BLACK,4)
    rnd=Random(380).uniform
    with p.clip(pc.svg(side)):
        for i in range(217):
            t=-411+i*3.8
            h=100*sqrt(max(0,1-(t/421)**2))
            x=t*.88+5
            p.l([(t,h-4),(t*.946+4,h+42,x,h+98)],rndcolor(rnd,[('#798b93',.46),(BLACK,.67),('#cecbba',.22),(BLACK,.52)]),rnd(.55,1.8))
        for i in range(22):
            arc(p,0,6+i*3.91,418-2.7*i,102,0,180,('#a39482' if not i%5 else BLACK,.31),.78)
        arc(p,0,2,413,116,0,180,BLACK,6)
        arc(p,0,2,413,116,0,180,'#9d6444',2.7)
        arc(p,0,4,412,116,20,137,('#e5a15d',.83),1)
        arc(p,-6,45,399,128,6,176,BLACK,7)
        arc(p,-6,45,399,128,24,164,'#754331',2.3)
        arc(p,-6,43,399,128,54,148,('#f7b761',.74),.8)
        draw(p,'M-396 43 L-361 59 L-325 127 L-344 108 Z M-351 65 L-339 67 L-309 136 L-312 130 Z M226 74 L276 78 L252 149 L209 166 Z',('#d5dfd5',.11))
    p.e(0,0,421,104,grad(-347,0,380,0,BLACK,'#98a0aa',LIGHT,'#c7844c','#59647d',LIGHT,'#57697c',BLACK),BLACK,3.4)
    p.e(0,0,415,99,grad(-289,-100,306,83,'#a98975',BLACK,'#2d2a35','#545869',BLACK),BLACK,1.74)
    p.e(0,5,406,91,grad(0,-88,0,97,INK,'#422132','#663432',BLACK),('#292132',.85),2)
    arc(p,0,-1,420,102,18,160,LIGHT,1.7)
    arc(p,0,1,413,98,195,322,'#ecc082',1.4)
    for x in [-353,343]:
        p.e(x,-39,10,4,'#726a68',INK,1.2)
        p.e(x,-40,7,2.6,'#a49a8b')
        p.l([(x-4,-41),(x,-43,x+4,-42)],BUTTER,1.58)
    return texture(p.done(),1.83,105)

@cache(1)
def broth():
    p=Page(820,200,2,410,100)
    oval=sk.Path().addOval(sk.Rect.MakeXYWH(-397,-77,794,165))
    p.p(oval,grad(30,-90,15,89,'#652933','#a44828','#612734','#92472c','#4b2030'),INK,2.6)
    rnd=Random(456).uniform
    with p.clip(oval):
        for i in range(4):
            arc(p,0,5,394-i*5,80-i*2,0,360,[(TAN,.8),(INK,.51),(TAN,.33),(BUTTER,.47)][i],2.65-i*.4)
        for i in range(362):
            x=rnd(-397,396);y=rnd(-79,90);r=rnd(.7,4.35)
            with p.tr(x,y,rnd(-12,12),r):
                if i%3:
                    p.e(0,0,2.08,.8,rndcolor(rnd,[('#b96639',.62),('#e69348',.77),(CAROB,.54)]))
                    p.l([(-1.4,0),(-1,-.65,-.29,-.64)],(BUTTER,.69),.32)
                else:
                    p.l([(-3,.15),(-1.36,.38,.46,0,2.2,-.05)],rndcolor(rnd,[(BUTTER,.68),('#e7833e',.72),(CAROB,.9)]),.5)
        for i in range(104):
            x=rnd(-390,390);y=rnd(-82,88)
            p.l([(x,y),(x+2,y+1,x+4,y-.5)],rndcolor(rnd,[(INK,.82),('#839047',.88),('#ffbd66',.8)]),rnd(.7,2.2))
        with p.tr(25,12,0,1,.29):p.d(0,0,245,radial(2,8,249,(INK,.89),(INK,.73),(INK,.59),(INK,0)))
        draw(p,'M-328 32 Q-299 46 -232 50 Q-266 52 -306 44 Z M341 -15 Q304 -27 281 -26 Q323 -26 341 -15 Z M-365 -16 Q-329 -33 -285 -35 Q-353 -22 -365 -16 Z M138 72 Q208 57 239 58 Q209 65 138 72 Z',('#f3b360',.84))
    return texture(p.done(),2.5,133)

@cache(49)
def panfit(r,h,depth,has_broth):
    z=iron()
    a=z.resize((round(z.width*r/420),max(4,round(z.height*(depth+h)/195))),LP)
    if has_broth:
        v=broth().resize((round(820*r/420),max(1,round(200*h/103))),LP)
        put(a,v,465*r/420-v.width/2,157*(depth+h)/195-v.height/2)
    return a,round(465*r/420),round(157*(depth+h)/195)

@cache(77)
def vapor(frame):
    p=Page(400,171,2,13,162)
    for j in range(4):
        x=j*93
        t=frame+j*16
        for i in range(7):
            points=[]
            for k in range(0,134-j*7,4):
                w=k*.126
                u=x+(i-3)*(k*.014+1.35)+7*sin(.55*j+.054*k+.17*t)+w*sin(.047*k+.14*t+j)
                points.append((u,-k))
            p.l(points,grad(0,-5,0,-128,(LIGHT,.82),('#9e827e',.36),(LIGHT,.58),(LIGHT,0)),2.64 if i%3 else 1.27)
        for k in range(5,119,5):
            w=k*.126
            u=x+8+7*sin(.55*j+.054*k+.17*t)+w*sin(.047*k+.14*t+j)
            p.l([(u,-k+2),(u+.6,-k)],('#816470',.38),1)
    return p.done()


def cook(b,f,x,y,r,h,u,v):
    t=c.tick(f,2910);depth=round((92-20*v)*u)
    z,ox,oy=panfit(r,h,depth,f>=2910)
    put(b,z,x-ox,y-oy)
    if f<2910:return
    put(b,vapor(t),x-151,y-h-162)
    p=Page(r*2+60,322,2,r+30,207)
    for i in range(38):
        a=i*2.4;xx=.8*r*cos(a);yy=h*.6*sin(a)
        beat=((t-2910+i*7)%(13+i%9))/(13+i%9)
        rr=5+beat*19
        arc(p,xx,yy,rr,4,18,169,('#e68747',.81),2)
        if i%3==0:
            xx+=31*beat*cos(a); yy-=(48+8*(i%8))*4*beat*(1-beat)
            p.d(xx,yy,3.8,radial(xx-2,yy-2,6,BUTTER,TAN,'#a74c2c'),CAROB,1.1)
            p.d(xx-1.3,yy-1.5,1.03,CREAM)
            if .35<beat<.6:flare(p,xx,yy,7,.93)
    mushrooms=[]
    for k in range(4):
        xx=r*[-.69,-.45,.67,.49][k];yy=[-21,23,16,-53][k];a=k*37+5*sin(t*.35)
        floor=yy
        if not k:
            for start,dur,height in [(2920,10,8),(2934,12,12)]:
                z=(f-start)/dur
                if 0<=z<=1:
                    if z in (0,1):p.e(xx,yy+17,41,8,None,CREAM,1.8)
                    yy-=4*z*(1-z)*height;xx+=6*sin(pi*z);a+=17*sin(2*pi*z)
            xx+=q(f,2990,3007)*108; yy+=q(f,2990,3007)*5
        with p.tr(xx+3,floor+14,0,1,.29):
            p.d(0,0,49,radial(0,0,49,(INK,.84),(INK,.68),(INK,.47),(INK,0)))
            arc(p,0,0,45,36,32,155,(BUTTER,.68),3)
        mushrooms.append((xx,yy,a,.99 if not k else .86))
    put(b,p.done(),x-r-30,y-207)
    rx=round(r*.49);ry=round(.76*h)
    xx=x+20;yy=y-33+round(2*sin(t*.4))
    fillet(b,xx,yy,rx,ry,1)
    nappe(b,xx,yy,rx,ry,v)
    for a1,b1,d1,sc in mushrooms:
        cap(b,x+a1,y+b1,sc,d1)
    p=Page(2*r+20,116,2,r+10,8)
    h=(depth+h)*.53
    arc(p,0,0,r,h,0,180,BLACK,5.3)
    arc(p,0,0,r-2,h-1,0,180,grad(-r,0,r,0,'#758597',LIGHT,'#8c858a',CREAM,'#868888',LIGHT),2.4)
    arc(p,0,-.7,r-6,h-4,0,180,'#d4a663',1.34)
    put(b,p.done(),x-r-10,y-8)

# The dessert service is the same teal and gold as the larger VI dish.
@cache(1)
def porcelain():
    p=Page(644,219,3,322,99)
    p.e(0,11,310,94,grad(-307,0,300,9,BLACK,'#4e4160',INK,'#a58f81','#332b43',BLACK),BLACK,2.7)
    p.e(0,6,309,94,grad(-340,12,302,33,'#91633b',CREAM,'#c1904d','#ffe8a0','#8b512e'),INK,1.9)
    p.e(0,0,310,90,grad(3,-88,26,81,'#ead3a9',LIGHT,'#c0bdc8',LIGHT,'#fff7e3'),INK,2.8)
    p.e(0,0,304,86,None,'#94562c',1.43)
    p.e(0,0,300,84,None,'#d6a660',1.65)
    p.e(0,0,295,82,grad(-258,0,242,11,'#224451','#529794','#214954','#326971'),INK,1.1)
    p.e(0,0,278,76,grad(-120,-76,70,76,'#fbdeb5',LIGHT,'#cfc5c3',LIGHT),'#dbab57',1.7)
    for i in range(51):
        b=i*2*pi/51
        with p.tr(286*cos(b),79*sin(b),0,1,.29):
            with p.tr(0,0,i*360/51-90):
                draw(p,'M-14 0 Q-8 0 0 -6 Q4 -2 14 0 Q6 2 0 6 Q-8 0 -14 0 Z','#f5cf83')
                p.p([(-8,0),(0,-3),(8,0),(0,3)],'#224451')
                p.d(17,0,2.3,LIGHT)
    p.e(0,2,267,72,None,'#c89f70',1.22)
    p.e(0,3,253,66,radial(-61,1,341,'#fff3cc','#f4e6c5','#fff4d8','#d6c1c2'),'#c3ad9e',1.35)
    with p.tr(-14,6,0,1,.27):
        p.d(0,0,242,radial(0,0,242,(INK,.89),(CAROB,.63),(CAROB,.47),(CAROB,.39),(CAROB,.2),(CAROB,0)))
    draw(p,'M-238 11 Q-254 -6 -198 -22 Q-131 -35 102 -47 C174 -38 207 -28 225 -12 Q250 9 207 9 Q188 6 163 29 L118 43 Q77 62 -22 51 Q-141 60 -191 38 Q-224 35 -238 11 Z',grad(-85,-17,-75,55,'#793427','#bd6531','#873324','#b06437'),CARMINE,1.2)
    draw(p,'M-220 27 Q-207 35 -184 33 L-189 36 Q-206 35 -220 27 Z M187 -17 Q215 -20 222 -9 L212 -13 L215 -10 Z M47 50 Q89 47 133 30 Q93 48 47 50 Z',('#ffda87',.88))
    rnd=Random(22).uniform
    for i in range(116):
        a=rnd(0,2*pi);r=rnd(166,246)
        x=cos(a)*r-14;y=sin(a)*r*.22+3;d=rnd(.43,2.85)
        p.e(x,y,d,d*.59,rndcolor(rnd,[CAROB,TAN,INK,('#b15d32',.85)]))
        if i%4:p.l([(x-d*.54,y-d*.4),(x+.38*d,y-d*.36)],BUTTER,.69)
    # Two spooned slices and a small rosemary spray on the exposed porcelain.
    slice_(p,203,17,-25,.69)
    slice_(p,220,10,33,.63)
    herb(p,191,-9,-11,.89)
    return texture(p.done(),1.47,902)

@cache(1)
def memory_dish():
    z=I.new('RGBA',(636,229))
    put(z,porcelain(),343-322-26,527-99-406)
    # The hot metal drawing reads as a shallower cut in this camera.
    fillet(z,321-26,489-406,225,66,3)
    nappe(z,321-26,489-406,225,66,1)
    return z

@cache(1)
def memory_mask():
    # Exact footprint of the outgoing plate and its roast. This layer restores
    # the table at the very few positions lying outside the new silhouette.
    m=I.new('L',(1280,720))
    d=ID.Draw(m)
    for y,h in ((538,94),(527,90)):
        d.ellipse((33,y-h,653,y+h),255)
    raw=I.open(PRE/'A20_R1/early/3180.png').convert('RGB').crop((666,205,1135,498))
    a=np.asarray(raw)
    v=((a[:,:,0].astype('i')>a[:,:,1].astype('i')+8)&(a[:,:,1]<150))|(a[:,:,0]<100)
    contours,_=cv.findContours(v.astype('uint8'),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    alpha=np.zeros(v.shape,'uint8')
    cv.drawContours(alpha,[max(contours,key=cv.contourArea)],-1,255,-1)
    r=I.fromarray(alpha).resize((438,151),LP)
    m.paste(255,(102,430,540,581),r)
    return m.crop((26,406,662,635)).filter(ImageFilter.MaxFilter(5))

@cache(1)
def backing():
    # Only the uncovered crescent around the silhouette ever sees this paper.
    p=I.new('RGBA',(1280,720),'#f1ebdf')
    d=ID.Draw(p)
    for x in range(116,1240,68):d.line((x,0,x-106,470),'#d6c7be',1)
    d.rectangle((0,461,1279,719),'#e8daca')
    d.line((0,460,1279,460),'#232236',4)
    for i in range(14):d.line((0,475+15*i,1279,488+15*i),'#d4c3b4',1)
    p=p.crop((26,406,662,635))
    p.putalpha(memory_mask())
    p.alpha_composite(memory_dish())
    return p

@cache(1)
def fogfield():
    # Continue the existing steam on top of the substituted roast.
    y,x=np.indices((64,544),dtype='f')
    y+=330
    return x,y,np.clip((np.sin((x+y)*1.57)+np.cos((x-y)*1.4))*.27+.54,.05,1)
def serve(f,rgb):
    z=backing().copy()
    x,y,d=fogfield()
    rise=(f-3021)*2.15
    a=np.zeros_like(x)
    for j in range(3):
        u=(394-y)/394
        phase=.041*(y+rise)+2.25*j
        center=116+128*j+u*(39*np.sin(phase*.77)+31*np.sin(phase*.41+j+2))
        width=13+(14+11*np.cos(phase*.32+j))*u
        dense=np.clip((1-u)**.76*(1+.42*np.cos(phase)),0,1)
        a+=np.exp(-((center-x)/width)**2)*dense
        a+=.61*np.exp(-((center+14-x)/7.5)**2)*dense
    a=np.clip(a*(.58+d*.62)*(130+77*q(f,3077,3100)),0,220)
    vapor=I.new('RGB',(544,64),'#fffdf3')
    alpha=z.getchannel('A')
    z.paste(vapor,(12,0),I.fromarray(np.uint8(a)))
    z.putalpha(alpha)
    local=rgb[406:635,26:662]
    # Keep the arm and dissolving cuff in front, including its original gold
    # edge and purple halftones. The sleeve always enters from the right.
    left=556-26
    arm=local[:188,left:].astype('int16')
    ink=(arm[:,:,1]<26)|(arm[:,:,2]-arm[:,:,1]>36)|(arm[:,:,0]-arm[:,:,2]>76)
    arr=np.array(z)
    # The cuff is violet-black, with a narrow gold lip. The original platter
    # is neutral blue-black. Do not copy that rim back onto the new gilt edge.
    mask=cv.dilate(ink.astype('uint8'),np.ones((4,4),np.uint8))
    mask=cv.morphologyEx(mask,cv.MORPH_CLOSE,np.ones((5,5),np.uint8))
    arr[:188,left:,3][mask!=0]=0
    if f<3027:
        # The cursor leaves the top edge of the meal on the opening exposure.
        yy,xx=np.indices((47,160))
        cx=273+147*q(f,3021,3046);cy=380-120*q(f,3021,3046)
        keep=(abs(xx+220-cx)<11)&(yy+406<cy+60)
        arr[:47,194:354,3][keep]=0
    # Re-register the optical ticks. Lyrics, keyboard and character are upstream.
    for y in range(641,548,-8):
        if 406<=y<=634:
            x2=50 if ((641-y)//8)%5==0 else 43
            arr[y-406,35-26:x2-26+1,3]=0
    composite(rgb,I.fromarray(arr),26,406)
    return rgb

# A23 holds the handed-off cap in the crosshair after the handoff.
# The earlier III source still contains a 3-frame flight from offscreen.
import inspect
sear_text=inspect.getsource(c.sear).replace('u=min(1,(f-3113)/3)','u=1')
exec(compile(sear_text,str(PRE/'76/render.py'),'exec'),c.__dict__)
c.cap=cap
c.fillet=fillet
c.cook=cook
def apply(f,rgb):
    if 3021<=f<=3112:
        return serve(f,rgb)
    if 2903<=f<=3020:
        b=c.desk.copy()
        c.instruments(b,f);c.pan(b,f);c.shell(b,f,'STEAK_LAB');c.singing(b,f)
        art=np.asarray(c.fx.clean(b))
        rgb[208:674,:]=art[208:674,:]
    elif 3113<=f<=3199:
        b=c.desk.copy();c.instruments(b,f);c.sear(b,f)
        art=np.asarray(c.fx.clean(b))
        rgb[156:499,355:1192]=art[156:499,355:1192]
    elif 3200<=f<=3218:
        seam.apply(f,rgb)
    return rgb

