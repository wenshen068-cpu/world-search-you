"""Prepare supersampled overlays. Reads the VI engraving library only at bake time."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
DEST=Path(__file__).resolve().parent
sys.path.insert(0,str(DEST.parents[1]/'WSY_VI_OldSelf_Join_R3_1'/'src'))
import old_self as plate
import press
from press import *

FOLD=DEST/'plates'
FOLD.mkdir(exist_ok=True)

def save(z,f):
    v=cv.cvtColor(z,cv.COLOR_RGBA2BGRA if z.shape[2]==4 else cv.COLOR_RGB2BGR)
    cv.imencode('.png',v,[cv.IMWRITE_PNG_COMPRESSION,3])[1].tofile(FOLD/f'{f}.png')

def lockup(f):
    # Two halves of the astrolabe share one pin. The dark blue cartouche
    # opens with the three syllables, then shrinks to the running subtitle.
    start=seq(f,6098,.66,6101,.79,6105,.88,6111,1,6120,1,6125,.455)
    group=[('MY',6098,128),('OLD',6104,184),('SELF',6111,228)]
    gap=38
    def platewidth(n):
        return (sum(w for _,_,w in group[:n])+gap*(n-1))/2
    half=seq(f,6098,platewidth(1),6102,platewidth(1),6104,platewidth(2),6109,platewidth(2),6111,platewidth(3))
    with tr(640,seq(f,6098,647,6101,642,6111,647,6120,647,6124,640),0,start):
        w=half+76; h=49
        p=[(-w+21,-h),(w-21,-h),(w,0),(w-21,h),(-w+21,h),(-w,0)]
        with tr(3,6):poly(p,a(N,.44))
        with tr(0,3):poly(p,plate.foil(-w,0,w,0),N,4)
        poly(p,N,N,4)
        poly([(-w+24,-h+4),(w-24,-h+4),(w-6,0),(w-24,h-4),(-w+24,h-4),(-w+6,0)],grad(0,-h,0,h,'#373053',N,'#201f3b'),plate.foil(-w,0,w,0),2.4)
        for side in [-1,1]:
            x=(half+39)*side
            dot(x,0,19,N,plate.BRASS,1)
            dot(x,0,16,None,plate.STEEL,1)
            plate.gem(x,0,25,0,H if side==-1 else G)
            for j in range(5):
                for k in (-1,1):
                    a0=(half+13+j*2.8)*side
                    line(a0,29*k,a0+4*side,36*k,plate.BRASS,1.3)
        active=max(i for i,(_,cue,_) in enumerate(group) if cue<=f)
        x=-half
        for i,(wording,cue,wd) in enumerate(group):
            if i>active:break
            u=q(f,cue-1,cue+2)
            with tr(x+wd/2,-1+6*(1-u),0,.89+.11*u,.84+.16*u):
                p=ink(wording,0,0,wd,61,'g',10)
                with tr(0,3):path(p,plate.PLUM if i<active else '#9d5323',K,2)
                path(p,grad(0,-31,0,31,*(['#fffdf1',W,'#d9cdea'] if i<active else ['#fff6ce',L,G])),None)
                path(p,None,plate.PALE,.55)
            x+=wd+gap

def old(f):
    plate.background(f)
    plate.drawer(f)
    if f<=6110:plate.lead(f)
    else:
        scale=seq(f,6111,.866,6120,.866,6125,1)
        with tr(640,seq(f,6111,523,6120,523,6124,529),0,scale):
            with tr(-640,-529):plate.code(f)
        plate.clamp(f)
    lockup(f)

def vi():
    for f in range(6098,6124):
        z=render(old,f,3)
        save(z[446:] if f>=6111 else z[590:],f)

# Four runs of sixteen cells on the original SHARD passes. The pins begin
# as the literal debris of PIECES. Rows index the tiles in each column.
DYES=('#bda2f3','#ffcf75','#8cdfce','#f7ac97')
DARK_DYES=('#672f92','#a05a1e','#24675f','#9b423a')
RUN=(6751,6773,6795,6818)
def header(f):
    if f<=6860:
        take=q(f,6746,6752)
        release=q(f,6853,6860)
        # A miniature of the picture field, with its own registration marks.
        if take>0:
            shade=a('#acb5d4',.62*take*(1-release))
            for sx in (-1,1):
                for sy in (-1,1):
                    xx=440+sx*68;yy=25+sy*22
                    ln([(xx-sx*8,yy),(xx,yy),(xx,yy-sy*6)],shade,1)
            ln([(514,25),(526,25),(534,17),(553,17)],shade,1.1)
            ln([(717,17),(740,17),(748,25),(766,25)],shade,1.1)
            for x in (553,717):box(x-2,15,4,4,shade)
        for i in range(8):
            for j in range(8):
                g=(i//4)+2*(j//4)
                entry=6675+((j*7+i*11)%9)
                if f<entry:continue
                t=q(f,entry,entry+8)
                u=q(f,6734+(i+j)*.81,6746+(i+j)*.46)
                # Dots come out of the clipped holes in the original letters.
                x=mix(580+((i*17+j*23)%121),i*160+24+j*16,t)
                y=mix(43,48,t)
                x=mix(x,440+(i-3.5)*15+(-4 if i<4 else 4),q(u,0,.72))
                y=mix(y,25+(j-3.5)*4.65+(-1 if j<4 else 1),q(u,.69,1))
                fill=q(f,RUN[g]+(j%4)*2+(i%4),RUN[g]+(j%4)*2+(i%4)+3)
                glow=.51+.29*(1-u)+.2*sin(t*pi)
                col=DYES[g] if fill else '#aba5c9'
                if f>=6853:
                    x=mix(x,569+((i*17+j*23)%145),q(release,.4,1))
                    y=mix(y,45,q(release,0,.51))
                w=(3+u*7+2.8*fill+4*sin(pi*t))*(1-.7*release)
                box(x-w/2,y-1.45,w,2.9,a(col,(glow+.43*fill)*(1-release)))
        if 6748<=f<=6856:
            # Short pulses travel from the map to one matching character.
            for g,s in enumerate(RUN):
                t=q(f,s+2,s+11)
                if not 0<t<1:continue
                end=793+42*g
                x=mix(510,end,t)
                lo=max(510,x-68)
                line(lo,48,x,48,grad(lo-.1,48,x,48,a(DYES[g],0),DYES[g]),1.6)
                box(x-2,46,4,4,W)
    if 6749<=f<=6876:
        for g,c in enumerate('LOVE'):
            s=RUN[g]
            t=q(f,6748+g,6753+g)
            if not t:continue
            u=q(f,s+5,s+11)
            v=q(f,6854+g*.68,6860+g*.68)
            x=793+42*g
            r=1-v
            if r>.01:
                with tr(x,24,0,t*r):
                    # The upper and lower registers latch at different times.
                    col=DYES[g];shade='#776e9a'
                    box(-17,-20,34,40,'#252541',a(shade,.8),1.1,3)
                    for k in (-1,1):
                        line(-10,16*k,10,16*k,a(col,.48),1.25)
                    for k in range(4):
                        box(-11+6*k,-1,4,2,a(col,.55))
                    if u:
                        with tr():
                            clip(-20,21-43*u,40,44)
                            box(-17,-20,34,40,grad(0,-20,0,20,col,W,col),N,1.7,3)
                            box(-15.5,-18.5,31,37,None,N,.9,2)
                            word(c,0,0,19 if c!='L' else 17,27,N,'i')
                            line(-14,0,-11,0,N,1)
                            line(11,0,14,0,N,1)
            # From right to left, LOVE returns as E V O L. Every pin lands
            # at the top of one *existing* letter in the original EVOLVED.
            t=q(f,6858+g*.74,6868+g*1.3)
            if v>0:
                def point(z):
                    lateral=q(z,.14,1)
                    xx=mix(x,(641,595,545,500)[g],lateral)
                    yy=mix(24,6+g*2.7,q(z,0,.23))+q(z,.79,1)*(8-2.7*g)
                    return xx,yy
                xx,yy=point(t)
                op=v*(1-q(f,6872,6876))
                for j in range(12):
                    x0,y0=point(max(0,t-.014*j))
                    x1,y1=point(max(0,t-.014*(j+1)))
                    line(x0,y0,x1,y1,a(DYES[g],op*(1-j/12)),1.8)
                with tr(xx,yy,45+90*t,op):
                    box(-3.65,-3.65,7.3,7.3,DYES[g],N,.85)
                    box(-1.3,-1.3,2.6,2.6,W)
    # Let the original face and transition read. Re-ink the four letters,
    # one at a time, on "evolved", holding on the full seven-letter word.
    if 6877<=f<=6945:
        phrase=ink('EVOLVED',640,52,330,58,'i',space=12)
        for g,(l,r) in enumerate(((621,661),(567,621),(513,567),(473,513))):
            p=q(f,6876,6880)*(1-q(f,6892,6900))
            beat=6910+g*2
            t=q(f,beat,beat+5)*(1-q(f,6934,6945))
            if p+t>0:
                with tr():
                    clip(l,16,r-l,74)
                    path(phrase,a(DARK_DYES[g],.88*p+.79*t))
                    if t:
                        y=mix(85,17,q(f,beat,beat+8))
                        clip(l,y-4,r-l,7)
                        path(phrase,a('#dea456',.7*t))
        t=q(f,6919,6925)*(1-q(f,6934,6945))
        if t:
            with tr():
                clip(661,17,160,72)
                path(phrase,a('#361944',.79*t))

def overlay(f,height,draw,y0=0):
    scale=3
    surf=sk.Surface(1280*scale,height*scale)
    press.b=surf.getCanvas()
    press.b.clear(0)
    press.b.scale(scale,scale)
    press.b.translate(0,-y0)
    draw(f)
    assert press.b.getSaveCount()==1
    ar=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    ar=cv.resize(ar,(1280,height),interpolation=cv.INTER_AREA)
    save(ar,f)

def vii():
    for f in range(6676,6946):overlay(f,90,header)

def handles(f):
    # The four tumblers sit on the actual rotating grip. Color remains in
    # CASTOR. POLLUX shows an outline, then winds back to an empty socket.
    z=seq(f,6334,1,6368,1.61)
    x=seq(f,6334,640,6363,410)
    y=seq(f,6334,360,6365,395)
    with tr(640,360,0,z),tr(-x,-y):
        for side,x in enumerate((333,934)):
            for j,ch in enumerate('LOVE'):
                t=q(f,6310+j,6314+j)-q(f,6331+j,6336+j)
                if not t:continue
                with tr(x+(j-1.5)*32,106):
                    clip(-16,-13,32,26)
                    # Cylindrical brass end stops and a short silk highlight.
                    with tr(0,(1-t)*25,0,1,.61+.39*t):
                        col=DYES[j] if not side else '#daa172'
                        box(-15.6,-13,31.2,26,N,N,1,1)
                        box(-14.5,-12,29,24,grad(0,-12,0,12,*([col,W,col,DARK_DYES[j]] if not side else ['#a66936','#492c39',N,'#8a4e39'])),N,1,2)
                        word(ch,0,-.5,12.5 if ch!='L' else 10.5,17,N if not side else None,'i',None if not side else L,1)
                        line(-11,-10,11,-10,a(W,.63),.9)
                        for k in (-1,1):line(k*13,-5,k*13,5,N,.95)

def buckets(f):
    if 6461<=f<=6489:
        # Track the original camera rather than approximating the ellipse
        # in screen space. The lower star remains unobstructed.
        z=seq(f,6461,1.48,6474,1.48,6499,1)
        cx=seq(f,6473,841,6499,640)
        cy=seq(f,6473,379,6499,360)
        top=q(f,6474,6499)
        look=1-q(f,6474,6496)
        b=545-183*top-55*look
        h=46+150*top+54*look
        with tr(640,360,0,z),tr(-cx,-cy),tr(934-10*top,b,0,(1-top*.09)**2,1):
            t=q(f,6460,6466)*(1-q(f,6483,6489))
            for j,ch in enumerate('EMPTY'):
                deg=(2-j)*14
                p=q(f,6460+j*.72,6463+j*.72)*(1-q(f,6483,6489))
                if not p:continue
                x,y=pol(0,0,128,90+deg)
                angle=degrees(atan(h/200*tan(radians(deg))))
                with tr(x,y*h/200,angle,1,.84+.16*p):
                    glyph=ink(ch,0,0,17 if ch!='M' else 21,17,'g')
                    with tr(.65,1.3):path(glyph,a('#774226',p))
                    path(glyph,a(L,p))
            for k in (-1,1):
                for i in range(4):
                    x,y=pol(0,0,128,90+(39+i*5)*k)
                    with tr(x,y*h/200,45):
                        box(-2,-2,4,4,a(L,t*(1-.2*i)))
    # After the overhead cut, the same type is engraved just outside both
    # rims, clear of the moving hand, the spoon, the portrait and time code.
    if f>=6496:
        for side in (0,1):
            if not side and f<6513:continue
            cx,cy=(924,362) if side else (388,346)
            color='#81441f' if side else '#423260'
            rad=238 if side else 236
            spacing=7.5
            label='EMPTY' if side else 'FILLED UP'
            t=q(f,6495,6502) if side else q(f,6512,6518)
            end=1-q(f,6533,6539)
            for j,ch in enumerate(label):
                if ch==' ':continue
                p=q(f,6495+j*.7,6499+j*.7) if side else (q(f,6512+j*.58,6515+j*.58) if j<6 else q(f,6520+(j-7),6523+(j-7)))
                if not p:continue
                d=(.5*(len(label)-1)-j)*spacing
                x,y=pol(cx,cy,rad+6*(1-p),90+d)
                with tr(x,y,d):
                    wid=10 if ch=='I' else 24 if ch=='M' else 20
                    glyph=ink(ch,0,0,wid,20,'g')
                    with tr(.5,1.4):path(glyph,a('#fff8ec',p*end))
                    path(glyph,a(color,p*end))
            for k in (-1,1):
                d=(len(label)/2+.4)*spacing
                x,y=pol(cx,cy,rad,90+k*d)
                with tr(x,y,45):
                    box(-2.7,-2.7,5.4,5.4,a(color,t*end))
                arc(cx,cy,rad,90+k*(d+2),k*8,a(color,t*end*.7),1.3)

def castor():
    for f in range(6311,6339):overlay(f,146,handles)
    for f in (*range(6461,6489),*range(6496,6539)):overlay(f,220,buckets,424)

if __name__=='__main__':
    vi()
    castor()
    vii()

