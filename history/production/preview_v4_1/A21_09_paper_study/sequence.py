"""IX-P1. Input frames are global and inclusive. This module never writes to other cuts."""
from pathlib import Path
import sys, math, json, numpy as np, cv2 as cv
from PIL import Image as I, ImageDraw
from functools import lru_cache
from math import sin,cos,pi
D=Path(__file__).resolve().parent; C=D/'local'
A=D.parent/'A21_memory';sys.path.insert(0,str(A))
import make as m
from late import scene as sc
from disperse import memory
cv.setNumThreads(1)
q=sc.q;L=I.Resampling.LANCZOS
INK='#222238';V='#67428b';LINE='#98899a'
def ink(d,x,y,t,s,c=INK,anchor='mm'):d.text((x,y),t,font=sc.font(s),fill=c,anchor=anchor)
def three(f):
    return 1+sum(f>=k for k in [8307,8331,8339])
@lru_cache(4)
def layer(k):
    a=sc.art(f'95/cache/K{k}under.png').copy()
    sc.patch(a,[(780,249),(837,300),(888,310),(857,366),(851,436),(786,379),(738,372),(782,320)],628,0,.98,-.13)
    return sc.trimwhite(a).resize((684,684),L)
@lru_cache(48)
def composite(f):
    k=three(f)
    plate=layer(k)
    sc.support['late']={'pet':lambda n,w:plate if n=='K1under' and w==684 else sc.pet(n,w)}
    z=sc.clear();sc.support['dog'](z,f)
    return z.crop((443,28,1127,712))
def sitter(f):
    k=three(f)
    a=composite(min(f,8359))
    dy=round(3*q(f,8296,8308)-8*q(f,8321,8335)+4*q(f,8337,8345)+1.7*sin(pi*q(f,8346,8359)))
    dx=round(-2*q(f,8296,8311)+2*q(f,8320,8345))
    if dy or dx:
        yy,xx=np.mgrid[:410,:684].astype('f')
        w=np.clip((386-yy)/73,0,1);w=w*w*(3-2*w)
        z=cv.remap(np.asarray(a.convert('RGBa')),xx-dx*w,yy-dy*w,cv.INTER_CUBIC)
        a=a.copy();a.paste(I.fromarray(z,'RGBa').convert('RGBA'))
    face=[(0,0),(1,2),(2,-2),(2,-2)][k-1]
    px=958+round(.88*(dx+face[0]-2))
    py=337+round(.88*(dy+face[1]+3))
    z=sc.clear();sc.put(z,a.resize((608,608),L),558,173)
    # Set the brow/cheek registration of the four exposures around a continuous rise.
    # The drawing itself changes expression. Register only its vertical eye line.
    shift=-8.7*q(f,8323,8331)+17.4*(f>=8331)-11.7*q(f,8331,8339)+6*(f>=8339)-3*q(f,8339,8346)
    if abs(shift)>0.01:
        yy,xx=np.mgrid[333:509,738:980].astype('f')
        d=np.clip((116-np.abs(xx-867))/50,0,1)*np.clip((86-np.abs(yy-421))/47,0,1)
        d=d*d*(3-2*d)
        a=z.crop((738,316,980,529))
        m0=cv.remap(np.asarray(a.convert('RGBa')),xx-738,yy-316-shift*d,cv.INTER_CUBIC)
        z.paste(I.fromarray(m0,'RGBa').convert('RGBA'),(738,333))
    # Each cel needs a solid backing for the whole 5 x 88 caret. Enlarge the
    # near-side coiled hair only; the ear, moving eyes and pin stay registered.
    yy,xx=np.mgrid[230:455,944:1070].astype('f')
    kx=np.clip((71-np.abs(xx-998))/37,0,1)
    ky=np.clip((107-np.abs(yy-342))/49,0,1)
    w=kx*ky;w=w*w*(3-2*w)
    u=z.crop((944,230,1070,455))
    rr=np.asarray(u)[26:190,49:54,-1].min(axis=1)
    rows=np.nonzero(rr>249)[0]+256
    group=max(np.split(rows,np.nonzero(np.diff(rows)!=1)[0]+1),key=len)
    target=(float(group[0])+float(group[-1]))*.5
    step=(len(group)-6)/88
    bun=cv.remap(np.asarray(u.convert('RGBa')),xx-944-(xx-979)*.115*w,yy-230+((target-342)-(yy-342)*(1-step))*w,cv.INTER_CUBIC)
    z.paste(I.fromarray(bun,'RGBa').convert('RGBA'),(944,230))
    assert np.min(np.asarray(z.crop((993,298,998,386)))[:,:,3])>=250,f
    return z,(px,py)
@lru_cache(1)
def paper():
    a=next(m.frames(A.parent/'A20_R1'/'opening_0_97.mkv',0,0))
    a.paste(a.crop((0,32,1280,62)),(0,0))
    a.paste(a.crop((1001,296,1013,389)),(989,296))
    return a
@lru_cache(128)
def plate(key):return I.open(C/(key+'.png')).convert('RGBA')
@lru_cache(1)
def grid():
    a=paper().copy();p=ImageDraw.Draw(a,'RGBA')
    for x in range(0,1280,40):p.line((x,0,x,720),(65,57,81,23))
    for y in range(0,720,40):p.line((0,y,1280,y),(65,57,81,23))
    for y in [260,420]:
        p.line((60,y,1180,y),(54,52,61,85))
        for x in range(60,1181,10):
            h=10 if x%40==0 else 4
            p.line((x,y,x,y+(h if y==260 else -h)),(53,45,72,77))
    return a
def framing(b,f,t):
    d=ImageDraw.Draw(b,'RGBA')
    for x,j in [(52,1),(1228,-1)]:
        for y,i in [(144,1),(650,-1)]:
            d.line((x+j*29,y,x,y,x,y+i*28),INK,3)
    for i in range(55):
        y=178+8*i
        for x,j in [(36,1),(1244,-1)]:d.line((x,y,x+j*(12 if i%5==0 else 5),y),(54,48,74,135))
    for x in [62,1218]:
        d.ellipse((x-3,160,x+3,166),outline=V,width=1)
    for x in range(84,1200,8):
        d.line((x,641,x,641+(6 if (x-84)%40==0 else 2)),(81,73,84,95))
    d.line((84,641,1196,641),(81,73,84,90))
    for i in range(9):
        x=77+i*21;d.rectangle((x,668,x+13,676),fill=('#8764b5' if i<8 else INK))
    ink(d,277,672,'09 / 09',16,INK,'lm')
def clock(b,f):
    d=ImageDraw.Draw(b,'RGBA')
    t=min(1,(f-8264)/150);sec=44-max(0,(8414-f+29)//30)
    a,e=734,876
    ink(d,806,52,('\u2212%d s' % (44-sec)) if sec<44 else '0 s',19,V)
    ink(d,606,52,'PLAYBACK  /  09',18,V)
    ink(d,606,93,'03:12:'+str(sec),37,V if f>=8414 else INK)
    ink(d,995,52,'LAST_SEEN',18,V)
    ink(d,995,93,'03:12:44',37,INK)
    for j in range(31):
        x=round(a+(e-a)*j/30);h=11 if j%6==0 else 5
        d.line((x,92-h,x,92+h),fill=V if j/30<=t else '#aca3a1',width=2)
    x=round(a+(e-a)*t)
    d.polygon([(x-5,69),(x+5,69),(x,77)],V)
    d.line((x,79,x,104),fill=V,width=3)
    if f>=8414:
        d.line((906,118,1084,118),fill=V,width=3)
        d.line((995,120,995,158),fill=V,width=1)
    for x,sg in [(472,1),(1131,-1)]:
        d.line((x+sg*12,37,x,37,x,117,x+sg*12,117),INK,2)
def radial(b,f,t):
    if f<8378:return
    a=I.new('RGBA',(540*3,500*3));p=ImageDraw.Draw(a)
    x=263;y=250
    def point(r,i):
        j=i*pi/180
        return (round(3*(x+r*cos(j))),round(3*(y+r*sin(j))))
    for i in range(-90,-90+round(360*t),2):
        p.line((point(226,i),point(226+(10 if i%30==0 else 4),i)),(89,68,130,140),2)
    u=q(f,8403,8414)
    if u>0:
        for r,alpha in [(182,192),(144,210),(132,210)]:
            p.arc(((x-r)*3,(y-r)*3,(x+r)*3,(y+r)*3),270-u*67,270+u*67,(78,54,122,alpha),4)
        for j in range(-round(67*u),round(67*u)+1):
            p.line((point(153,j+270),point(153+(12 if j%30==0 else 7 if j%10==0 else 3),j+270)),(35,32,53,230),2)
    sc.put(b,a.resize((540,500),L),728,92)
yy,xx=np.ogrid[:720,:1280]
def field(f,mode):
    t=q(f,8377,8406);k=.19+.81*t
    b=I.blend(paper(),grid(),k).convert('RGBA')
    u=q(f,8273,8306)
    dim=round(420+93*u+274*t)
    sphere=plate('g'+str(round(40+10*u+23*t))).resize((dim,dim),L)
    g=I.new('RGBA',b.size)
    sc.put(g,sphere,round(232-dim/2),round(397-56*t-dim/2))
    a=np.asarray(g.getchannel('A')).astype('f')
    a*=np.clip((yy-114)/54,0,1)*np.clip((694-yy)/70,0,1)*(.36+.49*t)
    a*=1-.91*np.clip((xx-395)/75,0,1)*np.clip((81-abs(yy-342))/17,0,1)*t
    g.putalpha(I.fromarray(a.astype('uint8')));b.alpha_composite(g)
    framing(b,f,t)
    if f<8381:
        a=I.new('RGBA',b.size);d=ImageDraw.Draw(a)
        k=1-q(f,8360,8381)
        d.rectangle((545,144,1202,719),fill=(255,250,239,round(99*k)))
        for x,j in [(545,1),(1202,-1)]:
            d.line((x,719,x,144,x+j*36,144),fill=(73,56,88,round(k*108)),width=1)
        for j in range(3):
            d.arc((620-j*7,182-j*7,1110+j*7,672+j*7),193,348,(115,85,42,round([76,164,97][j]*k)),1)
        for j in range(183,358,3):
            h=j*pi/180
            def p(r):return (865+r*cos(h),427+r*sin(h))
            d.line([p(252),p(252+(14 if j%15==0 else 5))],(119,87,45,round(k*172)),2 if j%15==0 else 1)
        b.alpha_composite(a)
    radial(b,f,t)
    if f>=8391 and mode=='B':
        rate=[35,41,46,52,59,65,68]
        j=max(i for i,s in enumerate([8391,8394,8397,8400,8403,8406,8410]) if f>=s)
        n=min(71,rate[j]+(f-[8391,8394,8397,8400,8403,8406,8410][j]))
        im=plate('t'+str(n))
        sc.put(b,im.crop((476,287,805,394)),476,287)
        ImageDraw.Draw(b).line((478,394,min(803,478+round((f-8390)*16.25)),394),fill=LINE)
    if f>=8414:sc.put(b,plate('t73').crop((815,264,1174,414)),815,264)
    clock(b,f)
    return b
def render(f,mode='B'):
    b=field(f,mode)
    z,s=sitter(f) if f<8379 else (sc.clear(),(958,337))
    # Underlay the original caret once the opaque hair is in place. During
    # entry it stays clipped, during departure it is revealed by the last cells.
    if 8285<=f<8360:
        ImageDraw.Draw(b).rectangle((993,298,997,385),fill=(156,106,247))
    memory(b,z,f,9,s,(995,342),68)
    pup=plate('p'+str(min(8359,f)))
    sc.put(b,pup,0,230)
    if f<=8343:sc.lyrics(b,f,[(8279,'If'),(8316,"you're"),(8323,'a'),(8328,'dog')])
    elif f<=8409:sc.lyrics(b,f,[(8366,'A'),(8372,'little'),(8386,'puppy')])
    elif f>=8418:
        d=ImageDraw.Draw(b);ink(d,66,73,'Going',32,INK,'lm')
        d.rectangle((52,59,56,90),fill='#366967')
        d.rectangle((66,94,161,98),fill='#366967')
        d.rectangle((172,93,174,98),fill='#366967')
    return I.fromarray(np.maximum(np.asarray(b.convert('RGB')),np.uint8([12,10,24])))
