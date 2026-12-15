"""#0006, A21. F5382..5593 inclusive. See plates.cjs for source plates."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'A20_R1'/'vi'))
from _vi_lib import *
sys.path.pop(0)
from pin import draw_pin

SIZE=(1280,720)
PX,PY,HEIGHT=640,346,84
LINE_X,LINE_Y=684,357
LINE_COLOR=(156,106,247)
INK='#222039'
BRASS='#89511a'
PARCHMENT=fx.stock(*SIZE,[239,236,230],91,1.35)
@lru_cache(None)
def dialB(j):
    # B is the warm-paper palette of SIGN-DIAL v002.
    z=I.open(HERE/f'dial{j}.png').convert('RGBA').resize((1152,648),L)
    return z.crop((294,20,859,580))

@lru_cache(None)
def portrait(k):
    z=I.open(HERE/f'K{k}_clean.png').convert('RGBA')
    u,v=[(609,311),(614,304),(603,287),(598,279)][k-1]
    q=.488
    z=z.resize((round(z.width*q),round(z.height*q)),L)
    z=z.crop((0,0,480,z.height))
    # Registration lock is the facet intersection, not the centre of the PNG.
    x,y=PX-round(u*q),PY-round(v*q)
    if k==4:
        # Ink bed behind the etched strands on the bun. No pin on this plate.
        bed=I.new('RGBA',z.size)
        oval(bed,671-x,357-y,21,30,'#491957')
        bed.alpha_composite(z)
        z=bed
    return z,x,y

def instrument(b,f):
    corner(b,31,29,1218,661,36,B)
    for x in (65,1202):
        for y in range(122,621,8):
            ln(b,[x,y,x+(12 if y%40==2 else 4),y],'#a9a19d')
    txt(b,69,59,'ARCHIVE_PLAYBACK   //   0006',20,B)
    for i in range(125):
        x=812+3*i
        y=491-round(13+28*sin(i*.055+f*.01)**8)
        ln(b,[x,491,x,y],'#a8a0a6')
    for i in range(4):tx(b,836+i*110,509,str(700+i*50),15,B)
    if f>=5394:
        x,y=836,63
        ID.Draw(b).rounded_rectangle((x,y,x+352,y+46),8,fill=K)
        ID.Draw(b).rounded_rectangle((x+4,y+4,x+348,y+42),5,outline='#8569a0')
        tx(b,x+176,y+24,'SYS_CLK '+('12.14 23:59:59' if f<5400 else '12.15 00:00:00'),23,W)
    if 5410<=f<5455:
        txt(b,790,288,'Argon',128,K)
        ln(b,[792,381,1185,381],BRASS,2)
        txt(b,792,411,'LAST_SEEN // 03:12:44',30,U)
    if f<5455:
        lyric=phrase(f)
        if lyric:tx(b,999,608,lyric,30,INK)
    else:
        txt(b,790,316,'Searching for you',33,U)
        a=fx.stamp('EVERYWHERE',158,K)[0]
        width=round(650+418*prog(f,5454,5462))
        a=a.resize((width,119),L)
        # Engraved title with a paper keyline to separate it from the costume.
        mask=a.getchannel('A').filter(ImageFilter.MaxFilter(9))
        b.paste(PAPER,(640-width//2,532,640-width//2+width,651),mask)
        put(b,a,640-width//2,532)
        ln(b,[640-width/2,662,640+width/2,662],BRASS,4)

def archive(f):
    k=pose(f)
    b=PARCHMENT.copy()
    dial_b=dialB(max(0,6-int((f-5382)*.36)))
    put(b,dial_b,230,83)
    z,x,y=portrait(k)
    if f<=5387:
        if f==5382:z=None
        else:
            cell=40 if f<=5384 else 20 if f<=5386 else 10
            z=z.resize((z.width//cell,z.height//cell),I.Resampling.BOX).resize(z.size,I.Resampling.NEAREST)
            a=np.array(z)
            a[:,:,3]=np.where(a[:,:,3]>92,255,0)
            z=I.fromarray(a)
    if z is not None:put(b,z,x,y)
    instrument(b,f)
    return b

def brace(b,x,y,w,h):
    # y is the bottom edge of the purple mount; 10px of metal lap the timber.
    x=int(x);y=int(y);w=int(w);h=int(h);a=x-w//2
    box(b,a,y-h,w,h,B,N,3)
    for i in range(3,w-3):
        t=i/w
        v=int(40*cos(6*t)+38*sin(37*t)**16-14+8*sin(i*1.7))
        ln(b,[a+i,y-h+3,a+i,y-14],(155+v,108+v,93+v))
    for j in range(8,w-5,7):
        ln(b,[(a+j+sin(i/19+j*.4)*2,y-h+i) for i in range(5,h-12,5)],'#6b4849')
    bh=round(.875*w);a-=5
    box(b,a,y-bh,w+10,bh,N,N,2)
    for i in range(3,w+7):
        t=i/(w+10)
        v=round(40*(sin(pi*t)**.5)-29+63*exp(-((t-.15)/.052)**2)+44*exp(-((t-.88)/.022)**2))
        ln(b,[a+i,y-bh+2,a+i,y-4],(62+v,40+v,99+v))
    for j in [y-bh+3,y-6]:ln(b,[a+3,j,a+w+6,j],H,1)
    for j in [y-bh+6,y-9]:ln(b,[a+3,j,a+w+6,j],U,1)
    for sign in (-1,1):
        cx=x+round(sign*w*.402)
        for cy in [y-bh+15,y-17]:fx.rivet(b,cx,cy,4)
        for t in range(3):
            xx=cx-6+t*5
            ln(b,[xx,y-bh//2+4,xx+4,y-bh//2-3],H)
@lru_cache(6)
def legstage(d):
    b=board(True).copy()
    corner(b,122,108,1036,446,36,U)
    for i in range(3):ln(b,[159,439+i*5,1103,439+i*5],B if not i else T,3-i)
    for x in (161,1121):fx.rivet(b,x,139)
    for t in range(0,110,6):ln(b,[740+t,435,774+t,387],T)
    brace(b,640,410+d,128,254)
    poly(b,[(151,118+d),(718,160+d),(718,222+d),(151,180+d)],'#9b6a5c',N,3)
    for i in range(6,57,4):
        ln(b,[(158+j,118+d+i+round(j*.074+1.6*sin(j/33+i))) for j in range(0,554,6)],'#613d38' if i%8 else '#deb793')
    for x in [179,677]:fx.rivet(b,x,145+round((x-151)*.074)+d,12)
    ruler(b,194,511,903,B)
    for x in (340,941):
        ln(b,[x,295,x,407],U,2)
        for v in range(299,408,8):ln(b,[x,v,x+12,v],U)
        for i in range(8):ln(b,[x+(1 if x<500 else -1)*(19+i*22),347,x+(1 if x<500 else -1)*(31+i*22),347],S)
    return b

@lru_cache(None)
def mosaic_cells():
    """Sample only exposed ink, leaving the paper stationary throughout the shot."""
    a=np.asarray(archive(5470)).astype(np.float32)
    c=np.max(np.abs(a-np.asarray(PARCHMENT)),axis=2)
    active=c>24
    rng=np.random.default_rng(5471)
    cells=[]
    for y in range(10,720,20):
        for x in range(10,1280,20):
            ys=slice(y-10,y+10);xs=slice(x-10,x+10)
            m=active[ys,xs]
            if np.sum(m)<14:continue
            rgb=np.mean(a[ys,xs][m],axis=0).astype(int)
            # Restrict the lightweight marks to a quieter value than the body.
            if np.sum(m)<88:rgb=np.rint(.48*rgb+.52*np.array([239,236,230])).astype(int)
            bend=rng.uniform(-.16,.16)
            t0=rng.uniform(-1.3,1.1)
            t1=rng.uniform(3.7,6.38)
            if 337<x<775 and 240<y<525:
                t0=rng.uniform(1.05,2.35)
                t1=rng.uniform(4.3,5.97)
            if 468<x<640 and 320<y<468:
                t0=rng.uniform(2.9,3.62)
                t1=rng.uniform(4.75,5.54)
            if 640<x<704 and 310<=y<=390:
                t0=rng.uniform(3.48,4)
                t1=rng.uniform(4.33,4.88)
            # A few frame-locked crossing particles below carry the final motion.
            cells.append((x,y,tuple(int(k) for k in rgb),t0,t1,bend))
    return cells

def flight(f):
    frame=f-5471
    b=PARCHMENT.copy()
    d=ID.Draw(b)
    if frame<=8:
        # At frames 0..4 the original plate or opaque bun cells cover every pixel.
        d.rectangle((LINE_X-2,LINE_Y-24,LINE_X+2,LINE_Y+23),fill=LINE_COLOR)
    for x,y,rgb,t0,t1,bend in mosaic_cells():
        if frame>=t1:continue
        t=max(0,(frame-t0)/(t1-t0))
        p=t*t*(1.52-.52*t)
        u=round(x+(LINE_X-x)*p+(LINE_Y-y)*bend*sin(pi*p))
        v=round(y+(LINE_Y-y)*p-(LINE_X-x)*bend*sin(pi*p))
        r=10 if frame<5 else 20
        if frame>=5 and abs(u-LINE_X)<32 and abs(v-LINE_Y)<56:continue
        d.rectangle((u-r,v-r,u+r-1,v+r-1),fill=rgb)
    if frame<4:
        # The face and expression are the last readable part of the figure.
        z,x,y=portrait(4)
        a=np.array(z)
        yy,xx=np.indices((z.height,z.width))
        u=((xx+x)//20)*20+10
        v=((yy+y)//20)*20+10
        # The contour loses whole cells in an uneven order; keep the eyes until
        # the fourth tick. This avoids a single rectangular crop through the face.
        radius=np.sqrt(((u-563)/143)**2+((v-383)/122)**2)
        edge=1.05+.15*np.sin(u*.054+v*.032)+.105*np.sin(v*.045-u*.091)
        keep=(radius<edge-.09*frame)|((u>=650)&(u<=690)&(v>=330)&(v<=390))
        keep|=(u>=510)&(u<=610)&(v>=410)&(v<=450)
        a[:,:,3]*=keep
        put(b,I.fromarray(a),x,y)
    if frame==4:
        for y in (337,357,377):
            d.rectangle((674,y-10,693,y+9),fill='#803c7d')
    # Six chosen fragments decelerate at the star, cross behind its facets and
    # terminate on the line. Their final 18px travel is intentionally easy to miss.
    for j,(x,y,en,rgb) in enumerate([
        (380,402,6,'#664281'),(424,590,6,'#c17aa3'),(477,470,7,'#a45690'),
        (291,319,7,'#934184'),(563,546,8,'#5e356a'),(425,330,8,'#ad5c96')]):
        y1=LINE_Y+(-18,1,-11,19,-16,10)[j]
        if frame>=en:continue
        if frame<en-2:
            t=(frame/(en-2))**1.95
            u=x+(PX-x)*t;v=y+(y1-y)*t+(1 if j%2 else -1)*20*sin(pi*t)
            r=10 if frame<5 else 13
        elif frame==en-2:u=PX;v=y1;r=8
        else:u=LINE_X-7;v=y1;r=6
        d.rectangle((round(u)-r,round(v)-r,round(u)+r-1,round(v)+r-1),fill=rgb)
    return b

@lru_cache(6)
def resolve(phase):
    # Sample from the same timber and redistribute each patch in a compact cloud
    # around its registration mark. The mount resolves before the beam.
    w,spread,offset=[(80,225,300),(40,193,276),(40,155,247),(20,119,206),(20,86,158),(10,62,114)][phase]
    b=PARCHMENT.copy();d=ID.Draw(b)
    col=legstage(0).resize((1280//w,720//w),I.Resampling.BOX)
    keep=[]
    for y in range(720//w):
        for x in range(1280//w):
            n=x*w;m=y*w
            c=col.getpixel((x,y))
            if max(abs(c[k]-v) for k,v in enumerate((239,236,230)))<11:continue
            cx=n+w/2;cy=m+w/2
            lock=abs(cx-640)<=70 and 296<=cy<411
            if lock:
                keep.append((n,m,c));continue
            if cy<300 and cx<760:
                # Give nearby cells some coherence without revealing an L silhouette.
                a=(n//40)*12.9898+(m//40)*78.233
                t=sin(a)*43758.5453%1
                v=cos(a*1.76)*53758.27%1
                n=round((cx+(640-cx)*offset/320+(t-.5)*spread*2.4)/w)*w
                m=round((cy+(313-cy)*offset/380+(v-.5)*spread*1.4)/w)*w
            else:
                n+=round(spread*.27*sin(cy*.051+cx*.036)/w)*w
                m+=round(spread*.24*cos(cx*.033-cy*.057)/w)*w
            if n<712 and n+w>568 and m<412 and m+w>294:continue
            d.rectangle((n,m,n+w-1,m+w-1),fill=c)
    for n,m,c in keep:d.rectangle((n,m,n+w-1,m+w-1),fill=c)
    return b

def cursor(b,f):
    if f<5470:return
    if f<5480:
        t=(f-5469)/11
        k=(1-t)**2
        # Enter from below the right-hand end of the lyric, then brake under the star.
        x=640+491*k+64*t*k
        y=413+367*k-174*t*k
        a=-18-27*(1-t)
        arrow(b,x,y,a,1.08)
    else:
        arrow(b,640,413-round(33*prog(f,5535,5542)),-18,1.08)


def register(f):
    d=round(3*prog(f,5509,5517))
    if f<=5470:b=archive(f)
    elif f<=5479:b=flight(f)
    elif f<=5508:
        b=resolve(sum(f>=a for a in (5484,5490,5496,5501,5506))).copy()
        if f>=5484:words(b,f,615)
    elif f<=5534:
        b=legstage(d).copy();chrome(b,f,'REGISTER',True);words(b,f)
    else:
        b=board(True).copy();chrome(b,f,'REGISTER',True)
        corner(b,122,108,1036,446,36,U)
        if f<5559:
            oval(b,640,466,354,66,B,N,4);oval(b,640,456,352,58,W,N,3)
            for i in range(4):oval(b,640,456,337-5*i,49-3*i,None,F)
            spoon(b,881,436,1051,212,59,18)
            cap(b,640,331+round(7*prog(f,5535,5542)),102)
            for j in range(3):ln(b,[(585+j*49+sin(k*.1+j+f*.19)*4,261-k) for k in range(74)],T,2)
        else:
            rail(b,203,438,871,25)
            box(b,983,112,31,326,W,N,2);rail(b,973,232,54);fx.rivet(b,995,241)
            z=I.new('RGBA',SIZE);planter(z,-489)
            put(b,z,0,0)
            oval(b,633,429,87,9,None,T,3)
            stroke(b,[(537,435),(537,195),(742,195),(742,435)],F)
            for x in [532,742]:ln(b,[x,423,x,436],U,3)
            for j in range(8):ln(b,[684+j*14,145,553+j*14,296],T)
        words(b,f)
    if 5383<=f<=5534:draw_pin(b,PX,PY+d,HEIGHT)
    cursor(b,f)
    return b

def render(f,base=None):
    if not 5382<=f<=5593:raise ValueError(f)
    return fx.clean(register(f))




