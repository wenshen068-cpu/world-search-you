"""53 / I-2b. Independent global-frame renderer. No working directory assumptions."""
from pathlib import Path
import csv, hashlib, math, subprocess as sp, random, json
from functools import lru_cache
import numpy as np
from PIL import Image as I, ImageDraw, ImageFont, ImageChops
D=Path(__file__).resolve().parent
P=D.parents[1]
A=P/'art_fill_v4_1/51_ARG12'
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
base=paper(*size,(239,236,230))
d=draw(base)
for x in range(0,1280,40): d.line((x,0,x,674),'#dfdcd6')
for y in range(0,675,40): d.line((0,y,1280,y),'#dfdcd6')
for x in (40,1240):
    for y in (40,620):
        cross(d,x,y,'#a8a69f',10);d.ellipse(ring(x,y,7,7),outline='#b4afa9')
bar=I.open(P.parent/'review_I1_art_v4_1/F0425.png').convert('RGB').crop((0,674,1280,720))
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
def hand(tx,ty,w,lag=0):
    x,y=tx-round(602*w/640),ty-round(51*w/640)
    a,h=stock(w)
    b=blank();b.alpha_composite(a,(x,y));b.alpha_composite(h,(x,y+lag))
    return b
def watch(b,x,y,s):
    d=draw(b);w=round(2.72*s);h=round(.82*s)
    d.rectangle(ring(x+3,y+3,w,h),G)
    d.rectangle(ring(x,y,w,h),'#faf7ef',N,2)
    d.rectangle((x-w+6,y-h+5,x-w+8,y+h-5),G)
    label(d,(x+2,y-1),'03:12:44',s)
def arrow(b,x,y):
    d=draw(b)
    pts=[(x+i,y+j) for i,j in [(0,0),(2,38),(11,29),(19,45),(27,41),(19,25),(32,24)]]
    d.polygon(pts,'#fffefa',N,3)
def clip(b,box):
    m=I.new('L',size)
    draw(m).ellipse(box,255)
    b.putalpha(ImageChops.darker(m,b.getchannel('A')))
def bubble(x,y,r,h):
    b=blank();d=draw(b)
    d.ellipse(ring(x,y,r,h),'#fbf9f489')
    for k in range(-r,r,20):d.line((x+k,y-h,x+k,y+h),'#7478ac17')
    tx,ty=x+round(.64*r),y-round(h*.37)
    b.alpha_composite(hand(tx,ty,round(r*2.18)))
    clip(b,ring(x,y,r,h))
    d.ellipse(ring(x,y,r,h),outline=N,width=4)
    d.arc(ring(x,y,r-9,h-9),192,285,V,3)
    d.arc(ring(x,y,r-15,h-15),218,252,'white',6)
    d.arc(ring(x,y,r+5,h+5),8,81,S,2)
    watch(b,x+round(.23*r),y+round(.38*h),round(r*.151))
    return b
tile=paper(540,364,(248,245,239))
d=draw(tile)
d.rectangle((0,0,539,363),outline=N,width=3)
d.rectangle((0,0,539,32),N)
label(d,(15,15),'MEMORY  //  06',19,W,'lm')
for x,c in zip((466,490,514),(W,V,G)):d.rectangle((x,11,x+10,21),c)
d.rectangle((13,45,526,350),outline='#c4bfb6')
for x in (34,505):
    for y in (66,329):cross(d,x,y)
    for y in range(129,265,8):d.line((x-5,y,x+5,y),'#aaa8b0')
def ruler(sweep):
    b=I.new('RGBA',(362,208));d=draw(b)
    pts=[(0,0),(361,0),(361,39),(40,39),(40,207),(0,207)]
    d.polygon(pts,G,N,2)
    for x in range(2,360):
        k=abs(x-sweep)
        v=int(22*math.sin(x*11)+95*max(0,1-k/25))
        d.line((x,2,x,205 if x<39 else 37),(min(255,245+v//3),184+v//2,64+v))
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
    z[:674]=(z[:674]-(l1*10+l2*9+13*l1*l2)[:,:,None]*[1,.9,.55]).astype('uint8')
    return I.fromarray(z)
def card(b,f,a,gap,down):
    t=blank()
    x,y=370,194+down
    draw(t).rectangle((x+6,y+6,x+545,y+369),'#484757')
    t.paste(tile,(x,y))
    if f<=680:t.alpha_composite(bubble(640,392,137,137))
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
    d.line((231,80,231,584),S,2)
    for j in range(80,585,10):d.line((231,j,252 if j%50==30 else 240,j),S,2)
    if f>=684:d.line((231,80,1049,80),N,2)
    if f>=684:label(d,(231,58),'TOP',22)
    d.polygon([(231,y),(216,y-8),(216,y+8)],N)
    label(d,(206,y),'Reach for the top',18,N,'rm')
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
        for x in range(740,1210,10):
            for y in range(70,328,10):
                if y>103+(1206-x)*.49+36 or finger.getpixel((x,y))<128:continue
                u=t-4;v=rg.uniform(-1,1)
                px=tx+(x-1204)*w/1280+2+u*rg.uniform(-6,18)
                py=ty+(y-102)*w/1280-2+u*v*12
                r=2
                if u<rg.randint(8,25):d.ellipse(ring(px,py,r,r),V)
        for i in range(28):
            a=i*math.pi/14;r=140+(t-4)*rg.uniform(11,32)
            x=640+1.4*r*math.cos(a);y=240+r*math.sin(a)
            if t<rg.randint(15,29):
                for j in range(-4,5):
                    for k in range(-4,5):
                        if j*j+k*k<18:
                            q=3 if j*j+k*k<9 else 2
                            d.ellipse(ring(x+j*8,y+k*8,q,q),V)
    if t>=8:
        for i in range(52):
            a=i*math.pi/26;r=rg.uniform(85,305)+(t-8)*rg.uniform(10,35)
            x=700+r*1.65*math.cos(a);y=300+r*math.sin(a)
            q=rg.randint(6,31)
            if t<rg.randint(14,30):
                d.rectangle(ring(x,y,q,q*.46),G)
                if i%2:
                    for j in range(-q,q-5,6):d.line((x+j,y+q*.46,x+j+6,y-q*.46),'white',2)
    b.paste(ImageChops.multiply(b,plate))
    if f<=740:
        d=draw(b);d.rectangle((945,92,1144,129),N)
        label(d,(1045,109),'POP! // 0x01',23,W)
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
        scale(b,y,f);z=bubble(640,y,r,h);b.paste(z,mask=z)
        ax,ay=640,y+h+3
        tx,ty=640+round(.64*r),y-round(.37*h)
        cx,cy=640+round(.23*r),y+round(.38*h)
    if f>=730:
        p=ease((f-733)/13);q=1-(1-min(1,max(0,(f-737)/17)))**2
        tx,ty=round(798+89*p),round(181+86*p)
        w=round(538+102*p)
        z=hand(tx,ty,w,round(5*math.sin(p*math.pi)))
        # Keep a circular crop on the proximal sleeve after the shell leaves.
        clip(z,ring(round(640+40*p),round(241+59*p),round(247+94*p),round(161+180*p)))
        b.paste(z,mask=z)
        if f<760:burst(b,f,tx,ty,w)
        cx,cy=round(697+407*q),round(302+111*q-31*math.sin(math.pi*q))
        watch(b,cx,cy,37)
        u=min(1,max(0,(f-740)/17))
        ax=round(640+299*(1-(1-min(1,u*1.85))**2)-39*max(0,(u-.56)/.44)**2)
        ay=round(405+111*ease((f-733)/7)*(1-u**2)-138*u**3)
        if 730<=f<=757:assert not z.getchannel('A').crop((ax,ay,ax+33,ay+46)).getbbox(),f
        if f==841:draw(b).rectangle((636,267,900,447),outline=N,width=2)
    if ax!=None:arrow(b,ax,ay)
    b.paste(bar,(0,674))
    d=draw(b);clock=f'12.14 23:57:{f//30:02d}'
    d.rectangle((1039,684,1239,709),'#191e30');label(d,(1133,696),clock,20,'#faf7f2')
    state=dict(F=f,local=f-635,sample0=f*1470,angle=round(a,5),phase=round(phase,4),
               ruler_gap=gap,signature=int(675<=f<=680),rx=r,ry=h,ink=int(730<=f<760),
               violet=int(734<=f<760),gold=int(738<=f<760),pop=int(730<=f<=740),
               index_x=tx,index_y=ty,arrow_x=ax,arrow_y=ay,watch_x=cx,watch_y=cy,
               SYS_CLK=clock,corner='636,267,264,180' if f==841 else '')
    return b,state
frames=[635,650,654,665,674,675,684,701,720,729,730,734,738,743,750,757,760,841]
def sheet(get,name):
    out=I.new('RGB',(1440,1764),N)
    for i,f in enumerate(frames):
        x=i%3*480;y=i//3*294
        out.paste(get(f).resize((480,270),I.Resampling.LANCZOS),(x,y))
        label(draw(out),(x+12,y+281),f'F{f:04}',16,W,'lm')
    out.save(D/name)
def build():
    assert hashlib.sha256(song.read_bytes()).hexdigest()=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a:0','-map_metadata','-1','-af','atrim=start_sample=933450:end_sample=1237740,asetpts=PTS-STARTPTS','-c:a','aac','-b:a','256k','-c:v','libx264','-preset','fast','-threads','4','-crf','13','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart',str(D/'53.mp4')]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc, (D/'frames.csv').open('w',newline='') as file:
        for f in range(635,842):
            img,row=render(f)
            if f==635:
                writer=csv.DictWriter(file,fieldnames=row);writer.writeheader()
            writer.writerow(row)
            if f in (635,841):img.save(D/f'F{f:04}.png')
            proc.stdin.write(img.tobytes())
        proc.stdin.close()
        assert proc.wait()==0
if __name__=='__main__':build()

