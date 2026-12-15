import plates
import optics
from PIL import Image, ImageDraw, ImageOps
from functools import lru_cache
from math import *
import numpy as np
import shot_i1b as b
K,V,G,W='#20242E','#9D6BFF','#F5B841','#EFECE6'
L,D='#aca6b0','#71619c'
def t(x):return max(0,min(1,x))
def smooth(x):return t(x)**2*(3-2*t(x))
def ring(d,x,y,r,c,w=1,fill=None):
    d.ellipse((x-r,y-r,x+r,y+r),fill,c,w)
def cross(d,x,y,r,c):
    d.line((x-r,y,x+r,y),c);d.line((x,y-r,x,y+r),c)
def ticks(d,x,y,r,n,c,start=0,end=360):
    for i in range(start,end):
        if i%n:continue
        a=radians(i)
        p=lambda u:(x+u*cos(a),y+u*sin(a))
        d.line([p(r),p(r+(13 if i%30==0 else 7 if i%10==0 else 3))],c,2 if i%30==0 else 1)
def rose(d,x,y,r,c,n=13):
    a=np.linspace(0,2*pi,660)
    for j in range(n):
        h=r*(.82+.15*np.sin(16*a+j*.26))
        d.line(list(zip(x+h*np.cos(a),y+h*np.sin(a))),c)
@lru_cache(None)
def globe():
    im=Image.new('RGBA',(800,800))
    d=ImageDraw.Draw(im)
    # oblique orthographic graticule
    def p(u,v):
        x=340*sin(radians(u))*cos(radians(v));y=-340*sin(radians(v))
        return (400+.94*x+.341*y,400-.341*x+.94*y)
    ring(d,400,400,340,'#e3dfd9',2,'#e3dfd9')
    land=Image.new('1',im.size)
    for poly in [
    [(-89,36),(-66,36),(-52,32),(-40,31),(-35,15),(-23,12),(-30,2),(-36,-6),(-34,-15),(-42,-25),(-47,-35),(-55,-34),(-61,-19),(-60,-8),(-68,4),(-84,5),(-90,12)],
    [(-90,43),(-77,45),(-80,52),(-66,55),(-75,62),(-44,71),(-31,66),(-21,72),(-5,69),(6,76),(31,72),(44,70),(58,73),(87,68),(79,56),(54,57),(66,48),(52,44),(50,35),(43,42),(34,38),(38,30),(28,21),(17,20),(22,10),(17,8),(9,19),(3,22),(-9,7),(-19,24),(-32,26),(-31,15),(-41,12),(-52,29),(-57,36),(-65,41),(-67,36),(-73,43)],
    [(22,-12),(39,-18),(49,-12),(58,-21),(78,-26),(69,-38),(51,-39),(42,-32),(25,-34)],[(13,3),(22,-4),(35,-6),(37,1),(29,7),(22,1)],[(51,31),(58,39),(62,45),(61,34)], [(-35,-12),(-38,-24),(-34,-23),(-31,-14)]]:
        pts=[]
        for one,two in zip(poly,poly[1:]+poly[:1]):
            for j in range(8):
                w=j/8
                a,c=[m*(1-w)+n*w for m,n in zip(one,two)]
                pts.append(p(a+sin(j*pi/8)*sin(a*3+c)*1.4,c+sin(j*pi/8)*cos(c*2-a)*.9))
        ImageDraw.Draw(land).polygon(pts,1);d.line(pts+[pts[0]],D)
    return plates.globe_print(land)
import cv2 as cv
from PIL import ImageFilter,ImageChops

@lru_cache(None)
def field():
    y,x=np.mgrid[-400:400,-400:400].astype('f')
    u=.94*x-.341*y;v=.341*x+.94*y
    depth=np.sqrt(np.maximum(0,340**2-u*u-v*v))
    return x,y,u,v,depth

def orbit(a,r=98):
    x=425*np.cos(a);y=r*np.sin(a)
    return 400+.85*x+.526*y,400-.526*x+.85*y

def planet(f):
    x,y,u,v,depth=field()
    theta=radians(max(0,min(f,189)-60)*.085)
    dx=(cos(theta)-1)*u+sin(theta)*depth
    ar=cv.remap(np.asarray(globe()),400+x+.94*dx,400+y-.341*dx,cv.INTER_LINEAR)
    im=Image.fromarray(ar)
    d=ImageDraw.Draw(im)
    def p(a,h):
        xx=340*sin(radians(a))*cos(radians(h));yy=-340*sin(radians(h))
        return (400+.94*xx+.341*yy,400-.341*xx+.94*yy)
    plates.graticule(im,f,p)
    im=plates.iris_shut(im,f)
    plates.paths(im,f)
    return im

@lru_cache(None)
def specimen():
    mask=Image.new('L',(760,450))
    b.text(ImageDraw.Draw(mask),8,210,'yo',532,255)
    return mask

def lens(f):
    plate=Image.new('RGB',(168,168),W);q=ImageDraw.Draw(plate)
    for j in range(0,168,8):
        for i in range(0,168,8):
            ring(q,i+(j%16)//4,j,1,D,1,D)
    x=round(32+292*smooth((f-98)/13)+32*smooth((f-111)/13))
    y=round(118+44*smooth((f-111)/13))
    mask=specimen().crop((x,y,x+168,y+168))
    drift=smooth((f-111)/13)*(1-smooth((f-134)/4))
    ink=smooth((151-f)/13)
    for color,offset in [(D,round(19*drift)),(G,6),(K,0)]:
        mm=Image.new('L',mask.size)
        mm.paste(mask,(offset,offset//2))
        plate.paste(color,(0,0,168,168),mm.point(lambda c:int(c*ink)))
    for i in range(20,168,32):q.line((i,0,i,168),L);q.line((0,i,168,i),L)
    cross(q,84,84,18,V)
    plate=optics.micro(plate,min(f,189))
    return plates.glass(plate,f)

def instrument(im,f):
    d=ImageDraw.Draw(im)
    s=smooth((f-189)/10)
    if f>=85 and s<1:
        plates.jaw(im,f,s)
        error=round(7*smooth((f-112)/12)*(1-smooth((f-134)/3)))
        if f<190:d.rectangle((910+error,294,1077+error,398),'#c79959')
    plates.strip(im,f)
    plates.envelope(im,f)
    plates.arm(im,f,lens)
    if 177<=f<190:
        for a in [-1,1]:
            x=991+a*(68+round(33*(1-smooth((f-177)/4))))
            d.polygon([(x-7,241),(x+7,241),(x,251)],K)


def poster(im,f,probe):
    if f<2 or f>=203:return
    d=ImageDraw.Draw(im)
    fold=smooth((203-f)/13)
    z=smooth((f-22)/46)
    if z and fold:
        h=max(2,round(800*z));w=max(2,round(800*z))
        g=planet(f) if h==w==800 else planet(f).resize((w,h),Image.Resampling.LANCZOS)
        x=round(181+55*z)-w//2;y=340-h//2
        before=im.copy()
        im.paste(g,(x,y),g)
        # unprinted strips for movable type and latent records
        for a,c,e,h0,alpha in [(60,277,1200,405,.91),(86,447,433,551,.96),(0,0,1280,73,.95),(85,176,669,245,.97),(0,627,1280,680,.93)]:
            if c==447 and f>135:continue
            box=(a,c,e,h0)
            mask=Image.new("L",(e-a,h0-c),0)
            ImageDraw.Draw(mask).rounded_rectangle((2,2,e-a-2,h0-c-2),10,round(255*alpha))
            im.paste(before.crop(box),(a,c),mask.filter(ImageFilter.GaussianBlur(4)))


    if probe and probe>0:
        for y in (441,557):
            d.line((probe-23,y,probe+23,y),V,2);cross(d,probe,y,6,K)
    if f>=190:
        for j in range(6):
            for sign in [-1,1]:
                h=(168-j*6)*fold
                d.line([(590,340+h*sign),(790,340+sign*h*.55),(991,340)],L)
        instrument(im,f)
        return
    for x,s in [(57,1),(1223,-1)]:
        for y,r in [(91,1),(606,-1)]:
            u=min(34,(f-2)*4)*fold
            d.line([(x+s*u,y),(x,y),(x,y+r*u)],K,3)
        for i in range(min(101,f*7)):
            y=round(340+(99+4*i-340)*fold)
            d.line((x-9*s,y,x-s*(19 if i%10==0 else 13),y),K)
    ticks(d,991,340,229,2,D,-160,-160+int(320*t((f-4)/16)*fold))
    for i in range(min(12,max(0,f-5))):
        x=872+i*24;c=[K,V,G][i//4]
        y=round(340-230*fold)
        if i%4==0:d.rectangle((x,y,x+21,y+22),c)
        else:
            for j in range(0,21,5):
                for k in range(0,21,5):d.rectangle((x+j,y+k,x+j+3-i%4,y+k+3-i%4),c)
    if f>=12:
        for i,c in enumerate((K,V,G)):ring(d,1188+i*2,round(340-219*fold),14,c,2)
    if f>=190:return
    if f>=20:
        c=D if f<69 else L
        d.line([(94,300),(127,389),(158,300)],c)
        d.arc((103,361,151,409),250,290,c,2)
        if f>=22:
            ring(d,181,345,29,c);cross(d,181,345,39,c)
            d.line((151,290,151,402),c)
        if f>=26:
            d.line((276,299,276,386),c)
            for y in (299,386):d.line((264,y,289,y),c)
        for i in range(sum(f>=k for k in (20,22,24,26,29,33,34,35,41,46,52,59,65))):
            x=100+i*54;d.line((x,390,x,398),c);d.line((x,394,x+54,394),c)
    if f>=72:
        s=smooth((f-72)/13)
        for y,r in [(165,1),(515,-1)]:
            for i in range(6):d.line((585,y+i*6,991,y+(175-i*6)*r*s),L)
        for r in (131,143,181):d.arc((991-r,340-r,991+r,340+r),202,338,D,2)
        ticks(d,991,340,148,2,K,204,337)
    if 7<=f<190:
        d.rectangle((1061,184,1167,217),'#e2ddd3')
    instrument(im,f)

@lru_cache(None)
def billprint():
    im=Image.new('RGBA',(718,366),W);d=ImageDraw.Draw(im)
    for i in range(54):
        d.line([(x,round(180+64*sin(x/54+i*.065)+27*sin(x/26-i*.07)+i*.85)) for x in range(0,718,2)],'#c9bbdf' if i%3 else '#ad93df')
    for y in (12,349):
        for j in range(10):d.line([(x,y+6*sin(x/8+j*.45)) for x in range(717)],D)
    for x in (0,702):
        for y in range(0,365,6):d.rectangle((x,y,x+14,y+3),V if y%12 else K)
    under=im.crop((213,141,702,207))
    im.paste(Image.blend(under,Image.new('RGBA',under.size,W),.74),(213,141))

    d.rectangle((215,265,699,290),W)
    d.line((216,266,699,266),L)
    for x in range(232,514,4):
        d.rectangle((x,269,x+x**2%7%3,282),K)
    b.text(d,531,277,'04  /  0307',16,K,2)
    for y in (42,225):
        for x in range(635,696,6):ring(d,x,y,2,G,1,G)
    d.rectangle((211,25,698,80),'#f8f6f2')
    d.rectangle((211,207,698,264),'#f8f6f2')
    for x in [5,711]:
        for y in [16,183,349]:ring(d,x,y,6,K,1,W)
    return im
def bill(im,f):
    a=billprint().copy()
    a.paste(plates.ribbon(f<334),(211,143))
    a=plates.separate(a,f)
    # Keep printed status lines on clean stock, even when the colour plate slips.
    d=ImageDraw.Draw(a)
    d.rectangle((211,25,698,80),'#f8f6f2')
    d.rectangle((211,207,698,264),'#f8f6f2')
    im.paste(a,(54,223))
    if f<334:
        for x in (58,761):
            d0=ImageDraw.Draw(im)
            for y in range(245,540,12):d0.rectangle((x,y,x+5,y+5),G)
    plates.press(im,f)

def rays(d,f):
    if f>=355:return
    for i in range(0,360,2):
        a=radians(i);r=min(93/(abs(cos(a))+.001),137/(abs(sin(a))+.001))
        d.line((160,382,160+r*cos(a),382+r*sin(a)),G if i%6 else D,2)
def withdraw(im,f,y,av):
    if f<355:return
    ar=np.array(im)
    for i,c in [(357,G),(359,V),(363,K)]:
        if f>=i:
            mask=np.all(ar[:,:,:3]==bytes_rgb(c),axis=2)
            ar[mask,:3]=bytes_rgb(W if c!=K else '#918b85')
    im.paste(Image.fromarray(ar))
    im.paste(av,(160-av.width//2,y),av)
def bytes_rgb(c):return list(bytes.fromhex(c[1:]))
def query(im,f):
    d=ImageDraw.Draw(im)
    # Everything in this layer is confined below the two result rows.
    for j in range(3):
        x=82+12*j
        d.rectangle((x,481+j*6,x+204,562+j*6),W,K,2)
    m=Image.new('RGBA',(70,76))
    b.text(ImageDraw.Draw(m),4,26,'y',80,K)
    for i in range(14):
        r=smooth((f-229-i*.32)/7)
        x=round(179+5*i+(119+13*i-179-5*i)*r)
        if r<1:
            strip=m.crop((5*i,0,5*i+5,76))
            im.paste(strip,(x,496),strip)
        if r>.1:
            h=round(29*r)
            d.rectangle((x,534-h,x+3+i%4,534+h),D if i%3 else K)
    if f>=242:
        a=smooth((f-242)/9)
        x=round(347+93*a);y=round(527-14*sin(pi*a))
        for j in range(11):
            start=-75+j*30
            d.arc((394,482,486,574),start,start+24,V if j<round(11*a) else L,10)
        ring(d,440,528,33,K,2)
        m=Image.new('RGBA',(66,66))
        b.text(ImageDraw.Draw(m),7,26,'o',78,K)
        m=m.rotate(-360*a,Image.Resampling.BICUBIC)
        im.paste(m,(x-33,y-33),m)
    if f>=255:
        a=smooth((f-255)/8)
        for i in range(5):
            l=536+i*10;u=480+i*7
            d.line([(620,u),(l,u),(l,1056-u),(1268-l,1056-u),(1268-l,u),(648,u)],D if i%2 else K,2)
        m=Image.new('RGBA',(64,66))
        b.text(ImageDraw.Draw(m),6,26,'u',78,V)
        c=cos(pi*a)
        if c<0:m=ImageOps.mirror(m)
        w=max(2,round(64*abs(c)))
        m=m.resize((w,66),Image.Resampling.LANCZOS)
        im.paste(m,(634-w//2,495),m)

@lru_cache(None)
def zero():
    # Print the tilted graticule inside an annulus, leaving the counter uninked.
    im=Image.new('RGBA',(290,377))
    d=ImageDraw.Draw(im)
    outer=(2,-40,286,416);inner=(48,28,230,348)
    d.ellipse(outer,'#d3c9e6')
    def p(a,h):
        xx=170*sin(radians(a))*cos(radians(h));yy=-179*sin(radians(h))
        return 139+.94*xx+.341*yy,188+1.37*(-.341*xx+.94*yy)
    for i in range(-80,90,10):
        for k in (0,1):
            d.line([p(i,j) if k else p(j,i) for j in range(-90,91)],D if i%30 else K,2 if i%30==0 else 1)
    mask=Image.new('L',im.size);ImageDraw.Draw(mask).ellipse(outer,255)
    im.putalpha(mask)
    d.ellipse(outer,outline=K,width=6)
    d.ellipse((14,-20,274,396),outline=V,width=8)
    d.ellipse(inner,(0,0,0,0),K,5)
    for j in range(2):
        x,y=orbit(np.linspace(0,2*pi,700),98+j*9)
        d.line(list(zip(139+(x-400)*.47,188+(y-400)*.56)),V if not j else D,3 if not j else 1)
    return im


def system(im,f):
    d=ImageDraw.Draw(im)
    if 229<=f<265:query(im,f)
    if 355<=f<385:
        d.rectangle((70,251,249,516),'#e9e5de')
    if 370<=f<420:
        m=zero()
        if f>382:
            # Remove the orbit in 18px print cells. No moving dot at the timecode.
            m=m.copy()
            alpha=m.getchannel('A')
            cut=ImageDraw.Draw(alpha)
            for y in range(0,m.height,18):
                for x in range(0,m.width,18):
                    phase=.5*x/m.width+.39*y/m.height+.11*((x//18*11+y//18*7)%17)/16
                    if (f-382)/36>=phase:cut.rectangle((x,y,x+17,y+17),0)
            m.putalpha(alpha)
        im.paste(m,(480,224),m)
def mount(im,f):
    if f>=425:return
    d=ImageDraw.Draw(im)
    for x,u,start in [(32,792,213),(816,1248,215)]:
        if f<start:continue
        if f-start<2:
            box=(x+3,48,u-2,621)
            ink=im.crop(box)
            d.rectangle((x+3,48,u-3,620),W if f>start else '#e2ddd3',D,2)
            for y in [75,100,155,219,590]:d.line((x+5,y,u-5,y),D)
            for a in [x+14,u-14]:cross(d,a,62,11,K)
            im.paste(Image.blend(im.crop(box),ink,.52 if f==start else .78),box[:2])
        else:
            for a in range(u-114,u-92,6):d.line((a,49,a-9,70),D,2)
        for a in (x,u):
            for y in (88,598):
                d.rectangle((a-6,y-12,a+6,y+13),K)
                d.rectangle((a-6,y-14,a+5,y+10),W,K)
                ring(d,a,y,4,K,1,V)
                d.line((a-3,y+2,a+3,y-2),W)



import finish
