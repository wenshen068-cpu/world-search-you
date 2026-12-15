"""II / optical response of the rolling fruit and the reverse-feed die.
The photographed memory, marks, lettering and timing live in the source.
The animated shell is generated from the original alpha matte and hull.
"""
from functools import lru_cache
from math import pi, sin, cos, radians, tan
from random import Random
import json

import cv2 as cv
import numpy as np
from pen import Page, PRE, q, seq, cl, sk, grad

RANGES=[(1638,1855),(1940,2038)]
ART=PRE/'74'/'cache'
SLOPE=tan(pi/40)
PX=1280/1672
W='#ffedcf'
C='#9ae1f1'
N='#141832'
A='#9caad4'
L='#c09aff'
V='#7346a4'


@lru_cache(1)
def hull():
    return np.array(json.loads((ART/'hull.json').read_text()),np.float32).T


def motion(f):
    if f<1735:
        t=cl((f-1634)/46)
        x=553+1010*(1-t)**2+seq(f,1681,0,1698,6,1702,4.6,1708,6)
        z=q(f,1709,1734)
        a=-360*(1-cl(((f-1634)*2//5)*2.5/46))**2
        s=.75+.56*q(f,1659,1674)+.63*z
        u,v=hull()
        sa=sin(radians(a));ca=cos(radians(a))
        contact=np.max(u*(sa-SLOPE*ca)+v*(ca+SLOPE*sa))
        y=(318+(x-260)*SLOPE-s*contact)*(1-z)+292*z
        return x,y,s,a
    z=q(f,1794,1836);u=q(f,1735,1775)
    return 559-131*u-62.45*z,292+49*u+231.823*z,1.94+1.12*u-2.06*z,0.


def curves():
    p=Page(1120,520,k=2)
    # Thin rays of the calyx and the shadow along its curled margin.
    for controls in [
        [(147,177),(185,139),(262,106),(366,46)],
        [(157,185),(206,175),(256,191),(323,241)],
        [(150,187),(164,241),(219,256),(233,377)],
    ]:
        a,b,c,d=np.array(controls,np.float32)
        def cubic(u):return (1-u)**3*a+3*u*(1-u)**2*b+3*u*u*(1-u)*c+u**3*d
        p.l([tuple(a),(*b,*c,*d)],(L,.9),2.75)
        p.l([tuple(a+[-1,-2]),(*(b+[-1,-2]),*(c+[-1,-2]),*(d+[-1,-2]))],(W,.58),1.22)
        for j in range(2,19):
            t=j/22
            hinge=cubic(t)
            diff=cubic(t+.01)-hinge
            v=np.array([-diff[1],diff[0]])/np.linalg.norm(diff)
            for s in (-1,1):
                h=(11+14*sin(pi*t))*s
                end=cubic(t+.10)+v*h
                mid=.5*(end+hinge)+v*h*.21
                p.l([tuple(hinge),(*mid,*end)],(L if j%3 else W,.68),1.12 if j%4 else 1.65)
    for j in range(4):
        p.l([(71+3*j,63),(31,103,62+3*j,180,136,189+6*j)],(L,.68),1.18)
    p.l([(38,92),(43,76,63,59,76,58)],(W,.71),2.3)
    # Broken highlights follow the shoulder and disappear under its leaves.
    for i in range(5):
        p.l([(384+i*8,102+i*5),(450+i*3,105+i*7,473,125+i*5,540-i*8,118+i*7)],(L,.70-i*.085),1.27)
    for i in range(8):
        p.l([(875+7*i,144+5*i),(957+4*i,177+6*i,1058-i*4,235+i*9,1059-i*2,322-8*i)],(L,.67-.04*i),1.2)
    p.l([(965,186),(1017,218,1054,258,1060,294)],(W,.77),2.5)
    # Delicate bands turn around the body. They complete the native
    # crosshatch on its lower surface without competing with the marks.
    for i in range(10):
        p.l([(282,299+i*7),(398,385+i*5,663,427+i*6,970-i*17,375+i*4)],(V,.27),1.1)
    rng=Random(1660)
    for j in range(340):
        x=rng.uniform(280,1085);y=rng.uniform(90,480)
        r=rng.uniform(.63,1.65)
        p.e(x,y,r*1.34,r*.73,(L if j%4 else W,rng.uniform(.18,.53)))
        if j%4==0:p.e(x-1.8,y+2.7,.97,.73,(L,.38))
    z=p.surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    return cv.resize(z,(1120,520),interpolation=cv.INTER_AREA)[:,:,:3].astype('float32')


@lru_cache(1)
def relief():
    a=cv.imdecode(np.fromfile(ART/'plate2x.png',np.uint8),cv.IMREAD_UNCHANGED)[:,:,3]
    assert a.shape==(520,1120)
    mask=cv.erode(a,np.ones((7,7),np.uint8))
    d=cv.distanceTransform((a>156).astype('uint8'),cv.DIST_L2,5)
    # Fit latitude to the measured profile, with rounded ends. Segmenting
    # the calyx keeps the stalk free from the body's broad reflections.
    y,x=np.indices(mask.shape,dtype='float32')
    hi=np.argmax(a>124,axis=0).astype('float32')
    lo=(519-np.argmax(a[::-1]>124,axis=0)).astype('float32')
    hi[:374]=83
    lo[:300]=374
    hi=cv.GaussianBlur(hi[None,:],(45,1),10)
    lo=cv.GaussianBlur(lo[None,:],(45,1),10)
    ny=np.clip((2*y-hi-lo)/np.maximum(lo-hi,12),-1,1)
    nx=np.clip((x-684)/414,-1,1)
    radial=np.sqrt(1-nx*nx)
    nz=radial*np.sqrt(1-ny*ny)
    ny=ny*radial
    # A soft Fresnel edge, a violet bounce from below, and scattered pores.
    body=np.clip((x-246)/159,0,1)
    rim=np.exp(-d/17)
    bounce=.28*np.exp(-((y-422-.049*(x-624))/58)**2)*body
    back=curves()*.75
    back[:,:,0]+=25*rim+34*bounce
    back[:,:,1]+=13*rim+40*bounce
    back[:,:,2]+=35*rim+98*bounce
    m=np.clip((d-1)*.28,0,1)*(mask.astype('float32')/255)
    return back,nx,ny,nz,body,m


@lru_cache(4)
def lighting(deg):
    # Light in world coordinates, half-vector evaluated in rotating body
    # coordinates. No frame-random noise or sliding raster texture.
    back,nx,ny,nz,body,m=relief()
    t=radians(deg)
    lx=-.255*cos(t)-.626*sin(t)
    ly=.255*sin(t)-.626*cos(t)
    u=nx*lx+ny*ly+nz*.738
    diffuse=np.clip((u+.07)*1.1,0,1)
    soft=diffuse**2.9
    sy=-nx*sin(t)-ny*cos(t)
    src=np.clip((u-.44)*1.86,0,1)
    band=src*src*np.exp(-((sy-.62)/.088)**2)
    thin=src*np.exp(-((sy-.66)/.014)**2)
    spec=src**6*np.exp(-((sy-.69)/.024)**2)
    gloss=band*.42+thin*.35+spec*.88
    z=back.copy()
    z[:,:,0]+=body*(53*soft+103*gloss)
    z[:,:,1]+=body*(26*soft+86*gloss)
    z[:,:,2]+=body*(81*soft+102*gloss)
    z*=m[:,:,None]
    return np.uint8(np.clip(z,0,222))


def roller_x(f):
    step=1987+((f-1987)*2//5)*2.5
    return 594-211*cl((f-1940)/34)+147*q(step,1987,2017)+217*q(f,2019,2026)


def apply_light(f,rgb):
    x,y,s,a=motion(f)
    ca=cos(radians(a));sa=sin(radians(a))
    v=PX*.5*s
    base=180*PX-365.55;arc=619.75*PX-572.823
    dx=x+s*(ca*base-sa*arc)
    dy=y+s*(sa*base+ca*arc)
    extent=np.array([[0,0],[1120,0],[0,520],[1120,520]])
    xx=dx+v*(extent[:,0]*ca-extent[:,1]*sa)
    yy=dy+v*(extent[:,0]*sa+extent[:,1]*ca)
    l=max(17,int(xx.min())-1);r=min(1264,int(xx.max())+2)
    t=max(48,int(yy.min())-1);b=min(662,int(yy.max())+2)
    if l>=r or t>=b:return
    transform=np.float32([[ca*v,-sa*v,dx-l],[sa*v,ca*v,dy-t]])
    light=cv.warpAffine(lighting(round(a,5)),transform,(r-l,b-t),flags=cv.INTER_LINEAR)
    # The transition returns the viewer to the same quiet printed outline
    # as the memory. Only the instrument pass after that may raise the light.
    level=(.90-.55*q(f,1794,1836))*(1-.76*q(f,1849,1855)) if f<1900 else .43*(1-q(f,2021,2039))
    view=rgb[t:b,l:r]
    red,green,blue=cv.split(view)
    # Keep cell text, moving stylus, grain, hatch and the first two marks.
    mask=cv.subtract(blue,green)
    mask=cv.convertScaleAbs(cv.min(mask,47),alpha=5)
    mask=cv.multiply(mask,cv.inRange(view,(16,0,41),(130,64,191)),scale=level/255)
    mask=cv.multiply(mask,cv.subtract(255,cv.min(255,cv.multiply(green,2.2))),scale=1/216)
    def protect(x1,y1,x2,y2):
        cv.rectangle(mask,(round(x1-l),round(y1-t)),(round(x2-l),round(y2-t)),0,-1)
    if f>=1940:
        p=roller_x(f)
        if f<2026:protect(p-53,402,p+53,644)
        protect(72,459,625,476)
        protect(72,656,625,674)
    if 1735<=f<=1836:
        if f<1809:protect(889,76,1218,173)
        base=605-17*q(f,1776,1784)+25*q(f,1795,1809)
        protect(671,base-27,1205,base+36)
    if 1817<=f<=1855:
        # The loupe unrolls from its left edge. Never cut the highlight
        # at the future panel boundary during its approach.
        u=q(f,1813,1831)
        protect(657,96+462*(1-u)*.56,654+568*u,96+462*(.56+.44*u))
        if f>=1825:protect(84,121,548,279)
    if 1634<=f<1735:
        protect(989,457,1219,575)
    if 1835<=f<1900 or f>=1940:
        # Retain both engraved slashes and the developing third stem,
        # including the guide hatch and stylus at their intersections.
        for xx in (345,373,400):
            cv.line(mask,(xx-l,606-t),(xx+48-l,538-t),0,5)
    mask=cv.GaussianBlur(mask,(3,3),.58)
    cv.add(view,cv.multiply(light,cv.cvtColor(mask,cv.COLOR_GRAY2RGB),scale=1/255),dst=view)


def snapshot(p):
    z=p.surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    return cv.resize(z,(p.w,p.h),interpolation=cv.INTER_AREA)


def stamp(rgb,z,x,y,k,cut=None):
    x,y=round(x),round(y)
    if k<.006:return
    if cut is not None:
        a,b,c,d=cut
        u=max(x,round(a));v=max(y,round(b))
        if c<=u or d<=v:return
        z=z[v-y:round(d)-y,u-x:round(c)-x]
        x,y=u,v
    if not z.size:return
    if k<1:z=cv.convertScaleAbs(z,alpha=k)
    sub=rgb[y:y+len(z),x:x+z.shape[1]]
    under=cv.multiply(sub,cv.cvtColor(255-z[:,:,3],cv.COLOR_GRAY2RGB),scale=1/255)
    cv.add(under,cv.cvtColor(z,cv.COLOR_RGBA2RGB),dst=sub)


def silver(x,y,u,v):
    return grad(x,y,u,v,'#52618d','#bfc9e5',W,'#7780a4','#464163','#d7dbee')


def pin(p,x,y,r):
    p.d(x+.6,y+1.4,r+.15,N)
    p.d(x,y,r,silver(x-r,y-r,x+r,y+r),N,.65)
    p.l([(x-.48*r,y+.39*r),(x+.43*r,y-.36*r)],N,.35*r)


@lru_cache(1)
def loupe():
    p=Page(360,360,k=3,dx=180,dy=180)
    # A recessed focus ring, four screws, a pair of jaws, all outside the
    # 146-pixel optical aperture. The two existing marks remain untouched.
    for r,c,w in [(164,N,10),(165,silver(-161,-145,160,123),5.8),(164,N,2.6),(160,L,.72),(157.5,W,.87)]:
        p.d(0,0,r,None,c,w)
    for j in range(120):
        if j%15 in (7,8):continue
        with p.tr(0,0,j*3):
            p.l([(163,0),(166 if j%5 else 168,0)],A if j%5 else W,.82)
    for j in range(4):
        with p.tr(0,0,90*j):
            p.p([(159,-12),(171,-7),(171,7),(159,12)],silver(153,-13,171,13),N,1.3)
            pin(p,165,0,4.3)
            p.p([(151,0),(157,-4),(157,4)],C,N,.55)
    for j in range(4):
        with p.tr(0,0,45+90*j):
            for t in range(-2,3):
                with p.tr(0,0,1.78*t):
                    p.l([(160,0),(171,0)],N,2.1)
                    p.l([(161,0),(170,0)],W if not t else A,1)
    return snapshot(p)


@lru_cache(2)
def railhead(reverse):
    p=Page(178,332,k=3,dx=89,dy=-322)
    # Reinforce the feed carriage around its two original working gears.
    for s in (-1,1):
        with p.tr(0,0,0,s,1):
            p.r(44,364,9,13, silver(44,0,53,0),N,1)
            p.r(55,373,8,103,silver(55,366,64,462),N,1.5,2)
            p.r(56,386,5,79,N)
            for k in range(7):p.l([(57,395+k*9),(60,392+k*9)],C,.8)
            for yy in (379,469):pin(p,59,yy,2.5)
            p.r(40,477,7,144,silver(40,0,47,0),N,1.14,2)
            p.r(27,486,9,89,grad(27,0,36,0,'#566084',N,'#666d90'),N,.86,3.5)
            p.l([(29,493),(29,568)],A,1.05)
            for yy in (492,567):pin(p,31.5,yy,2.7)
            p.r(33,619,17,20,silver(33,614,48,638),N,1.22,2)
            pin(p,41,629,4.1)
            p.l([(43,488),(43,611)],(W,.8),.85)
            for yy in (355,630):
                p.l([(2,yy-4),(29,yy-4)],A,1.16)
    p.r(-45,473,90,8,silver(-45,475,45,474),N,1.2,1)
    p.r(-20,491,40,82,silver(-20,486,18,571),N,1.18,3)
    p.r(-17,494,34,76,grad(-16,494,15,568,'#21223d','#4d3774',N),N,.86,2)
    p.r(-15,497,30,70,None,(L,.66),.72,1.6)
    for j in range(3):
        with p.tr(0,516+16*j,0,1 if reverse else -1,1):
            p.p([(-6,-7),(6,0),(-6,7),(-3,0)],grad(-6,-7,-4,7,W,L,C),N,.82)
    for yy in (501,564):p.l([(-9,yy),(9,yy)],W,.83)
    for j in range(-6,7):
        p.r(j*4-1.2,348,2.4,12,N,None,1,1.2)
        p.l([(j*4-.5,349),(j*4-.5,357)],A,.65)
    return snapshot(p)


def hardware(f,rgb):
    reverse=f>=1940
    lead=q(f,1944,1954) if reverse else q(f,1813,1831)
    fade=1-q(f,2019,2026) if reverse else 1
    if lead:
        stamp(rgb,loupe(),690,168 if reverse else 148,fade,
              (654,96+462*(1-lead)*.56,654+568*lead,96+462*(.56+.44*lead)))
    if reverse and fade:
        x=roller_x(f)
        # Let the pointer pass in front of the right guide on the catch.
        z=railhead(f>=1981).copy()
        pull=q(f,1981,1988)
        xx=636-171*q(f,1961,1974)+(x+71-465)*pull
        yy=261+232*q(f,1961,1974)-138*pull
        rot=radians(176+89*pull);s=1+.14*pull
        ca=s*cos(rot);sa=s*sin(rot)
        shape=[(0,0),(4,46),(15,35),(26,57),(38,51),(27,30),(44,28)]
        for du,dv in ((0,0),(4,5)):
            pts=np.int32(np.rint([(xx-round(x-89)+ca*(u+du)-sa*(v+dv),yy-322+sa*(u+du)+ca*(v+dv)) for u,v in shape]))
            cv.fillPoly(z,[pts],(0,0,0,0))
            cv.polylines(z,[pts],True,(0,0,0,0),6)
        stamp(rgb,z,x-89,322,fade)


def apply(f,rgb):
    if 1638<=f<=1855 or 1940<=f<=2038:
        apply_light(f,rgb)
        if f>=1814:hardware(f,rgb)
    return rgb

