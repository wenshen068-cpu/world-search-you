"""Optical watch trim and the folding shutter's exposed drive on the R1 plate.
The clock's original hands, numerals and movement are preserved. No changes
are made to the shortcut device, the hinged letters, or the transfer pin.
"""
from functools import lru_cache
from math import sin, cos, pi, radians, atan2, degrees, hypot
import numpy as np
import cv2 as cv
from pen import Page, grad, radial, q, seq, sk

RANGES=[(4972,5095),(5314,5374)]
N='#161c33'
K='#29233b'
A='#788dad'
C='#99d3d2'
S='#b6c9d8'
W='#fff3d5'
L='#f8d28a'
R='#8d5232'
V='#65375e'


def brass(x,y,u,v):
    return grad(x,y,u,v,'#985729','#dda552','#ffe9a0','#ffe8bc','#cf8843','#9a542e','#ffe49e','#bb824a')


def steel(x,y,u,v):
    return grad(x,y,u,v,'#354769','#778faa','#eef5f1','#bed6e1','#7c8faa','#435476','#c4d7df')


def pin(p,x,y,r,rot=0):
    with p.tr(x,y,rot,r/10):
        p.d(1,1.4,10,N)
        p.d(0,0,10,steel(-9,-10,9,10),N,1.24)
        p.d(-.4,-.5,7.75,grad(-4,-9,6,8,W,S,A),N,.84)
        p.l([(-5,3.6),(5,-2.4)],W,1.9)
        p.l([(-5,2.8),(5,-3.5)],N,2.24)


def raster(p):
    z=p.surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    return cv.resize(z,(p.w,p.h),interpolation=cv.INTER_AREA)


def over(rgb,z):
    u=cv.multiply(rgb,cv.cvtColor(255-z[:,:,3],cv.COLOR_GRAY2RGB),scale=1/255)
    cv.add(u,cv.cvtColor(z,cv.COLOR_RGBA2RGB),dst=rgb)


def watch_x(f):
    if f<5058:
        x=seq(f,4972,1206,4983,812,4997,693,5006,748,5018,397,5025,278,5032,373,5040,244,5046,311,5057,166)
    else:
        x=seq(f,5058,166,5065,139,5070,155,5082,80,5086,94,5099,43)
    return x-202


@lru_cache(5)
def pocket(t):
    p=Page(336,374,k=3,dx=168,dy=202)
    with p.tr(0,0,t*.14,1.39):
        # Rounded bow and knurled winding stem. The old pivot remains
        # concentric with the engraved boss on the case.
        p.d(0,-119,15,None,N,6.78)
        p.d(0,-119,15,None,brass(-8,-131,11,-110),4.65)
        p.d(0,-119,16.5,None,(W,.78),.61)
        p.r(-13,-117,26,14,brass(-13,-116,13,-113),N,1.2,2)
        for x in range(-10,12,3):p.l([(x,-114.7),(x,-105)],(N,.72),.85)
        p.r(-14,-107,28,4.6,brass(-14,-107,14,-105),N,.81,1)
        p.r(-12,-115.5,24,1,(W,.9))
        for r,c,w in [(104,N,1.6),(102,brass(-91,-62,99,68),3),(99,N,1.23),(96.6,brass(-75,79,68,-97),3.68),(94.2,R,1),(90.7,L,1.49),(89,N,1.15)]:
            p.d(0,0,r,None,c,w)
        for j in range(144):
            with p.tr(0,0,j*2.5):
                p.l([(95,-.6),(98,.6)],(N,.63),.74)
                p.l([(95,-.1),(98,1.1)],(W,.74),.54)
                if j%12==0:
                    p.d(97,0,2.32,brass(95,-2,98,3),N,.78)
                    p.d(97,0,.81,K)
                if j%12==6:
                    p.d(97,0,1.4,(N,.78))
        # Shallow guilloche rosette, cut below the old hands. The dark
        # hand mask in apply_watch protects the hour and minute indication.
        for s in range(4):
            points=[]
            for j in range(481):
                u=2*pi*j/480
                r=32.7+6.85*cos(24*u+pi*s/6)
                points.append((r*cos(u),r*sin(u)))
            p.l(points,('#995933',.19),.54)
        for r in (40,41.7,45.1,68.3,69.6):
            p.d(0,0,r,None,(R,.5 if r!=45.1 else .33),.47)
        for j in range(60):
            with p.tr(0,0,j*6):
                p.l([(40,0),(42.3,0)],(R,.64),.5)
                if j%5==0:
                    p.p([(68.2,0),(71.8,-1.8),(74.9,0),(71.8,1.8)],'#ad6f39',K,.48)
        # A tiny jewelled balance inside the original seconds register.
        with p.tr(0,21,0):
            p.d(0,0,15.7,radial(-4,-8,21,'#654565','#372444',N),R,1.15)
            p.d(0,0,13.2,None,brass(-14,-14,13,13),1.04)
            with p.tr(0,0,t*7):
                for j in range(6):
                    with p.tr(0,0,j*60):
                        p.p([(2.8,-.92),(11.5,-1.76),(12.7,0),(11.5,1.76),(2.8,.92)],L)
                for j in range(24):
                    with p.tr(0,0,j*15):p.l([(10.7,0),(13.15,0)],W,.71)
            p.d(0,0,4,brass(-4,0,4,0),N,.73)
            p.d(0,0,2.3,V,N,.6)
            p.d(-.81,-.62,.78,W)
        p.d(0,0,7.85,brass(-6,-7,7,6),N,1.13)
        p.d(0,0,5.4,K,N,.62)
        p.d(0,0,3.5,brass(-3,-4,3,3),R,.64)
        p.d(-1,-1.5,.78,W)
        p.p([(-76,-70),(-74,-64),(-68,-62),(-74,-60),(-76,-54),(-78,-60),(-84,-62),(-78,-64)],W,R,.4)
    # Soft highlights are tied to the room while the bow shifts beneath.
    p.l([(-107,-102),(-69,-143,-14,-152,23,-141)],(W,.61),1.44)
    p.l([(72,128),(115,105,137,64,142,22)],(L,.64),1.19)
    p.p([(-117,-22),(-104,-77,-69,-106,-18,-116),(-88,-90,-92,-44,-117,-22)],(W,.21))
    return raster(p)


def apply_watch(f,rgb):
    x=watch_x(f)
    if x<-149:return
    t=15+6*((f-4972)//14)+6*q((f-4972)%14,11,14)
    z=pocket(t)
    origin=round(x)-168
    left=max(0,origin)
    right=min(1280,origin+336)
    if left>=right:return
    v=rgb[135:509,left:right]
    ink=z[:,left-origin:right-origin].copy()
    # Save the original deep brown numeral strokes and working hands.
    yy,xx=np.ogrid[-202:172,left-origin-168:right-origin-168]
    rr=xx*xx+yy*yy
    numerical=(rr<122**2)&(rr>10**2)
    angle=radians(.14*t)
    in_register=(xx+21*1.39*sin(angle))**2+(yy-21*1.39*cos(angle))**2<21**2
    ink[numerical & ~in_register & (v[:,:,1]<142)]=0
    # The minute hand has a short tail inside the balance recess.
    ink[in_register & (yy<24)&(v[:,:,1]<123)]=0
    over(v,ink)


def shaft(p,x,y,u,v,width):
    d=hypot(u-x,v-y)
    with p.tr(x,y,degrees(atan2(v-y,u-x))):
        p.r(15,-.45*width,d-30,.90*width,steel(0,-12,0,12),N,1.3,4)
        p.r(24,-6,d-48,12,grad(0,-6,0,6,N,'#54455d',N),N,1.05,6)
        p.r(29,-2,d-58,4,brass(23,0,d-23,0),N,.75,2.3)
        p.l([(19,-9),(d-19,-9)],W,1.16)
        for t in (24,d-46):
            p.r(t,-11.8,22,23.6,brass(t,-11.5,t,12),N,1.1,2)
            for j in range(4):p.l([(t+5+j*4,-8.3),(t+5+j*4,8.4)],N,.96)
        for t in (11,d-11):
            p.r(t-3,-11,7,22,steel(0,-11,0,11),N,1.1,1.6)


def drive(f):
    # Draw only one cheek, then mirror it. The source also mirrors the
    # shutter gear. Preserve its 24 teeth, six spokes and original rates.
    grow=q(f,5313,5324)
    p=Page(207,430,k=3,dx=-30,dy=-142)
    with p.tr(640,352,0,-1220/1280,634/720):
        with p.tr(565,20):
            with p.tr(0,0,1.5*f+10*(1-grow),1.45):
                for j in range(24):
                    with p.tr(0,0,j*15):
                        p.p([(-5.7,-100.9),(5.7,-100.9),(4,-98.6),(-4,-98.6)],W)
                        p.r(-5.4,-98.4,11,3.5,steel(-6,-100,5,-96),N,.54)
                        p.l([(-5,-96),(-5,-94.4)],A,.81)
                p.d(0,0,90.5,None,brass(-90,-33,81,45),1.35)
                p.d(0,0,85.4,None,'#ffe4a5',1.07)
                for j in range(6):
                    with p.tr(0,0,j*60):
                        p.p([(-11,-80),(11,-80),(5,-67),(5,-33),(10,-28),(-10,-28),(-5,-33),(-5,-67)],steel(-9,-33,8,-33),N,.86)
                        p.r(-2.65,-72,5.3,38,N,R,.65,2.5)
                        p.l([(-1,-70),(-1,-36)],L,.71)
                        p.d(0,-87,4.6,brass(-4,-90,3,-84),N,.74)
                        pin(p,0,-87,2.55,j*22)
                        p.d(0,-76,1.34,N)
                        for a0 in (10,20,30,40,50):
                            with p.tr(0,0,a0):p.d(0,-88,1.31,N,W,.41)
            p.d(0,0,42.8,None,brass(-36,-43,36,34),2.7)
            p.d(0,0,38.5,None,N,3.2)
            p.d(0,0,31.5,None,L,1.3)
            for j in range(12):
                with p.tr(0,0,j*30):p.d(0,-37,1.5,L,N,.68)
        # Upper idler, with a narrow enamel hub.
        with p.tr(500,-160,-2*f):
            p.d(0,0,53,None,brass(-52,-12,49,34),1.7)
            for k in range(6):
                with p.tr(0,0,60*k):
                    p.l([(0,-15),(0,-37)],(L,.54),1.2)
                    p.p([(-8,-38),(0,-19),(8,-38)],(N,.54),S,.73)
                    pin(p,0,-46,2.7,34*k)
            p.d(0,0,11,None,L,1.2)
        for end in [(477,-148,26),(474,187,27)]:
            shaft(p,564,20,*end)
        for xx,yy,r in ((564,20,16),(477,-148,12.8),(470,192,22)):
            p.d(xx,yy,r,brass(xx-r,yy-r,xx+r,yy+r),N,2)
            p.d(xx,yy,r*.79,N,A,1)
            pin(p,xx,yy,r*.61,18)
            if r>18:
                for j in range(8):
                    with p.tr(xx,yy,45*j):p.d(0,-r*.83,1.25,N)
    z=raster(p)
    z[239-142:493-142,194-30:]=0
    cy=35+376*634/720;half=225*grow*634/720
    z[:max(0,round(cy-half-142))]=0
    z[max(0,round(cy+half-142)):]=0
    z[:,:2]=0
    return z


def apply_drive(f,rgb):
    z=drive(f)
    # From the click on, follow the two displaced optically printed halves.
    # The middle is the source camera's hinge line at y=366.
    if f>=5364:
        shift=7+seq(f,5363,0,5366,9,5370,112,5376,430)
        if shift>374:return
        y,x=np.ogrid[:720,:207]
        y=y.astype('float32')
        remap=np.zeros((720,207),np.float32)
        remap[:]=np.where(y<366-shift,y+shift-142,np.where(y>=366+shift,y-shift-142,-1))
        moved=cv.remap(z,np.broadcast_to(np.float32(x),remap.shape).copy(),remap,cv.INTER_LINEAR)
        y0,y1=0,720
    else:
        moved=z
        y0,y1=142,572
    over(rgb[y0:y1,30:237],moved)
    over(rgb[y0:y1,1043:1250],moved[:,::-1].copy())


def apply(f,rgb):
    if 4972<=f<=5095:apply_watch(f,rgb)
    if 5314<=f<=5374:apply_drive(f,rgb)
    return rgb

