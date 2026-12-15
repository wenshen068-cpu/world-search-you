"""I-1 v4. Local vector plates in paper coordinates, supersampling only the active area."""
from PIL import Image, ImageDraw, ImageFilter
from math import sin, cos, pi, hypot
import numpy as np
from functools import lru_cache
from optics import ink as K, stock as W, violet as V, iris as D, gold as G, pale as L, ease as E
S='#DED7C9'
P='#F9F6EF'
M='#B2A9C5'
N='#473F61'
H='#FFE7A6'

class Plate:
    def __init__(self,w,h,bg=None,scale=3):
        self.size=w,h
        self.s=scale
        self.im=Image.new('RGBA',(w*scale,h*scale),bg)
        self.d=ImageDraw.Draw(self.im)
    def pt(self,x,y):return round(x*self.s),round(y*self.s)
    def box(self,x,y,u,v,c,o=None,w=1):
        self.d.rectangle((*self.pt(x,y),*self.pt(u,v)),c,o,max(1,round(w*self.s)))
    def circle(self,x,y,r,c,o=None,w=1):
        if r<=0:return
        self.d.ellipse((*self.pt(x-r,y-r),*self.pt(x+r,y+r)),c,o,max(1,round(w*self.s)))
    def arc(self,x,y,r,start,end,c,w=1):
        self.d.arc((*self.pt(x-r,y-r),*self.pt(x+r,y+r)),start,end,c,max(1,round(w*self.s)))
    def line(self,pts,c,w=1):
        self.d.line([self.pt(*pt) for pt in pts],c,max(1,round(w*self.s)),joint='curve')
    def poly(self,pts,c):
        self.d.polygon([self.pt(*pt) for pt in pts],c)
    def hex(self,x,y,r,c,a=0):
        self.poly([(x+r*cos(a+i*pi/3),y+r*sin(a+i*pi/3)) for i in range(6)],c)
    def marks(self,x,y,r,n,col,major=5):
        for i in range(n):
            a=i*2*pi/n
            self.line([(x+u*cos(a),y+u*sin(a)) for u in [r,r+(4 if i%major==0 else 2)]],col,1.2 if i%major==0 else .65)
    def finish(self):
        return self.im.resize(self.size,Image.Resampling.LANCZOS)
    def put(self,im,x,y):
        layer=self.finish()
        if im.mode=='RGBA': im.alpha_composite(layer,(x,y))
        else:im.paste(layer,(x,y),layer)

def rivet(p,x,y,r=5):
    p.circle(x+1,y+1,r,N)
    p.circle(x,y,r,P,K,1.3)
    p.line([(x-r*.5,y+r*.32),(x+r*.5,y-r*.32)],K,1.3)
    p.arc(x,y,r-1.5,50,140,L)

def signal(p,pts,amount,color=V,width=2):
    p.line(pts,M,width+1)
    p.line(pts,P,width*.5)
    if amount<=0:return
    lengths=[hypot(v[0]-u[0],v[1]-u[1]) for u,v in zip(pts,pts[1:])]
    rem=sum(lengths)*min(amount,1)
    for u,v,length in zip(pts,pts[1:],lengths):
        w=min(rem/length,1)
        point=(u[0]+w*(v[0]-u[0]),u[1]+w*(v[1]-u[1]))
        p.line([u,point],color,width)
        rem-=length
        if rem<=0:break
    if amount<1:p.circle(*point,4,G,K,1.3)

def relay_window(im,f):
    if not 215<=f<370:return
    # A rotating selector and the two return lines. The third lead physically
    # goes to the left-hand socket, exactly where the cross-window bus appears.
    if f<265:
        p=Plate(397,99,P)
        p.box(0,0,396,98,None,K,1.5)
        p.box(4,4,392,94,None,L,.8)
        for x in range(12,392,8):
            for y in range(9,94,8):p.circle(x,y,.7,S)
        for x in (9,387):
            for y in (10,88):rivet(p,x,y,3.5)
        for j,start in enumerate((229,242)):
            y=23+j*52
            miss=(252,255)[j]
            c=K if f>=miss else V
            act=E((f-start+1)/8)
            signal(p,[(367,y),(313,y),(306,y+(7 if not j else -7)),(270,y+(7 if not j else -7)),(244,y),(213,y)],act,c,2)
            for k in range(8):
                a=272+k*4
                dy=7 if not j else -7
                p.line([(a,y+dy-5),(a+2,y+dy+5)],D if f>=start and f<miss else L,1.6)
            p.circle(368,y,9,K);p.circle(368,y,6,P);p.circle(368,y,4,c if f>=start else S)
            if f>=miss:
                for s in (-1,1):p.line([(365,y+3*s),(371,y-3*s)],P,1.2)
            signal(p,[(145,y),(110,y),(96,49),(53,49)],E((f-start-6)/7),V if f<miss else L)
            p.box(95,y-7,128,y+7,P,K)
            for k in range(6):p.box(99+k*4,y-4,101+k*4,y+4,V if f<miss and f>=start+k else M)
        p.line([(249,49),(374,49)],M,.8)
        for i in range(26):
            x=253+i*4.7
            h=2 if f<229 else 2+abs(sin(i*.46-f*.22))*8
            p.line([(x,49-h),(x,49+h)],V if f>=229 and i%4==0 else D,1.6)
        p.circle(180,49,42,S,K,1.3);p.circle(180,49,38,P,D)
        p.marks(180,49,32,60,K)
        p.circle(180,49,26,N)
        a=(-.64+1.28*E((f-242)/5)+(pi-.64)*E((f-255)/5))
        for angle in [-.64,.64,pi]:
            x,y=180+26*cos(angle),49+26*sin(angle)
            p.circle(x,y,5,P,K);p.circle(x,y,2.8,G if abs(angle-a)<.04 and f>=229 else L)
        p.line([(180,49),(180+26*cos(a),49+26*sin(a))],G,4)
        rivet(p,180,49,6)
        signal(p,[(138,49),(78,49),(64,35),(0,35)],E((f-258)/6),V,3)
        p.circle(52,49,9,K);p.circle(52,49,6,G if f>=260 else W)
        for x in range(22,85,6):
            p.line([(x,12),(x-4,20)],D if x<50 else M,1.5)
            p.line([(x,78),(x-4,86)],D if x<50 else M,1.5)
        p.put(im,834,320)
    # Three contact pairs in the header survive behind the 307 card.
    p=Plate(144,80)
    for j,start in enumerate((229,242,255)):
        y=15+j*24
        end=(252,255,332)[j]
        a=E((f-start+1)/4)*(1-E((f-end+1)/3))
        c=V if a>.6 else L
        p.line([(9,y),(42,y),(50,y-6),(61,y-6)],c,2)
        p.line([(89,y-6),(101,y-6),(107,y),(132,y)],c,2)
        p.line([(61,y-6),(88,y+6-12*a)],K if f<end else L,2.5)
        for u in (61,89):p.circle(u,y-6,3.8,G if a>.6 else W,K,1.2)
        for u in (9,132):
            p.circle(u,y,6,P,K,1.4);p.circle(u,y,3,c)
        for i in range(5):p.box(21+i*4,y-3,23+i*4,y+3,D if a>.6 else M)
    p.put(im,1081,88)

def hatch(f):
    # Fixed, uncluttered negative space under the type and over the bracket.
    p=Plate(490,62,P)
    for k in range(-1,23):
        for j in range(-1,4):
            x=20*k;y=22*j+11*(k%2)
            if x<170 or x>340:
                p.hex(x,y,13,'#CFC4DE');p.hex(x,y,12,P)
    for j in range(7):
        p.line([(x,31+(9+j*1.7)*sin(.048*x+j*.12)) for x in range(486)],'#C6BADA',.7)
    for a in (2,59):
        p.line([(0,a),(489,a)],L,.8)
    for x in range(156,336,6):p.line([(x,57),(x,53 if x%30 else 50)],D,.75)
    for i in range(18):
        a=np.linspace(0,2*pi,420)
        rr=19+5*np.sin(6*a+i*.28)
        p.line(list(zip(415+rr*np.cos(a)*2.1,31+rr*np.sin(a))),D if i%3==0 else M,.65)
    p.hex(415,31,26,K);p.hex(415,31,24,G if f<334 else S);p.hex(415,31,21,N);p.hex(415,31,20,W)
    p.d.text(p.pt(415,31),'06',font=__import__('optics').font('mono',18*p.s),fill=K,anchor='mm')
    return p.finish()

@lru_cache(None)
def ribbon(active):
    return hatch(300 if active else 340)

def press(im,f):
    if f>=332:return
    p=Plate(489,63)
    # Fit the adapter on the travelling die. No contact/rebound before rejection.
    extend=E((f-304)/9)
    back=E((f-324)/6)
    move=extend*(1-back)
    x=67+155*move-7*finish.band(f,300,304,304,308)
    y=31+2*E((f-310)/5)-65*E((f-329)/3)
    fade=E((f-304)/4)*(1-E((f-327)/5))
    if fade>0:
        for r,c in [(30,K),(28,W),(25,D),(23,P),(17,N)]:
            p.circle(222,32,r*fade,c)
        if fade>.9:
            for s in (-1,1):
                p.line([(222+s*30,32),(222+s*54,32)],K,1.5)
                p.box(222+s*54-3,29,222+s*54+3,35,G,K)
    joint=(36+96*move,14+6*move+5*finish.band(f,311,314,314,316)-6*finish.band(f,324,327,327,331))
    for a,b in [((11,50),joint),(joint,(x,y))]:
        for c,w in [(K,10),(P,6),(M,2)]:p.line([a,b],c,w)
    sy=joint[1]
    p.line([(14+(joint[0]-14)*i/16+(1-move)*(-1)**i*4,50+(sy-44)*i/16+move*(-1)**i*4) for i in range(17)],D,1.8)
    p.box(1,56,24,60,K)
    rivet(p,11,50,7);rivet(p,*joint,7)
    # Split semicircular jaws close on the hexagon, then hold through the click.
    fit=E((f-306)/7)*(1-E((f-324)/4))
    if fit>0:
        for side in (-1,1):
            ang=90 if side<0 else -90
            cx=x+side*(1-fit)*17
            p.arc(cx,y,25,ang+3,ang+177,K,5)
            p.arc(cx,y,24,ang+4,ang+176,G,2.3)
    a=pi/6+fit*pi/6
    p.hex(x+2,y+3,22,D)
    for r,c in [(22,K),(20,G),(16,N),(14,W),(11,K),(9,V)]:p.hex(x,y,r,c,a)
    for i in range(3):
        u=2*pi*i/3+pi/2
        p.line([(x,y),(x+9*cos(u),y+9*sin(u))],P,1.5)
    if 313<=f<=321:
        # Closed jaws are held level. The two stops open only on user action.
        for side in [-1,1]:
            u=x+side*34
            p.poly([(u,y),(u+side*8,y-5),(u+side*8,y+5)],K)
    p.put(im,269,366)


def portrait_trim(im,f):
    p=Plate(194,321)
    for x in (3,190):
        p.line([(x,2),(x,318)],K,1.6)
        for y in range(12,304,13):
            p.line([(x-2,y+3),(x+2,y-3)],G if f<334 else L,1.5)
    for y in [4,316]:
        for i in range(5):
            p.line([(x,y+2.8*sin(x*.33+i*.64)) for x in range(4,190)],D,.65)
    for x in (4,189):
        for y in (4,316):rivet(p,x,y,3.5)
    p.put(im,64,241)
    # Peel the exterior violet keyline of the photo. The face and all source
    # pixels stay registered on the unmodified opaque portrait plate.
    if 347<=f<=362:
        draw=ImageDraw.Draw(im)
        pull=E((f-347)/8)
        reach=round((1-E((f-355)/7))*257)
        for x,sign in [(69,-1),(250,1)]:
            for k in range(3):
                dx=round(sign*(k+pull*5))
                end=248+reach
                if reach>10:
                    draw.line([(x+dx,248),(x+dx,end)],V if k==0 else M)
        if reach>10:draw.line((67,248,254,248),V,2)

def separate(a,f):
    # Pull the gold die off first, drag the violet plate, unpin the key plate last.
    if f<334:return a
    ar=np.array(a)
    b=ar[:,:,:3].astype('int16')
    gold=(b[:,:,0]-b[:,:,2]>50)
    violet=(b[:,:,2]-b[:,:,1]>8)&(b[:,:,0]>65)
    ar[gold,:3]=[222,216,209]
    if f>=345:
        delta=round(8*E((f-345)/4))
        layer=np.roll(ar,delta,axis=1)
        mask=np.roll(violet,delta,axis=1)
        ar[violet,:3]=[238,235,230]
        ar[mask]=layer[mask]
    if f>=347:
        yy,xx=np.ogrid[:366,:718]
        cut=(xx//18+yy//18*.48+((xx//18+yy//18*7)%5))<55*E((f-347)/11)
        ar[cut,:3]=[248,246,242]
    return Image.fromarray(ar)


import cv2 as cv
from optics import SHELLS, LINES, WEIGHTS, cache_trace, font

def globe_print(land):
    """Build a single stable copperplate texture before rotating the sphere."""
    mask=np.asarray(land,dtype='uint8')
    y,x=np.mgrid[:800,:800].astype('f')
    x-=400;y-=400
    r=np.hypot(x,y)
    ocean=cv.distanceTransform(1-mask,cv.DIST_L2,5)
    terrain=cv.distanceTransform(mask,cv.DIST_L2,5)
    shade=np.broadcast_to([234,229,220],(800,800,3)).astype('f').copy()
    def glaze(coverage,rgb):
        nonlocal shade
        shade+=coverage[:,:,None]*(np.float32(rgb)-shade)
    # A fan of fine, curved isobaths in the sea and three shoreline cuts.
    sea_waves=y+.00105*x*x+.18*x+2*np.sin((x+y)/98)
    glaze((1-mask)*np.maximum(0,1-abs((sea_waves+4)%8-4))*.29,[119,105,156])
    for radius,amount in [(2,.8),(6,.56),(11,.4)]:
        glaze(np.maximum(0,1-np.abs(ocean-radius)/1.25)*amount,[91,76,133])
    glaze(mask*.72,[195,182,222])
    u=x*.88-y*.48
    v=x*.48+y*.88
    step=6.6
    halftone=np.hypot((u+step*.5)%step-step*.5,(v+step*.5)%step-step*.5)
    strength=1.45+.63*np.sin(u*.021)+.45*np.cos(v*.038)
    glaze(mask*np.clip(strength+.72-halftone,0,1),[67,55,108])
    curves=(u+.00085*v*v+5*np.sin(v*.024))
    glaze(mask*np.clip(1.3-abs((curves+5)%10-5),0,1)*.6,[94,74,146])
    glaze((terrain>0)*(terrain<2)*.96,[76,58,122])
    glaze(np.clip((r-310)/32,0,1)*.23,[80,63,126])
    return Image.fromarray(np.dstack((shade,255*np.clip(340.5-r,0,1))).astype('uint8')).filter(ImageFilter.GaussianBlur(.42))

def iris_shut(im,f):
    if f<190:return im
    # The twelve engraved sectors pivot toward the centre, separated by paper.
    y,x=np.mgrid[-400:400,-400:400].astype('f')
    a=E((f-189)/10)
    spoke=((np.arctan2(y,x)+a*.58+np.hypot(x,y)*.0017)%(pi/6))/(pi/6)
    keep=(np.hypot(x,y)<(410-440*a)*(1-.19*spoke)) & (spoke>.14*sin(pi*a))
    im.putalpha(Image.fromarray(np.asarray(im.getchannel('A'))*keep))
    return im

def paths(im,f):
    p=Plate(800,800,scale=2)
    for j,(count,r,h,tilt) in enumerate(zip(SHELLS,(374,399,425),(134,178,98),(36,-5,-31.75))):
        back=E((f-190-j*2)/7)
        if back>=1:continue
        a=tilt*pi/180
        def pos(t):
            u,v=r*cos(t),h*sin(t)
            return (400+u*cos(a)-v*sin(a),400+u*sin(a)+v*cos(a))
        span=pi*(1-back)
        # Dashed rear arc only where the surface obscures the arc.
        for k in range(0,120):
            l=-span+2*span*k/120
            u,v=pos(l+span/120)
            hidden=l<0 and hypot(u-400,v-400)<338
            if hidden and k%2:continue
            end=l+span/60
            pts=[pos(t) for t in (l,(l+end)/2,end)]
            if not hidden:p.line(pts,W,5 if j==2 else 3)
            p.line(pts,L if hidden else (D,D,V)[j],1 if hidden else (1.5,1.5,3.4)[j])
        phase=(.61,.24,-.35)[j]+(1,-1,1)[j]*1.04*E((min(f,177)-40)/137)
        for i in range(count):
            a0=(phase+2*pi*i/count+pi)%(2*pi)-pi
            lock=E((f-189-j*2)/5)
            angle=a0*(1-lock)
            if abs(angle)>span:continue
            x,y=pos(angle)
            rear=angle<0 and hypot(x-400,y-400)<338
            p.circle(x,y,6 if rear else 8,W,D if rear else K,1.5)
            p.circle(x,y,2.5 if rear else 4,M if rear else (K,D,V)[j])
            if 177<=f<190:p.arc(x,y,11,220,355,K,1.6)
    p.put(im,0,0)

@lru_cache(None)
def glass_map():
    y,x=np.mgrid[:168,:168].astype('f')
    x-=83.5;y-=83.5
    r=np.hypot(x,y)/84
    scale=.976+.035*r**7
    flare=np.exp(-((x*.82+y*.57+54)/6)**2)*.19+np.exp(-((x*.82+y*.57+41)/2.6)**2)*.14
    return x*scale+83.5,y*scale+83.5,np.minimum(.38,flare+np.maximum(0,r-.89)*1.4)

@lru_cache(None)
def lens_frame():
    p=Plate(216,216)
    for r,c in [(107,K),(105,W),(103,N),(100,S),(98,W),(89,K),(87,D),(86,K)]:
        p.circle(108,108,r,c)
    p.marks(108,108,91,96,D,8)
    for ang in (45,135,225,315):
        t=ang*pi/180
        rivet(p,108+95*cos(t),108+95*sin(t),3.6)
        p.arc(108,108,104,ang+10,ang+52,G,1.8)
    p.arc(108,108,102,185,285,P,2.2)
    return p.finish()

def glass(plate,f):
    x,y,glare=glass_map()
    base=cv.remap(np.asarray(plate),x,y,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
    layer=finish.optic(base,glare,f)
    m=lens_frame().copy()
    clip=Image.new('L',(168,168))
    ImageDraw.Draw(clip).ellipse((0,0,167,167),255)
    m.paste(layer,(24,24),clip)
    return m

def arm(im,f,make):
    if not 92<=f<200:return
    extend=E((f-92)/6)
    fold=E((f-189)/11)
    reach=extend*(1-fold)
    x=round(916-163*reach)
    y=round(396+125*reach-47*fold)
    focus=942+47*E((f-98)/13)
    hinge=(round(916-26*reach),round(397+65*reach-48*fold))
    anchor=(round(916+(focus-916)*reach),round(394-45*fold))
    p=Plate(403,325)
    def local(xy):return (xy[0]-624,xy[1]-318)
    pts=[local(anchor),local(hinge),local((x,y))]
    for c,w in [(K,10),(W,6),(M,2)]:p.line(pts,c,w)
    for h in pts[:2]:rivet(p,*h,8)
    p.put(im,624,318)
    # Rotate around a vertical bearing into edge view, then slide below the rail.
    opening=E((f-96)/6)
    turn=E((f-189)/6)
    r=round(108*min(1,reach*1.06))
    if r<2:return
    half=max(4,round(r*sin(opening*(1-turn)*pi/2)))
    m=make(max(98,min(f,189))).resize((half*2,r*2),Image.Resampling.LANCZOS)
    if half<r*.5:
        # Gilt metal edge hides the image when the inspection glass turns away.
        side=ImageDraw.Draw(m)
        side.ellipse((0,0,half*2-1,r*2-1),fill=N if half<r*.2 else None,outline=K,width=2)
        side.line((half,4,half,2*r-4),H,2)
    sh=Image.new('L',(half*2+26,r*2+26))
    ImageDraw.Draw(sh).ellipse((13,13,2*half+12,2*r+12),66)
    sh=sh.filter(ImageFilter.GaussianBlur(5))
    im.paste(N,(x-half-8,y-r-7,x+half+18,y+r+19),sh)
    im.paste(m,(x-half,y-r),m)

def strip(im,f):
    if not 99<=f<169:return
    n=E((f-99)/10)*(1-E((f-154)/14))
    if n<.01:return
    p=Plate(258,97)
    for y in [19,77]:
        p.line([(9,y),(245,y)],D,1.3)
        for i in range(30):
            x=10+8*i
            p.box(x,y+(-7 if y==19 else 3),x+4,y+(-4 if y==19 else 6),K if i%5==0 else L)
    for wavelength,weight in zip(LINES,WEIGHTS):
        x=13+222*(wavelength-700)/150
        h=8+(weight*6+5)*E((f-99-(wavelength-700)/26)/8)
        p.line([(x,74),(x+h*.24,74-h)],(D if weight<3 else V if weight<5 else K),.9 if weight<3 else 3)
    for i in range(31):
        x=13+222*i/30
        p.line([(x,74),(x,74-(7 if i%5==0 else 2))],D,.7)
    for x,txt in [(12,'700'),(206,'850')]:
        p.d.text(p.pt(x,22),txt,font=font('mono',16*p.s),fill=K,anchor='lt')
    pos=13+222*E((f-108)/23)
    if 108<=f<134:
        p.line([(pos,76),(pos+13,20)],G,2)
        p.poly([(pos-4,79),(pos+4,79),(pos,74)],K)
    width=max(1,round(248*n))
    m=p.finish().crop((0,0,width,96))
    im.paste(m,(600,67),m)
    ImageDraw.Draw(im).line((600+width,80,600+width,151),K,2)

@lru_cache(None)
def trace_plate():
    p=Plate(335,90)
    env=cache_trace()
    x=np.arange(316)
    v=np.interp(x,np.arange(158)*2,env)
    sm=np.convolve(v,np.hanning(19)/9,mode='same')
    center=44+np.sin(x/37)*3
    for side in (-1,1):
        for n in range(6):
            yy=center+side*(7*v+sm*(3+n*4)+n*1.8+(n+1)*.85*np.sin(x/13+n*.27))
            p.line(list(zip(x+5,yy)),D if n in (1,5) else '#9687B8',.9)
    for i,val in enumerate(env):
        y=center[2*i]
        p.line([(5+2*i,y-7*val),(5+2*i,y+7*val)],V if i%2==0 else D,1)
        if not i%13:p.line([(5+i*2,78),(5+i*2,82)],K)
    return p.finish()

def envelope(im,f):
    if not 111<=f<177:return
    extent=round(320*E((f-110)/14)*(1-E((f-164)/13)))
    if not extent:return
    img=trace_plate().crop((0,0,extent,90))
    im.paste(img,(861,506),img)
    if 124<=f<=163:
        x=866+round(314*E((f-124)/39))
        d=ImageDraw.Draw(im)
        d.line((x,517,x,583),K,2)
        d.rectangle((x-3,515,x+3,521),G,K)


@lru_cache(None)
def substrate():
    # One paper, indexed in sheet coordinates. Keep fibres below type contrast.
    rng=np.random.default_rng(3104)
    pulp=cv.resize(rng.normal(0,1.25,(90,80)).astype('f'),(1280,720),interpolation=cv.INTER_CUBIC)
    silk=rng.normal(0,1,(720,1280)).astype('f')
    pulp+=cv.GaussianBlur(silk,(15,3),3)*3
    for _ in range(2650):
        x,y=rng.integers(0,1280),rng.integers(0,720)
        cv.line(pulp,(x,y),(x+rng.integers(3,13),y+rng.integers(-2,3)),float(rng.uniform(-5,4)),1)
    return np.clip(pulp,-5,5).round().astype('int16')

def letterpress(image,f):
    if f<7 or f>=203:return
    blend=min(E((f-7)/8),1-E((f-193)/10))
    a=np.asarray(image).astype('int16')
    a+=(substrate()*blend).round().astype('int16')[:,:,None]
    # Ink flecks and a limited capillary spread in the title rail.
    if 20<=f<190:
        area=a[288:402,92:1184]
        mask=(area[:,:,0]<65)&(area[:,:,1]<65)
        finish.impression(area,mask)
        bleed=cv.dilate(mask.astype('uint8'),np.ones((3,3),'uint8')).astype(bool)&~mask
        n=substrate()[288:402,92:1184]
        area[mask]+=np.clip((n[mask]+1)*2,0,11)[:,None]
        area[bleed]-=np.maximum(0,9+3*n[bleed])[:,None]
    image.paste(Image.fromarray(np.clip(a,1,255).astype('uint8')))

@lru_cache(None)
def foil():
    y,x=np.mgrid[:104,:169]
    rng=np.random.default_rng(421)
    sheen=18*np.exp(-((x+.47*y-54)/22)**2)+9*np.exp(-((x+.47*y-165)/6)**2)
    foil=np.array([244,181,62])+sheen[:,:,None]*[.5,1,1.6]+rng.normal(0,2.1,x.shape)[:,:,None]
    foil[0:2,:,:]+=24
    foil[:,0,:]+=22
    foil[-2:,:,:]-=23
    foil[:,-2:,:]-=14
    return Image.fromarray(np.clip(foil,1,255).astype('uint8'))

def jaw(im,f,s):
    force=(46,26,9,-3,2,0)[min(5,f-85)]
    error=round(7*E((f-112)/12)*(1-E((f-134)/3)))
    for a in (-1,1):
        x=991+a*(90+force+round(147*s))+error
        y=343+a*(67+round(66*s))
        extent=1-E((f-194)/5)
        p=Plate(130,89)
        for j,c,w in [(4,N,14),(0,K,15),(0,G,13),(-4,H,2)]:
            p.line([(15+94*extent+j,16+j),(15+j,16+j),(15+j,16+51*extent+j)],c,w)
        for i in range(round(15*extent)):
            px=17+6*i
            p.line([(px,10),(px,19 if i%5==0 else 15)],K,1)
        rivet(p,15,16,4.6)
        tile=p.finish()
        if a==1:tile=tile.transpose(Image.Transpose.ROTATE_180)
        im.paste(tile,(x-15 if a==-1 else x-114,y-16 if a==-1 else y-72),tile)

def graticule(im,f,project):
    p=Plate(800,800,scale=2)
    for i in range(-80,90,10):
        for k in (0,1):
            span=round(90*(1-E((f-190-(80-abs(i))/16-k)/6)))
            if not span:continue
            p.line([project(i,j) if k else project(j,i) for j in range(-span,span+1)],D if i%30==0 else L,1.6 if i==0 else 1.1 if i%30==0 else .7)
    for j,r in enumerate([340,346,351,377,381]):
        s=E((f-190-j)/7)
        if s<1:p.arc(400,400,r,284 if j==4 else 160+180*s,350-66*s if j==4 else 520-180*s,V if j==4 else D if j%2==0 else L,8 if j==4 else 1.6)
    for i in range(160,160+int(360*(1-E((f-189)/7)))):
        a=i*pi/180
        p.line([(400+r*cos(a),400+r*sin(a)) for r in (354,354+(12 if i%30==0 else 7 if i%10==0 else 3))],K,1.4 if i%30==0 else .7)
    for lon,lat,text in [(14,60,'60°'),(45,-30,'30°')]:
        x,y=project(lon,lat)
        p.box(x-17,y-10,x+18,y+10,W)
        p.d.text(p.pt(x,y),text,font=font('mono',16*p.s),fill=D,anchor='mm')
    p.put(im,0,0)


import finish
