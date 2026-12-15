"""53 / I-2b. Independent global-frame renderer. No working directory assumptions."""
from pathlib import Path
import csv, hashlib, math, subprocess as sp, random, json
from functools import lru_cache
import numpy as np
from PIL import Image as I, ImageDraw, ImageFont, ImageChops
D=Path(__file__).resolve().parent
P=D.parents[1]
import finish_v4_1 as fx
A=fx.A
song=P.parent/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
N,G,V,W,S='#191e30','#f8b640','#9359eb','#efece6','#687496'
size=(1280,720)
def blank(): return I.new('RGBA',size)
draw=ImageDraw.Draw
@lru_cache(None)
def font(sz): return ImageFont.truetype(str(P/'fonts/NotoSansMono-Bold.ttf'),sz)
def label(d,pos,t,sz=18,c=N,anchor='mm'):
    d.text(pos,t,c,font(sz),anchor=anchor)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def step(n): return math.ceil((n*2//5)*2.5)
def ring(x,y,w,h): return (x-w,y-h,x+w,y+h)
def cross(d,x,y,c=S,r=7):
    d.line((x-r,y,x+r,y),c);d.line((x,y-r,x,y+r),c)
rng=np.random.default_rng(53)
def paper(w,h,col):
    return I.fromarray((rng.normal(0,2,(h,w,1))+np.array(col)).astype('uint8'))
base=fx.paper
layers={k:I.open(A/f'A_hover_{k}.png').convert('RGBA') for k in json.loads((A/'map.json').read_text())['back_to_front']}
arm=I.new('RGBA',(1280,1024))
for k,l in layers.items():
    if k!='hair':arm.alpha_composite(l)
assert np.array_equal(np.asarray(arm),np.asarray(I.open(A/'A_hover_bare.png')))
hair=layers['hair']
finger=layers['hand'].getchannel('A')
@lru_cache(12)
def stock(w):
    return [i.resize((w,round(w*.8)),I.Resampling.LANCZOS) for i in (arm,hair)]
def hand(tx,ty,w,lag=0,ledge=False):
    x,y=tx-round(602*w/640),ty-round(51*w/640)
    a,h=stock(w)
    b=blank();b.alpha_composite(a,(x,y))
    if ledge:
        # Expose the cuff through a real bevel on a short ruled tear-off ticket.
        # At half size left sleeve edge is x=340 and bottom y=672.
        c=round(tx-ty-w)
        l=round(tx-.78*w);r=round(tx-.405*w)
        # line y=x-c, retain the upper side only
        m=I.new('L',size);ID=draw(m)
        ID.polygon([(0,0),(1280,0),(1280,720),(720+c,720),(0,-c)],255)
        b.putalpha(ImageChops.darker(m,b.getchannel('A')))
        d=draw(b)
        def pt(u,z=0):return (u,u-c+z)
        d.polygon([pt(l,2),pt(r,2),pt(r-12,28),pt(l-12,28)],'#928b7d')
        d.polygon([pt(l,0),pt(r,0),pt(r-12,24),pt(l-12,24)],'#f7f2e8',N)
        d.line((pt(l),pt(r)),N,3);d.line((pt(l,3),pt(r,3)),G,2)
        for j,u in enumerate(range(l+2,r,5)):
            q=8 if j%5==0 else 4
            d.line((pt(u,5),pt(u-q,5+2*q)),S)
        for u in (l+4,r-5):d.ellipse(ring(*pt(u-6,14),3,3),N)
    b.alpha_composite(h,(x,y+lag))
    return b
def watch(b,x,y,s):
    w=round(2.68*s);h=round(.91*s)
    fx.drop(b,x-w,y-h,w*2,h*2)
    d=draw(b);d.rectangle(ring(x,y,w,h),'#f9f6ef',N,2)
    d.rectangle(ring(x,y,w-4,h-4),outline='#b6ada2')
    for u in (-1,1):
        for v in (-1,1):
            i=x+u*(w-7);j=y+v*(h-7);d.line((i-u*6,j,i,j,i,j-v*5),N,2)
        d.line((x+u*(w-5),y-h//3,x+u*(w-5),y+h//3),G,3)
    fx.text(b,x,y,'03:12:44',s)
def arrow(b,x,y):fx.cursor(b,x,y)
def clip(b,box):
    m=I.new('L',size);draw(m).ellipse(box,255)
    b.putalpha(ImageChops.darker(m,b.getchannel('A')))
def bubble(x,y,r,h,f):
    b=blank()
    # Supersampled elliptical engraved lens, mounted above the card.
    q=3;w=2*r;t=2*h
    yy,xx=np.mgrid[:168,:168]
    glare=np.clip(1-abs(xx+.48*yy-71)/4,0,1)
    glass=fx.ink.optic(np.full((168,168,3),[249,246,238],dtype='f'),glare,98+min(30,max(0,f-680)*.7))
    plate=glass.resize((w,t),fx.L).convert('RGBA')
    m=I.new('L',(w*q,t*q));draw(m).ellipse((0,0,w*q-1,t*q-1),255)
    m=m.resize((w,t),fx.L);plate.putalpha(m)
    b.alpha_composite(plate,(x-r,y-h))
    tx,ty=x+round(.04*r-22*ease((182-r)/45)),y-round(.44*h)
    a=hand(tx,ty,round(r*2.12))
    a.putalpha(ImageChops.darker(b.getchannel('A'),a.getchannel('A')))
    b.alpha_composite(a)
    def glassline(d,k):
        for inset,lo,hi,col,th in [(1,0,360,N,3),(8,195,290,V,2),(14,216,247,'white',5),(6,8,83,S,1)]:
            d.arc((inset*k,inset*k,(w-inset)*k,(t-inset)*k),lo,hi,col,k*th)
        for j in range(155,199,3):
            v=math.radians(j);d.line([(k*(r+math.cos(v)*(r-z)),k*(h+math.sin(v)*(h-z))) for z in (4,10 if j%2 else 15)],S,k)
    fx.aa(b,x-r,y-h,w,t,glassline)
    s=max(23,round(r*.145));cx=x+round(.52*r-9*ease((182-r)/45));cy=y+round(.14*h)
    assert not a.getchannel('A').crop(ring(cx,cy,round(2.68*s)+1,round(.91*s)+1)).getbbox(),f
    watch(b,cx,cy,s)
    return b
tile=fx.stock(540,364,(248,245,239),57,2.2)
d=draw(tile)
d.rectangle((0,0,539,363),outline=N,width=3)
d.rectangle((0,0,539,32),N)
label(d,(15,14),'MEMORY  //  06',23,W,'lm')
for x,c in zip((466,490,514),(W,V,G)):d.rectangle((x,11,x+10,21),c)
d.rectangle((13,45,526,350),outline='#c4bfb6')
for x in (34,505):
    for y in (66,329):cross(d,x,y)
    for y in range(129,265,8):d.line((x-5,y,x+5,y),'#aaa8b0')
for i in range(112,433,9):
    d.line((i,53,i+71,309),'#e6e1d9');d.line((i,309,i+71,53),'#ede8e0')
for j in range(48,516,13):d.ellipse((j,333,j+5,338),'#c6bfb4')
for j in range(51,141,3):d.line((j,304,j,325),N,1+(j%4==0))
def ruler(sweep):
    b=I.new('RGBA',(362,208));d=draw(b)
    pts=[(0,0),(361,0),(361,39),(40,39),(40,207),(0,207)]
    d.polygon(pts,G,N,2)
    m=b.getchannel('A')
    b.paste(fx.metal(362,208,85+sweep/17),(0,0),m)
    d.line(pts+[pts[0]],N,2)
    for i in range(45,357,5):
        n=20 if i%50==0 else 12 if i%10==0 else 7
        d.line((i,37-n,i,37),N,2 if n==20 else 1)
        if n==20:label(d,(i,9),str(i//50),13)
    for i in range(45,206,5):d.line((38-(22 if i%25==0 else 11),i,38,i),N)
    d.line((3,205,3,3,358,3),'#fff5b9',2)
    d.ellipse((10,10,30,30),N);d.ellipse((13,13,27,27),'#ffdf8d')
    d.line((16,24,24,16),N,2)
    return b
Y,X=np.ogrid[:674,:1280]
@lru_cache(2)
def moire(a,phase):
    if not a:return base
    # Integrate two straight screens across one pixel.
    def line(q):return np.clip(2.26-abs((q+4)%8-4),0,1)
    l1=line(X);l2=line(X-Y*math.tan(math.radians(a))+phase)
    z=np.array(base)
    z[:674]=(z[:674]-(l1*8+l2*6+9*l1*l2)[:,:,None]*[1,.9,.55]).astype('uint8')
    return I.fromarray(z)
def card(b,f,a,gap,down):
    t=blank()
    x,y=370,194+down
    fx.drop(t,x,y,540,364)
    t.paste(fx.sheen(tile,(f-654)/21),(x,y))
    if f<=680:t.alpha_composite(bubble(640,392,137,137,f))
    if gap!=None:
        r=ruler(20+(min(f,654)-642)*10+step(max(0,f-656))*10)
        t.alpha_composite(r,(x-40-gap,y-40-gap))
        t.alpha_composite(r.transpose(I.Transpose.ROTATE_180),(x+218+gap,y+196+gap))
    if a:t=t.rotate(-a,I.Resampling.BICUBIC,center=(640,376))
    b.paste(t,mask=t)
    if 675<=f<=680:
        d=draw(b);d.rectangle((396,155,606,192),N)
        label(d,(501,172),'ALIGN: 0.00°',25,G)
def scale(b,y,f):
    d=draw(b)
    d.line((299,80,299,584),S,2)
    for j in range(80,585,10):d.line((299,j,321 if j%50==30 else 311,j),S,2)
    if f>=684:d.line((299,80,1049,80),N,2)
    if f>=684:label(d,(299,58),'TOP',24)
    d.polygon([(299,y),(287,y-8),(287,y+8)],N)
    fx.text(b,23,y,'Reach for the top',24,N,False)
def burst(b,f,tx,ty,w):
    t=f-730
    rg=random.Random(53)
    plate=I.new('RGB',size,'white');d=draw(plate)
    for i in range(32):
        ang=i*360/32
        c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        speed=rg.uniform(6,27)
        r=247+t*speed;h=161+t*speed
        end=rg.randint(12,29); span=rg.uniform(5,11); thickness=rg.randint(3,12)
        if t<end:
            dx=round(c*t*5);dy=round(s*t*4)
            d.arc(ring(640+dx,241+dy,r,h),ang,ang+span,N,thickness)
            x=640+r*c;y=241+h*s
            d.line((x,y,x+c*speed*2,y+s*speed*2),N,3)
    if t>=4:
        # Stencil from the actual raised index, printed in two dot pitches.
        for x in range(862,1205,8):
            for y in range(72,311,6):
                if finger.getpixel((x,y))<128 or finger.getpixel((x,y-7))>127:continue
                u=t-4;v=rg.uniform(-1,1)
                px=tx+(x-1204)*w/1280+2+u*rg.uniform(-6,18)
                py=ty+(y-103)*w/1280-5+u*v*12
                r=2
                if u<rg.randint(8,25):d.ellipse(ring(px,py,r,r),V)
        for i in range(16):
            a=i*math.pi/8;r=170+(t-4)*rg.uniform(11,32)
            x=640+1.4*r*math.cos(a);y=240+r*math.sin(a)
            if t<rg.randint(15,29):
                for j in range(-3,4):
                    for k in range(-3,4):
                        if j*j+k*k<18:
                            q=2 if j*j+k*k<5 else 1
                            d.ellipse(ring(x+(j+.5*(k%2))*7,y+k*7,q,q),V)
    if t>=8:
        for i in range(52):
            a=i*math.pi/26;r=rg.uniform(85,305)+(t-8)*rg.uniform(10,35)
            x=700+r*1.65*math.cos(a);y=300+r*math.sin(a)
            q=rg.randint(4,16)
            if t<rg.randint(14,30):
                d.rectangle(ring(x,y,q,q*.46),G)
                if i%2:
                    for j in range(-q,q-5,6):d.line((x+j,y+q*.46,x+j+6,y-q*.46),'white',2)
    b.paste(ImageChops.multiply(b,plate))
    if f<=740:
        d=draw(b);d.rectangle((945,92,1144,129),N)
        fx.text(b,1045,109,'POP! // 0x01',24,W)
def render(f):
    if not 635<=f<=841:raise ValueError(f)
    a=5.2*(1-(step(f-657)+2)/19) if 657<=f<674 else 5.2 if f<657 else 0
    phase=0 if not a else (step(min(f,654)-635)*.61)*a/5.2
    b=moire(a,phase).copy()
    gap=None
    if 642<=f<=653:gap=[190,201,107,43,10][(f-642)*2//5]
    if 654<=f<=680:gap=0
    if 681<=f<=683:gap=85
    if f<695:card(b,f,a,gap,round(510*ease(step(max(0,f-680))/14)))
    ax=ay=tx=ty=cx=cy=r=h=None
    if 681<=f<730:
        p=ease((f-680)/40);q=ease((f-719)/10)
        r=round(137+67*p+43*q);h=round(137+67*p-43*q)
        y=round(392-108*p-43*q)
        scale(b,y,f);z=bubble(640,y,r,h,f);b.paste(z,mask=z)
        ax,ay=640,y+h+3
        tx,ty=640+round(.04*r-22*ease((182-r)/45)),y-round(.44*h)
        cx,cy=640+round(.52*r-9*ease((182-r)/45)),y+round(.14*h)
    if f>=730:
        p=ease((f-733)/13);q=1-(1-min(1,max(0,(f-737)/17)))**2
        tx,ty=round(650+237*p),round(170+97*p)
        w=round(524+116*p)
        z=hand(tx,ty,w,round(5*math.sin(p*math.pi)),True)
        if f<760:burst(b,f,tx,ty,w)
        cx,cy=round(768+336*q+100*math.sin(math.pi*q)),round(264+149*q)
        cx=max(cx,tx+119)
        if f<841:
            b.paste(z,mask=z)
            assert not z.getchannel('A').crop(ring(cx,cy,100,34)).getbbox(),f
            watch(b,cx,cy,37)
        else:fx.card6(b,636,267)
        u=min(1,max(0,(f-740)/17))
        ax=round(640+299*(1-(1-min(1,u*1.85))**2)-39*max(0,(u-.56)/.44)**2)
        ay=round(420+143*ease((f-732)/8)*(1-u**2)-153*u**3)
        if 730<=f<=757:assert not z.getchannel('A').crop((ax,ay,ax+33,ay+46)).getbbox(),f

    if ax!=None:arrow(b,ax,ay)
    # A small engraved tool strip uses the same 44px header line as MEMORY_SORT.
    d=draw(b)
    d.rectangle((35,47,247,78),'#aba69e')
    d.rectangle((32,44,244,75),N)
    fx.text(b,41,59,'MEMORY  //  06',20,W,False)
    for j in range(3):
        d.rectangle((213+j*8,51,216+j*8,68),[S,V,G][j])
    for j in range(29):
        x=32+j*7;d.line((x,78,x,84+(j%4==0)*6),S if j%4 else N)
    d.line((32,76,32,104),N,2)
    d.line((32,104,40,104),N)
    fx.shell(b,f)
    clock=f'12.14 23:57:{f//30:02d}'
    state=dict(F=f,local=f-635,sample0=f*1470,angle=round(a,5),phase=round(phase,4),
               ruler_gap=gap,signature=int(675<=f<=680),rx=r,ry=h,ink=int(730<=f<760),
               violet=int(734<=f<760),gold=int(738<=f<760),pop=int(730<=f<=740),
               index_x=tx,index_y=ty,arrow_x=ax,arrow_y=ay,watch_x=cx,watch_y=cy,
               SYS_CLK=clock,corner='636,267,264,180' if f==841 else '')
    return b,state

