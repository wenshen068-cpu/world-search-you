"""Blueprint furniture on the existing II shot.
Material geometry follows the 74 table's original stop-motion exposure.
The contact point, original star, calibration grid, waveform, film screen
and lyrical rail remain in the plate. The tabletop and the feet have
different coordinate systems by design.
"""
from functools import lru_cache
from math import cos, sin, tan, pi, radians
from random import Random

import numpy as np
import cv2 as cv
from pen import Page, grad, radial, q, seq, sk

RANGES=[(1231,1323),(1405,1633)]
Y0,Y1=246,584

# Cold silver, tracer blue, violet oxide. The strong amber of the later
# trestle appears here only as a fine registration line.
N='#131a30'
K='#212441'
D='#3b315a'
A='#8a99c5'
S='#c1cfe8'
W='#fff1d6'
C='#a1e1eb'
V='#b687f3'
O='#dcb583'
B='#45577c'


def nickel(x,y,u,v):
    return grad(x,y,u,v,'#434669','#a2a7c3','#ede8de','#a8b3ca','#5c6582','#d6cccd')


def stud(p,x,y,r,rot=0):
    with p.tr(x,y,rot,r/6):
        p.d(.3,1,7,N)
        p.d(0,0,6.4,nickel(-4.5,-5,4,5),K,.85)
        p.d(-.35,-.32,4.7,grad(-3,-4,2,5,W,S,B),N,.63)
        p.l([(-3,-1.25),(2.8,2)],W,1.35)
        p.l([(-3,-1.8),(3.2,1.47)],N,1.33)


def leg(p,x,y,h,rear,stub,grow):
    # The fixed contact plane and the top plane are not parallel.
    # The recessed face, shaded rebate and gauge all taper with the shaft.
    bottom=y+h
    hi,lo=(A,'#273451') if rear else (W,'#523863')
    edge='#6879a2' if rear else '#ead8b7'
    with p.tr(x,y):
        end=h-(32 if stub else 12)
        side=1 if rear else -1
        body=[(-20.6,.25),(19.7,.25),(13.8,h),(-14.8,h)]
        with p.clip([(-20.6,.25),(19.7,.25),(14.6,h-31),(-15.6,h-31)] if stub and grow>.75 else body):
            if rear:
                p.p(body,grad(-20,12,17,10,'#25344f','#47547e','#2b334e','#202942'))
            else:
                p.p(body,grad(-20,10,17,12,'#6c6387','#c5ad9a','#eed8b9','#a78b9e','#6c5a8b','#463861'))
            # Struck chamfer. A thin edge catches the key light from left.
            p.p([(-20,0),(-13.7,0),(-10,h),(-15,h)],grad(-19,0,-12,0,edge,hi))
            p.p([(15,0),(20,0),(14,h),(10,h)],grad(11,0,19,0,lo,N))
            p.l([(-13,0),(-10,h)],N,.82)
            p.l([(-10,0),(-7,h)],(hi,.9),1.1)
            p.l([(15,0),(10,h)],(hi,.78),.86)
            # Lengthwise grain, optically quiet on the shaded pair of legs.
            rng=Random(x)
            for j in range(7):
                u=-10+2.26*j
                v=.55*u
                d=2.1*sin(j*.94+x)
                p.l([(u,4),(u+d,h*.28,v-.7*d,h*.62,v,h-11)],(N,.25) if j%3 else (hi,.45),.59+rng.random()*.33)
            if not rear:
                for j in range(3):
                    with p.tr(-4.3,h*.64,-.71):
                        p.e(0,0,1.6+j*1.49,10+j*5.5,None,(K,.43),.55)
            # Leave the scale-like grooves visible. The rear face is darker
            # so the near and far planes remain readily distinguishable.
            p.p([(2,35),(13.5,34),(8.8,h-3),(.8,h-3)],(N,.34 if rear else .42))
            for j,yy in enumerate(range(48,int(end)-4,7)):
                x2=12.2-4.9*yy/h
                x1=2.1 if j%4!=0 else -.2
                p.l([(x1,yy),(x2,yy-3.5)],(S,.7 if rear else .88),.85)
                p.l([(x1,yy+.9),(x2,yy-2.6)],N,.89)
            p.r(-24,26,50,38,grad(0,26,0,63,(N,.86),(K,.03)))
            if end>79:
                p.r(-21,32,42,21,nickel(-21,32,20,40) if not rear else B,N,1.1)
                p.r(-19,35,38,15,grad(-18,0,18,0,B,D,B) if not rear else '#253857')
                p.l([(-19,51),(19,51)],hi,.87)
                for u in (-11.5,11.5):stud(p,u,42,3.65,15)
                p.l([(-4,45),(0,38),(4,45)],(hi,.85),1)
            # Fine parallel hatching recedes into the shoe.
            p.r(-21,end-11,42,10,grad(0,end-11,0,end,(K,.02),(N,.49)))
        limit=h-31 if stub and grow>.75 else h-1
        p.l([(-20.6,1),(-14.8,limit)],edge,1.35)
        p.l([(19.7,1),(13.8,limit)],hi,1.45 if not rear else .85)
        if stub and grow>.75:
            # The pink four-point star belongs to A23. Engrave a narrow rim
            # around it without drawing on its face or its lower contact.
            p.r(-18.4,h-33,36.8,4.5,nickel(-17,0,17,0),N,.95,1)
            p.r(-18,h-29,3,20,grad(0,h-29,0,h-9,A,V,B),N,.57)
            p.r(14.6,h-29,3,20,grad(0,h-29,0,h-9,A,V,B),N,.57)
            p.d(-1.35,h-18,11.77,None,K,1.8)
            p.d(-1.35,h-18,11.7,None,(O,.92),.85)
            for s in (-1,1):
                for j in (-8,8):p.d(13*s,h-18+j,1,W,N,.4)
        else:
            p.r(-17.4,h-15,34.9,14,(N,.89),hi,1,1)
            p.r(-16.8,h-15,33.8,4,nickel(-17,0,17,0),N,.74,.65)
            p.r(-15,h-5,30,3,grad(-15,0,15,0,B,hi,B))
            for j in range(5):p.l([(-9+4.5*j,h-10),(-10+4.5*j,h-7)],(hi,.82),.9)
            p.l([(-16,h-.4),(15,h-.4)],hi,.9)


def brace(p,x,y,slope,grow):
    # A triangular gusset links the front leg to the underside, with its
    # void cut in the direction of the receding pair of legs.
    with p.tr(x,y,slope,1,grow):
        p.p([(16,30),(64,30),(24,69),(17,70)],grad(15,32,51,66,'#5f5789',N,'#607c9d'),A,.98)
        p.p([(20,31),(61,31),(23,65)],(N,.79),S,.85)
        p.p([(27,38),(46,38),(27,55)],'#283459',B,.8)
        p.l([(24,61),(55,33)],C,1.15)
        for u,v in ((25,38),(44,38),(25,53)):p.d(u,v,1.58,O,N,.69)
        p.l([(19,65),(18,31)],W,1.15)
        p.p([(9,33),(-44,33),(-24,53),(-19,54)],'#2b395b',A,.85)
        p.l([(-39,34),(-23,50)],S,1)


def edgeblock(p,x,flip):
    # Twin clamp plates, based on the R1 two-screw layout.
    with p.tr(x,0,0,flip,1):
        p.p([(-29,1),(29,1),(29,30),(25,34),(-25,34),(-29,30)],nickel(-29,2,29,23),N,1.48)
        p.r(-27,4,54,25,grad(-21,5,22,28,'#8186aa','#d3d4db','#a0acc2','#606d91'),K,1.1,2)
        p.r(-26,5,52,23,None,(W,.79),.8,1.3)
        p.r(-6,6,12,20,grad(-5,6,5,23,N,B,N),N,1,1)
        for k in range(5):
            p.l([(-3,9+3*k),(3,9+3*k)],S if k%2 else O,.94)
        for s in (-1,1):
            stud(p,16*s,16,5.4,12*s)
            p.l([(7*s,7),(19*s,7)],(W,.65),.9)
        p.l([(-27,2),(27,2)],W,1.35)
        p.l([(-26,31),(26,31)],A,.82)


def tabletop(p,a,grow,y,screen):
    left,right=-260+203*grow,1020-240*grow
    width=right-left
    with p.tr(260,y,a,1,grow):
        # Local u/v on the original axonometric plane. Preserve the moving
        # line-screen and the changing graphic on the front apron.
        with p.tr(left,0):
            p.c.skew(-78/53,0)
            with p.clip([(0,0),(width,0),(width,-53),(0,-53)]):
                p.r(0,-53,width,53,grad(0,-54,0,0,(N,.44),(A,.055),(N,.04),(K,.25)))
                # Two polished rails and their flush end keys.
                for yy in (-49,-4):
                    p.l([(5,yy),(width-4,yy)],(N,.96),2.7)
                    p.l([(5,yy-.4),(width-4,yy-.4)],(S,.92),.98)
                for xx in [7,12,width-12,width-7]:
                    p.l([(xx,-51),(xx,-1)],N,1.85)
                    p.l([(xx+.8,-50),(xx+.8,-2)],(S,.83),.79)
                for u in (21,width-21):
                    for v in (-43,-10):
                        p.d(u,v,3.6,N,S,.67)
                        p.d(u,v,1.7,A)
                for u in (57,width-70):
                    for j in range(-2,3):
                        p.l([(u+j*9,-47),(u+j*9,-41+(j==0)*3)],(C,.69),1)
                # Lamination lines turn around shallow eyes in the wood.
                # On the balance shot the interferogram remains dominant.
                for i in range(9):
                    yy=-8-i*4.5
                    d=2.55*sin(i*.33)
                    pt=[(28,yy),(85,yy,113,yy+d,185,yy),(271,yy-d*2,315,yy+d,396,yy),(548,yy+1,570,yy-d*.7,655,yy+d*.54),(680,yy+1,width-90,yy,width-23,yy)]
                    p.l(pt,(S if i%3 else C,.11 if screen else .27),.72)
                for x0,v in [(105,-22),(width-148,-29)]:
                    for j in range(5):
                        p.e(x0,v,11+11*j,1.9+1.48*j,None,(C,.17 if screen else .4),.74)
                for i in range(28):
                    u=32+i*28.5
                    if u+14<width:p.l([(u,-6.3),(u+12,-6.3)],(O,.8),.71)
        # End grain in true section, wrapped around a side rebate.
        with p.tr(right,0):
            p.c.skew(0,-53/78)
            p.r(0,0,78,32,grad(0,1,77,32,'#353858','#304368','#596084','#413c69'),N,1.85)
            with p.clip([(1,2),(76,2),(76,30),(1,30)]):
                for j in range(14):
                    p.e(49,47,8+6.6*j,8+3.6*j,None,(A,.82),.83)
                for u in (7,65):
                    p.r(u,0,7,32,nickel(u,1,u+7,1),N,.8)
                    for v in (7,23):p.d(u+3.5,v,1.5,N)
                for yy in (3,27):
                    p.r(0,yy,78,2.6,grad(0,0,78,0,S,A,S),N,.7)
            p.r(0,0,78,32,None,W,1.36)
        # The front bevel sits outside the lyric and its contact wires.
        p.r(left,0,width,4.3,grad(0,0,0,4,W,S,B),N,.78)
        p.r(left,27.1,width,4.9,grad(0,27,0,32,B,N,A),N,.83)
        p.l([(left,31),(right,31)],(W,.92),1.19)
        p.l([(left,1),(right,1)],W,1.15)
        for x,sgn in [(left,1),(right,-1)]:
            with p.tr(x,0,0,sgn,1):
                p.r(0,0,14,32,nickel(0,0,12,32),N,1,1)
                p.r(2,3,10,26,D,N,.79,1)
                for y0 in (6,14,22):p.r(0,y0,8.6,4,nickel(0,y0,9,y0+1),K,.78)
                p.l([(12,2),(12,29)],W,.89)
        edgeblock(p,0,1)
        edgeblock(p,710,-1)

@lru_cache(18)
def plate(a,grow,screen):
    p=Page(1280,Y1-Y0,k=3,dy=-Y0)
    y=480-162*grow
    dy=710*tan(radians(a))
    sa=sin(radians(a));ca=cos(radians(a))
    # Restrict the new joinery to the underside of the original top.
    left0,right0=-260+203*grow,1020-240*grow
    front=32*grow
    def pt(u,v):return (260+u*ca-v*sa,y+v*ca+u*sa)
    mask=[pt(left0,front),pt(right0,front),pt(right0+78,-21*grow),(1216,680),(38,680)]
    with p.clip(mask):
        for x,top,h in ((338,y-51*grow,260*grow),(1048,y+dy-51*grow,204*grow)):
            leg(p,x,top,h,True,False,grow)
        for x,top,h in ((260,y,259*grow),(970,y+dy,191*grow)):
            brace(p,x,top,a,grow)
            leg(p,x,top,h,False,x==970,grow)
    tabletop(p,a,grow,y,screen)
    z=p.surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    return cv.resize(z,(1280,Y1-Y0),interpolation=cv.INTER_AREA)


def pose(f):
    if f<=1323:
        a=seq(f,1237,0,1240,5.05,1242,4.1,1244,4.65,1246,4.5)
        return a,q(f,1227,1238),False,q(f,1230,1237)
    if f<=1430:return 4.5,1,False,q(f,1403,1424)
    t=1431+((f-1431)*2//5)*2.5
    if f<1475:a=2.25*(1+cos((t-1431)*pi*6/44))
    elif f<1495:a=4.5-3.95*q(t,1475,1494)
    else:a=4.5*q(f,1583,1589)
    return a,1,1432<=f<=1528,1


def protect(f,z):
    # Carriage, cursor, measuring tools and marble are in front of this pass.
    def rect(x,y,w,h):
        z[max(0,round(y-Y0)):max(0,round(y+h-Y0)),max(0,round(x)):max(0,round(x+w))]=0
    def mask(x,y,a,s,pts,edge=0):
        t=radians(a);ca=s*cos(t);sa=s*sin(t)
        path=np.int32(np.rint([(x+u*ca-v*sa,y-Y0+v*ca+u*sa) for u,v in pts]))
        cv.fillPoly(z,[path],(0,0,0,0))
        if edge:cv.polylines(z,[path],True,(0,0,0,0),edge)
    def cursor(x,y,a,s=1):
        shape=[(0,0),(4,46),(15,35),(26,57),(38,51),(27,30),(44,28)]
        mask(x,y,a,s,shape,round(6*s))
        ca=cos(radians(a))*s;sa=sin(radians(a))*s
        mask(x+4*ca-5*sa,y+4*sa+5*ca,a,s,shape,round(6*s))
    if f<1323:
        # The word TABLE is itself a metal tag, hinged over the lower
        # apron edge. Reserve its whole face before drawing the bevel.
        a,grow,_,_=pose(f)
        x=683+37*q(f,1237,1241)
        y=480-162*grow+43+130*tan(radians(a))
        mask(x,y,a,1,[(-1,-1),(167,-1),(167,48),(-1,48)])
        rect(382,y-1,296,50)
    if 1247<=f<=1323:
        t=1247+((f-1247)*2//5)*2.5
        k=q(t,1252,1285);j=q(t,1285,1322)
        for x,u,v in [(223,310-103*k-61*j,316),(959,372-(372-(310-103*k-112*j))*q(f,1246,1253),372)]:
            if v-u<10:continue
            rect(x-1,u-1,51,v-u+3)
            rect(x-12,u-6,73,16)
        cursor(1163-137*q(f,1247,1265),384-274*q(f,1265,1323),seq(f,1247,-36,1267,11,1323,27))
    if 1404<=f<=1430:
        shut=q(f,1403,1424)
        y=110+447*q(f,1403,1430)
        cursor(974+8*shut,y-36*sin(pi*(f-1403)/27)+202*(1-q(f,1403,1430)),17-82*shut)
    if 1431<=f<1485:
        r=q(f,1475,1494)
        cursor(982+165*q(f,1431,1457)-179*r,557-22*sin(pi*r)-48*r,-59+59*r,1.19)
    if 1530<=f<=1590:
        push=q(f,1530,1556);pull=np.clip((f-1578)/12,0.,1.)
        x=-60+1030*push+434*pull
        if f<1565:
            xx=-60+1030*push-1100*q(f,1556,1564)
            rect(xx-676,522,633,42)
            rect(xx-66,462,28,113)
        y=543-345*pull+358*pull*pull
        mask(x,y,225*pull,1,[(-41,-35),(41,-35),(41,35),(-41,35)])
        if 1565<=f<=1572:
            cv.circle(z,(970,543-Y0),52,(0,0,0,0),2)
            cv.circle(z,(970,543-Y0),57,(0,0,0,0),2)
            rect(968,480,4,125)
        if 1555<=f<1579:
            leave=q(f,1553,1562);bite=q(f,1573,1578)
            cursor(1012+106*leave-108*bite,509-91*leave+125*bite,seq(f,1553,0,1562,-110,1572,-110,1578,-107),1.22)
        elif 1579<=f<1584:
            cursor(x+40*cos(225*pull*pi/180),y+40*sin(225*pull*pi/180),253+225*pull,1.15)
        if 1578<f<1590:
            for i in range(-3,4):
                cv.line(z,(round(x-150-7*i),round(y+10*i-Y0)),(round(x-47),round(y+9*i-Y0)),(0,0,0,0),3)
    if f>=1609:
        x=239+1080*((f-1609)/24)**2
        m=tan(pi/40)
        cv.circle(z,(round(x),round(318+(x-260)*m-24-Y0)),26,(0,0,0,0),-1)
        cv.line(z,(0,round(318-260*m-Y0)),(1279,round(318+1019*m-Y0)),(0,0,0,0),2)


def apply(f,rgb):
    if not (1231<=f<=1323 or 1405<=f<=1633):return rgb
    a,grow,screen,fade=pose(f)
    z=plate(round(a,7),round(grow,7),screen).copy()
    protect(f,z)
    if 1589<=f<=1591:
        z=np.roll(z,(2,-2,1)[f-1589],axis=0)
    if fade<1:
        z=cv.convertScaleAbs(z,alpha=fade)
    v=rgb[Y0:Y1]
    alpha=z[:,:,3]
    alpha3=cv.cvtColor(255-alpha,cv.COLOR_GRAY2RGB)
    back=cv.multiply(v,alpha3,scale=1/255)
    cv.add(back,cv.cvtColor(z,cv.COLOR_RGBA2RGB),dst=v)
    return rgb

