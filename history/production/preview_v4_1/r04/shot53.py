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
base=fx.desk_chrome(True)
layers={k:I.open(A/f'A_hover_{k}.png').convert('RGBA') for k in json.loads((A/'map.json').read_text())['back_to_front']}
arm=I.new('RGBA',(1280,1024))
for k,l in layers.items():
    if k!='hair':arm.alpha_composite(l)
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
        c=round(tx-ty-w)
        bed=blank();bench(bed,c)
        b.alpha_composite(bed)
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
    fx.riso_halftone(b,(x-w+7,y-h+6,x+w-7,y+h-6))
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
    # Refract printed stock only, before any character or watch is added.
    src=tile.crop((x-r-370,y-h-194,x+r-370,y+h-194)) if f<=680 else base.crop((x-r,y-h,x+r,y+h))
    Y,X=np.mgrid[-h:h,-r:r].astype('f')
    mag=1+.05*np.maximum(0,1-(X/r)**2-(Y/h)**2)
    bg=fx.cv.remap(np.asarray(src),X/mag+r,Y/mag+h,fx.cv.INTER_LINEAR,borderMode=fx.cv.BORDER_REPLICATE)
    plate=I.blend(plate,I.fromarray(bg).convert('RGBA'),.48)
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
        spin=12*ease((f-680)/49)
        for j in range(0,360,3):
            v=math.radians(j+spin)
            d.line([(k*(r+math.cos(v)*(r-z)),k*(h+math.sin(v)*(h-z))) for z in (4,13 if j%30==0 else 7)],'#988ca7',k)
        for j in (18,138,258):d.arc((11*k,11*k,(w-11)*k,(t-11)*k),j+spin,j+spin+83,'#aca1b4',k)
        for j in range(155,199,3):
            v=math.radians(j);d.line([(k*(r+math.cos(v)*(r-z)),k*(h+math.sin(v)*(h-z))) for z in (4,10 if j%2 else 15)],S,k)
    fx.aa(b,x-r,y-h,w,t,glassline)
    s=max(23,round(r*.145));cx=x+round(.52*r-9*ease((182-r)/45));cy=y+round(.14*h)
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
fx.mesh(tile,16,46,508,282)
fx.lace(tile,5,36,530,322)
fx.text(tile,392,311,'MEM-06 // 0x001E',16,S)
tile=fx.raised_card(tile)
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
    fx.rivet(b,20,20,8)
    return b
Y,X=np.ogrid[:674,:1280]
@lru_cache(2)
def moire(a,phase):
    if not a:return base
    # Integrate two straight screens across one pixel.
    def line(q):return np.clip(2.26-abs((q+4)%8-4),0,1)
    l1=line(X);l2=line(X-Y*math.tan(math.radians(a))+phase)
    z=np.array(base)
    z[78:620,300:930]=(z[78:620,300:930]-(l1*8+l2*6+9*l1*l2)[78:620,300:930,None]*[1,.9,.55]).astype('uint8')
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
    if gap:
        # Let the rulers run behind the instrument bezels.
        for box in [(35,44,935,77),(48,90,294,585),(947,44,1245,624)]:
            t.paste((0,0,0,0),box)
    if 681<=f<=683:t.paste((0,0,0,0),(299,78,366,113))
    b.paste(t,mask=t)
    if 675<=f<=680:
        d=draw(b);d.rectangle((396,155,606,192),N)
        label(d,(501,172),'ALIGN: 0.00°',25,G)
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
    for beat,col in [(0,N),(4,V),(8,G)]:
        if t-beat in (0,1):
            R=259+22*(t-beat)
            d.ellipse(ring(640,241,R,R-88),outline=col)
            for i in range(0,360,15):
                a=math.radians(i+beat)
                d.line([(640+(R+n)*math.cos(a),241+(R-88+n)*math.sin(a)) for n in (3,11)],col)
    # Knock out only the readout strips from the fragment print.
    for box in [(48,90,291,212),(947,44,1244,76),(963,84,1229,195),
                (966,197,1224,217),(966,219,1224,239),(966,241,1224,261),
                (1024,457,1170,477)]:
        d.rectangle(box,'white')
    b.paste(ImageChops.multiply(b,plate))
    if f<=740:
        fx.drop(b,686,95,225,48);d=draw(b)
        d.rectangle((686,95,911,143),N);d.rectangle((690,99,907,139),outline=W)
        b.paste(fx.metal(9,41,90),(692,99));fx.text(b,804,118,'POP! // 0x01',24,W)

def render(f):
    if not 635<=f<=841:raise ValueError(f)
    a=5.2*(1-(step(f-657)+2)/19) if 657<=f<674 else 5.2 if f<657 else 0
    phase=0 if not a else (step(min(f,654)-635)*.61)*a/5.2
    b=moire(a,phase).copy()
    instruments(b,round(392-108*ease((f-680)/40)-43*ease((f-719)/10)),f)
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
        d=draw(b);d.line((300,80,923,80),S)
        fx.text(b,334,98,'TOP',22)
        z=bubble(640,y,r,h,f);b.paste(z,mask=z)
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
        else:
            bed=blank();bench(bed,tx-ty-w);b.paste(bed,mask=bed)
            fx.card6(b,636,267)
        watch(b,cx,cy,37)
        if f>=755:
            # Feather the bevel only around the cursor's outer corner.
            box=(920,264,946,319)
            yy,xx=np.mgrid[264:319,920:946]
            m=np.clip((15-abs(xx-934))/7,0,1)*np.clip((27-abs(yy-292))/11,0,1)
            b.paste(fx.paper.crop(box),box,I.fromarray((m*228*ease((f-754)/3)).astype('uint8')))
        u=min(1,max(0,(f-740)/17))
        ax=round(640+299*(1-(1-min(1,u*1.85))**2)-39*max(0,(u-.56)/.44)**2)
        ay=round(420+143*ease((f-732)/8)*(1-u**2)-153*u**3)

    if ax!=None:arrow(b,ax,ay)
    fx.shell(b,f)
    clock=f'12.14 23:57:{f//30:02d}'
    state=dict(F=f,local=f-635,sample0=f*1470,angle=round(a,5),phase=round(phase,4),
               ruler_gap=gap,signature=int(675<=f<=680),rx=r,ry=h,ink=int(730<=f<760),
               violet=int(734<=f<760),gold=int(738<=f<760),pop=int(730<=f<=740),
               index_x=874 if f==841 else tx,index_y=293 if f==841 else ty,
               motion_index_x=tx,motion_index_y=ty,hover=int(757<=f<=840),
               index_mode='print' if f==841 else 'hand' if f>=730 else 'lens',
               index_visible=1,watch_visible=1,print_visible=int(f==841),arrow_x=ax,arrow_y=ay,watch_x=cx,watch_y=cy,
               SYS_CLK=clock,corner='636,267,264,180' if f==841 else '')
    if f<=680:
        # The fingertip and dial are embedded in the rotating stock.
        def rotate_pt(x,y):
            r=math.radians(a)
            return (round(640+(x-640)*math.cos(r)-(y-376)*math.sin(r)),
                    round(376+(x-640)*math.sin(r)+(y-376)*math.cos(r)))
        state['motion_index_x'],state['motion_index_y']=623,332
        state['index_x'],state['index_y']=rotate_pt(623,332)
        state['watch_x'],state['watch_y']=rotate_pt(702,411)
    return b,state


def bench(b,c):
    # Continuous 45 degree bed runs off the left edge to the system bar.
    d=draw(b);u=674+c
    d.polygon([(0,215),(215+c,215),(u,674),(0,674)],'#c9c5bc',N)
    d.polygon([(0,253),(215+c,253),(u-38,674),(0,674)],'#e8e3da',S)
    d.line((0,215,215+c,215,u,674),N,5);d.line((0,220,215+c,220,u-5,674),G,3)
    for i in range(215+c,u-22,6):
        n=11 if i%30==4 else 5
        d.line((i,i-c+10,i-n,i-c+10+n),N)
    for i in range(230+c,u-40,96):fx.rivet(b,i,i-c+29,6)
    for i in range(36,650+c,20):d.line((i,max(255,i-c+45),i,672),'#d5d0c9')
    # Fixed registration plate beneath the foreground hair.
    for i in range(28,210,6):
        d.line((i,282,i,288+(i%30==4)*7),'#a49ead')
    for y in range(302,550,10):
        d.line((25,y,37+8*(y%50==2),y),'#b4aa9f')
        if y%50==2:d.line((45,y,205,y),'#d1cac5')
    for r in (29,46,63,70,77):
        d.ellipse(ring(131,416,r,r),outline='#bcb4bb')
    for j in range(120):
        a=j*math.pi/60
        d.line([(131+r*math.cos(a),416+r*math.sin(a)) for r in (79,90 if j%5==0 else 83)],'#aaa3b0')
    for x in (61,131,201):
        for y in (346,416,486):cross(d,x,y,'#9895a6',9)
    fx.text(b,131,523,'REG // 0x06',16,'#888296')
    d.rectangle((22,565,248,640),W,N,2);fx.lace(b,24,567,223,72)
    fx.text(b,135,588,'SAMPLE BED // 06',18)
    for i in range(38,233,4):d.line((i,607,i,624-i%7),S,1+i%3)
    for x in (12,260):
        b.paste(fx.steel(12,64),(x-6,574));fx.rivet(b,x,585);fx.rivet(b,x,628)

def instruments(b,y,f):
    d=draw(b);v=(392-y)/151
    fx.drop(b,48,90,245,494)
    p=fx.raised_card(fx.stock(245,494,[240,237,231],31));b.paste(p,(48,90))
    d.rectangle((49,91,291,122),N);fx.text(b,170,106,'OPTIC_LIFT // 06',19,W)
    fx.riso_halftone(b,(58,132,280,572))
    for i in range(134,568,5):
        d.line((280,i,280-(18 if i%25==9 else 8),i),S)
        d.line((60,i,60+(12 if i%20==14 else 5),i),S)
    for j,t in enumerate((f'ALT_Y    {y:03} PX',f'PRESSURE   {round(18+80*v):02}%', 'LOCK_TOP' if f>=730 else 'TARGET: TOP')):
        fx.text(b,168,144+j*28 if f>=730 else 146+j*30,t,18,N if j!=1 else V)
    if f<730:
        d.rectangle((72,y-19,264,y+19),N)
        fx.text(b,168,y,'Reach for the top' if f>=681 else 'MAG 1.04x',18,W if f>=681 else G)
        b.paste(fx.steel(16,28),(270,y-14));fx.rivet(b,278,y)
    else:
        d.ellipse(ring(102,200,5,5),G,N)
    for k in range(3):d.arc((92+k*6,422+k*6,240-k*6,570-k*6),180,360,[S,V,S][k],2)
    for j in range(41):
        a=math.pi*(1+j/40)
        d.line([(166+r*math.cos(a),496+r*math.sin(a)) for r in (74,62 if j%5==0 else 69)],N)
    a=math.pi*(1.08+.84*v);d.line((166,496,166+56*math.cos(a),496+56*math.sin(a)),V,3);fx.rivet(b,166,496,7)
    fx.text(b,166,524,'MAG 1.04x',17)
    for j in range(45):
        x=80+j*4;d.line((x,565,x,551+7*math.sin(j*.7+f*.22)),S,2)
    # Right-hand scope and latching channels.
    for j,t in enumerate(('CACHE','OPTIC','POP')):
        x=978+j*87
        if j:d.line((x-18,96,x,96),S,2)
        d.ellipse(ring(x,96,7,7),G if f>=[635,681,730][j] else W,N,2)
        fx.text(b,x+12,96,t,16,N,False)
    d.rectangle((965,112,1226,193),N)
    for x in range(975,1220,12):d.line((x,132,x,190),'#363c54')
    for j in range(134,192,10):d.line((974,j,1218,j),'#414761')
    fx.text(b,978,123,'PULSE // ms',16,W,False)
    d.line([(975+i,164+3*math.sin(i*.23-f*.45)+sum((-30 if abs(k)<2 else 16 if 2<=k<5 else 0) for k in [i-236+(f-p)*6 for p in (730,734,738) if f>=p])) for i in range(244)],G,2)
    for j,(t,c) in enumerate(zip(('INDIGO_SHELL','VIOLET_HALFTONE','GOLD_TEMP'),(N,V,G))):
        yy=207+22*j;on=f>=730+4*j
        d.rounded_rectangle((970,yy-7,998,yy+7),7,c if on else '#ccc7c1',S)
        fx.text(b,1011,yy,t,16,N if on else S,False)
        for i in range(5):d.rectangle((1175+i*9,yy-5,1180+i*9,yy+5),c if on else '#bdb9b6')
    fx.text(b,1097,467,'TRACE_ANCHOR',17)
    d.rectangle((988,370,1220,456),'#c9c3bb',N,2);d.rectangle((993,374,1215,452),outline=W)
    for x in (990,1215):d.rectangle((x,391,x+3,435),G if f>=754 else S)
    fx.lace(b,964,478,264,123)
    fx.text(b,1096,491,'PTR_X/Y   900 / 267' if f>=757 else f'ALT_Y // 0x{y:04X}',17)
    for j in range(12):
        x=981+j*20;d.rectangle((x,517,x+10,550),'#bcbac0')
        d.rectangle((x,537+round(11*math.sin(j*.8+f*.14)),x+10,550),S if j!=f//5%12 else V)
    fx.text(b,1096,575,f'0x{f:04X}  //  MEM_06',16)
    fade=.4*ease((f-748)/12)
    fx.cue(b,(35,44,297,623),fade);fx.cue(b,(947,44,1245,624),fade)

