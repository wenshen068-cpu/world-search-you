"""A21 • 7–9. Expose the actor only, and add the one enamel star in screen space."""
from pathlib import Path
from PIL import Image as I, ImageDraw as D, ImageFilter, ImageFont as FT
from functools import lru_cache
import sys, ast, numpy as np, cv2 as cv
from math import *
HERE=Path(__file__).resolve().parent
V=HERE.parents[1]
ART=V.parent/'art_fill_v4_1'
R=ART/'A20_hands_NAI_R2'
BASE=V/'A20_R1/late/scene.py'
# Use the original scene's geometry, keyboard, pup, and foreground drawings verbatim.
# Read named definitions, without loading the retired motif / frame renderer.
def include(path, names, ns):
    tree=ast.parse(path.read_text(encoding='utf-8-sig'))
    tree.body=[e for e in tree.body if isinstance(e,ast.FunctionDef) and e.name in names]
    assert len(tree.body)==len(names),names
    exec(compile(tree,str(path),'exec'),ns)

N='#211f31';P='#f4eddd';W='#fffaf2';U='#674289';Q='#826aa1';C='#4e7a7f';S='#f7d2b6';T='#deb092'
L=I.Resampling.LANCZOS
include(BASE,'q put ln el poly font txt lyrics pointer clear art sheet tank room capkey pet pup'.split(),globals())
from disperse import memory
ranges=[(6500,6644),(7727,7857),(8273,8426)]
# Read only the R2 drawing functions, keeping their original names in a private namespace.
support=dict(globals(),early={'put':put},t=q)
include(R/'motions/layers.py','src cut stamp dogparts dog glove blank remove'.split(), support)
def patch(a,pts,axis,shift=0, vscale=1., bend=0., margin=4):
    """Replace the old pin's mask from the matching clean fringe of the same cel."""
    m=I.new('L',a.size);D.Draw(m).polygon(pts,255)
    m=m.filter(ImageFilter.MaxFilter(2*margin+1)).filter(ImageFilter.GaussianBlur(1.1))
    x,y,u,v=m.getbbox()
    yy,xx=np.mgrid[y:v,x:u].astype('f')
    mx=axis*2-xx+bend*(yy-(y+v)/2)
    my=(yy-(y+v)/2)*vscale+(y+v)/2+shift
    if a.width==1254:
        my+=55
        mx+=4
    if a.width==1280:
        my-=13
        mx+=8
    cover=I.fromarray(cv.remap(np.asarray(a),mx,my,cv.INTER_CUBIC))
    a.paste(cover,(x,y),m.crop((x,y,u,v)))
def trimwhite(a):
    p=np.array(a)
    # Remove isolated paper remnants around the fine black contours.
    p[:,:,3][np.min(p[:,:,:3],axis=2)>238]=0
    return I.fromarray(p)
@lru_cache(1)
def unpinned9():
    src=art('95/cache/K1under.png').copy()
    patch(src,[(784,250),(831,306),(879,312),(846,356),(852,432),(797,381),(735,373),(782,322)],628,0,.98,-.13)
    # Ease the terminal side loop around the locked 5×88 screen-space insertion point.
    # Restrict the expansion to the bun. All outer edges are fixed.
    yy,xx=np.mgrid[108:267,409:557].astype('f')
    fx=np.clip((61-abs(xx-481))/33,0,1);fy=np.clip((79-abs(yy-188))/17,0,1)
    u=fx*fx*(3-2*fx)*fy*fy*(3-2*fy)
    piece=trimwhite(src).resize((684,684),L)
    new_y=yy+u*(189-yy)*.312
    patch9=cv.remap(np.asarray(piece.convert('RGBa')),xx,new_y,cv.INTER_CUBIC)
    piece.paste(I.fromarray(patch9,'RGBa').convert('RGBA'),(409,108))
    return piece
support['late']={'pet':lambda n,w:unpinned9() if n=='K1under' and w==684 else pet(n,w)}
def last(f,base):
    b=sheet(9).convert('RGBA')
    z=clear()
    if f<8379:
        actor=clear()
        el(actor,798,663,282,23,'#a88e7d',None)
        support['dog'](actor,f)
        put(z,actor.resize((960,540),L),297,180)
    memory(b,z,f,9,(958,337),(995,342),60)
    if f<8348:pup(b,f)
    else:
        u=q(f,8348,8359);x=round(98+64*u);y=604
        a=pet('ruff1').copy()
        for path in [[(230,0),(394,0),(394,137),(340,218),(212,191)],[(351,154),(385,140),(394,111),(394,200),(360,254),(336,230)],[(309,167),(394,140),(394,239),(333,214)]]:
            D.Draw(a).polygon(path,(0,0,0,0))
        put(a,pet('turn').resize((250,264),L),142,4+13*(1-u))
        h=round(247+46*u);y-=h
        el(b,x+132,604,145,7,'#a48c79',None)
        put(b,a.resize((264,h),L),x,y)
        ln(b,[(x+156,y+110),(x+189,y+152)],N,3)
        D.Draw(b).rounded_rectangle((x+120,y+148,x+284,y+185),5,'#f1bc9c',N,width=2)
        txt(b,x+202,y+165,'FOREST_PUPPY',18,N)
        pointer(b,420,560,18,.92)
    if f<=8343:lyrics(b,f,[(8279,'If'),(8316,"you're"),(8323,'a'),(8328,'dog')])
    elif f<=8409:lyrics(b,f,[(8366,'A'),(8372,'little'),(8386,'puppy')])
    elif f>=8418:lyrics(b,f,[(8418,'Going')])
    return b
@lru_cache(2)
def key8(press):
    index=7763 if press else 7756
    a=I.open(ART/f'A20_hands_NAI_R1/DUAL_REVIEW/08_{index}_layer.png').convert('RGBA')
    if press:
        patch(a,[(862,143),(893,178),(923,188),(908,211),(916,260),(885,226),(837,222),(863,193)],786,1,1,.0,3)
        patch(a,[(876,230),(884,239),(899,243),(887,254),(887,269),(877,257),(860,255),(872,245)],787,-5,1,0,3)
    else:
        patch(a,[(923,134),(953,170),(977,177),(963,197),(971,245),(944,216),(899,209),(923,182)],843,1,1,.0,3)
        patch(a,[(932,216),(945,226),(955,232),(943,243),(943,255),(931,244),(916,239),(931,230)],843,-4,1,0,3)
    return trimwhite(a)
def smile(a,joy,open_amt):
    # Articulated mouth and expressive eyelids, with an upper tooth highlight.
    if joy<=0:return
    k=4; x0,y0=684,242
    zone=a.crop((x0,y0,896,362)).resize((848,480),L)
    d=D.Draw(zone)
    def xy(x,y):return ((x-x0)*k,(y-y0)*k)
    def curve(p):
        a,b,c=np.array(p)
        return [tuple(xy(*((1-t)**2*a+2*t*(1-t)*b+t*t*c))) for t in np.linspace(0,1,33)]
    d.ellipse((*xy(769,332),*xy(799,348)),a.getpixel((783,334)))
    w=9+12*joy;y=339-4*joy;x=784
    up=curve([(x-w,y),(x,y+3*joy),(x+w,y-1)])
    down=curve([(x+w,y-1),(x+2,y+7*joy+open_amt*22),(x-w,y)])
    d.polygon(up+down,'#8d3d54');d.line(up+down,'#371c37',5)
    if open_amt>.25:
        d.line(curve([(x-w+3,y+1),(x,y+4*joy),(x+w-3,y)]) ,'#fff7e0',8)
        d.line(curve([(x-6,y+8*open_amt),(x,y+4*open_amt),(x+8,y+8*open_amt)]),'#ed8792',7)
    for x in (729,837):
        d.line(curve([(x-19,288),(x,288-11*joy),(x+19,288)]),'#291228',9)
        for u in (-6,0,6):
            d.line((xy(x+u+2,301),xy(x+u-2,306)),(241,round(199-35*joy),round(174-18*joy)),5)
    a.paste(zone.resize((212,120),L),(x0,y0))
def move(a,M,edge=cv.BORDER_CONSTANT):
    if a.mode=='RGBA':
        return I.fromarray(cv.warpAffine(np.asarray(a.convert('RGBa')),M,(1280,720),flags=cv.INTER_CUBIC,borderMode=edge),'RGBa').convert('RGBA')
    return I.fromarray(cv.warpAffine(np.asarray(a),M,(1280,720),flags=cv.INTER_CUBIC,borderMode=edge))
def pose8(f):
    # Between the two drawn poses: key contact and wrist travel lead; head catches up.
    t=q(f,7757,7763)-q(f,7765,7774)
    hold=7761<=f<=7768 or f>=7789
    lift=q(f,7766,7778)
    joy=q(f,7787,7793)
    bump=sin(pi*q(f,7789,7796))+.55*sin(pi*q(f,7796,7802))
    tilted=q(f,7783,7791)
    off=1 if hold else 0
    z=key8(hold).copy()
    if hold:smile(z,joy,.89*joy+.11*bump)
    # The cels have different head centres. Register their necks to a common track.
    A=cv.getRotationMatrix2D((782 if hold else 840,350),-6.3*tilted,1.)
    A[0,2]+=58*(off-t)-27*lift-26*tilted
    A[1,2]+=9*(t-off)+3*lift-8*bump+11*tilted
    tip=(892,198) if hold else (949,187)
    bun=(951,177) if hold else (1014,164)
    # Pin the press to M. Move the withdrawn hand down behind the keybed.
    sy,sx=np.mgrid[0:580,0:1280].astype('f')
    # Avoid dragging a curl with the hand. The arm is articulated vertically
    # about the shoulder; the wind in the lower side locks follows the press.
    y0=np.interp(sx,[350,450,532,620,747],[480,445,401,361,342] if hold else [440,388,340,309,297])
    finger=np.clip((750-sx)/124,0,1)*np.clip((sy-y0+43)/47,0,1)
    finger*=np.clip((sx-352)/76,0,1)
    if hold:
        # Do not entrain strands of the left-hand loop in the finger motion.
        finger*=np.clip((sy-420+(sx-429)*.37)/30,0,1)
    hinge=58*(off-t)-27*lift-26*tilted
    dx=(443 if hold else 413)+hinge-(413+30*t)
    dy=65*(off-t)-32*lift
    if f>=7773:
        dx=0
        dy=-20-9*tilted
    # Smooth the deformation of the hand at contact.
    if hold and f>=7789: dy=0
    mx=sx+finger*dx
    my=sy+finger*dy
    m=cv.remap(np.asarray(z.convert('RGBa')),mx.astype('f'),my.astype('f'),cv.INTER_CUBIC)
    z.paste(I.fromarray(m,'RGBa').convert('RGBA'),(0,0))
    return z,A,tip,bun
@lru_cache(18)
def keyboard(angle,h):
    b=clear();d=D.Draw(b)
    d.rounded_rectangle((16,478,1258,692),26,'#835b62',N,width=4)
    d.rounded_rectangle((18,478,1256,675),26,'#dbb99d',N,width=4)
    for x,l in zip([116,273,608,765,922,1079],['B','N',',','.','/','?']):capkey(b,x,561,0,l,102)
    capkey(b,445,561,angle,'M',112,h)
    return b
def room8(f,base):
    if f<=7753:return I.open(HERE/f'tuft/{f}.png').convert('RGB')
    if f>=7832:return base
    lev=q(f,7756,7763);flip=q(f,7764,7768);camera=q(f,7773,7782)
    ang=11.5*(1-lev+flip)+4*sin(pi*q(f,7766,7771))
    C=cv.getRotationMatrix2D((445,561),-11.5*camera,1.)
    b=move(room(),C,cv.BORDER_REPLICATE).convert('RGBA')
    z,A,pin,bun=pose8(min(f,7802))
    M=C@np.vstack([A,[0,0,1]])
    s=M@[*pin,1];p=M@[*bun,1]
    # Hide the lower bust behind the desktop, leave only the index over the keys.
    keys=keyboard(round(ang,3),round(6*(lev-flip))).copy()
    actor=move(z,M)
    if f<7770:
        local=move(z,A)
        yy,xx=np.mgrid[0:720,0:1280]
        rgb=np.array(local)
        # Only actual skin crosses the lip. Keep the sleeve behind the keyboard.
        skin=((rgb[:,:,0]>152)&(rgb[:,:,1]>118)&(rgb[:,:,2]<rgb[:,:,1]+12)).astype('uint8')
        overlap=(xx<673)&(yy>=476)&(yy<570)&(cv.dilate(skin,np.ones((5,5),'uint8'))>0)
        m=np.where(overlap,np.asarray(local.getchannel('A')),0).astype('uint8')
        if f>=7759:keys.putalpha(I.fromarray(cv.subtract(np.asarray(keys.getchannel('A')),m)))
    memory(b,actor,f,8,tuple(s),tuple(p),103,-11.5*camera-6.3*q(f,7783,7791))
    if 7795<=f<=7802:
        # The intact face is closer to camera than flying side-lock fragments.
        keep=I.new('L',actor.size)
        D.Draw(keep).ellipse((743,277,932,454),255)
        keep=keep.filter(ImageFilter.GaussianBlur(3))
        b.paste(actor,(0,0),I.fromarray(cv.min(np.array(keep),np.array(actor.getchannel('A')))))
    put(b,move(keys,C),0,0)
    if f<=7829:
        D.Draw(b).rectangle((34,31,597,84),P)
        lyrics(b,f,[(7735,"You're"),(7742,'the'),(7749,'only'),(7759,'perfect'),(7786,'human'),(7808,'for'),(7819,'me')],42,57)
    x=round(375-215*q(f,7772,7784))
    D.Draw(b).rounded_rectangle((x-92,169,x+92,223),7,N)
    txt(b,x,193,'(^  M)',30,W)
    ln(b,[(x-9,197),(x-9,181),(x-18,190),(x-9,181),(x,190)],W,3)
    return b
def render(f,base):
    if 7727<=f<=7857:return room8(f,base).convert('RGB')
    if 8273<=f<=8426:return last(f,base).convert('RGB')
    if 6500<=f<=6644:return water(f,base).convert('RGB')
    raise ValueError(f)



# The accepted tilted arm and reflected hand use the source R4/A drawing.
wet=dict(support, R=ART/'A20_hands_NAI_R4_07',VERSION='A',w={'art':art},glove=support['glove'],blank=clear)
# src() in glove keeps its own R2 namespace for 07A / B / D.
include(wet['R']/'water.py','arm back cuff draw_hand tilt dip action waterlight'.split(),wet)
@lru_cache(1)
def clean_reflection():
    a=art('91/cache/portrait.png').copy()
    patch(a,[(434,153),(452,191),(483,203),(466,225),(454,272),(427,232),(387,216),(425,194)],331,0,1,0.,4)
    return trimwhite(a).resize((334,350),L).transpose(I.Transpose.FLIP_TOP_BOTTOM)
wet['portrait']=clean_reflection

@lru_cache(1)
def opening_wipe():
    raw=cv.VideoCapture(str(next((V/'assembly_19').glob('*A19.mp4'))))
    raw.set(cv.CAP_PROP_POS_FRAMES,6500)
    frames=[]
    for n in range(23):
        ok,a=raw.read()
        if not ok:raise IOError(6500+n)
        frames.append(I.fromarray(cv.cvtColor(a,cv.COLOR_BGR2RGB)))
    raw.release()
    return frames

def water(f,base):
    if f>=6635:return base
    b=sheet(7).convert('RGBA')
    u=q(f,6573,6603);x=round(364+23*(q(f,6500,6522)-u));y=round(362-16*(1-u))
    tank(b,x,y,False);tank(b,924,362,True)
    for a in (0,1):txt(b,357+a*565,626,('CASTOR   /   01','POLLUX   /   02')[a],18,C)
    for j in range(4):
        r=((f-6500+j*11)*4)%177
        if r>4:D.Draw(b).arc((x-r,y-r,x+r,y+r),35+j*80,136+j*80,'#d9eee5',2)
    z=clear()
    layer,hx,hy=wet['action'](f)
    sx,sy=wet['waterlight'](z,f,x,y,layer,hx,hy)
    if f<6559:el(b,1095,239,10,13,'#5d909e');el(b,1093,235,4,4,W,None)
    # Retain the roughly quarter-transparent reflection. Behind the finest strands
    # the far side of the coiled lock closes the narrow gaps in the water plate.
    bx,by=round(sx+27),round(sy-8)
    if f>=6578:
        r=I.new('L',(45,61));D.Draw(r).ellipse((6,4,38,56),193)
        r=r.filter(ImageFilter.GaussianBlur(.75))
        area=(bx-22,by-30,bx+23,by+31)
        tuft=z.crop(area)
        v=np.array(tuft);ext=np.asarray(r)
        k=np.maximum(ext.astype(np.int16)-v[:,:,3],0)/np.maximum(ext,1)
        v[:,:,:3]=np.round(v[:,:,:3]*(1-k[:,:,None])+np.array([101,56,143])*k[:,:,None]).astype('uint8')
        v[:,:,3]=np.maximum(v[:,:,3],ext)
        z.paste(I.fromarray(v),area[:2])
    memory(b,z,f,7,(sx-4,sy),(bx,by),44,0,True)
    w=q(f,6543,6550);sx=554+71*w;sy=266+128*w
    for k,c in [(20,N),(14,'#b4bacc'),(5,W)]:
        ln(b,[(sx,sy),(sx+20,sy-191+round(34*(q(f,6542,6544)-q(f,6550,6552))))],c,k)
    el(b,sx,sy,28,46,'#c6cbce');el(b,sx,sy,21,37,'#7c8290');el(b,sx-8,sy-15,4,11,W,None)
    if sy>194:
        # Round off the free ferrule, flush with the last visible shaft stroke.
        cy=sy-191+round(34*(q(f,6542,6544)-q(f,6550,6552)))
        el(b,sx+20,cy,9,10,'#b4bacc',N,2)
        el(b,sx+20,cy,4,4,P,N,1)
    if 6516<=f<6578:put(b,layer,0,0)
    if 6511<=f<6523 or f>=6573:pointer(b,x+201+19*u,y+101+89*u,79-99*u)
    if 6504<=f<=6538:D.Draw(b).rectangle((49,48,787,98),P)
    if 6504<=f<=6538:lyrics(b,f,[(6433,'Some'),(6442,'of'),(6450,'us'),(6461,'empty,'),(6486,'some'),(6495,'of'),(6501,'us'),(6513,'filled'),(6521,'up')])
    if f<6523:
        r=round(10+1580*q(f,6500,6523));cx=round(55+330*q(f,6500,6523))
        m=I.new('L',b.size);D.Draw(m).ellipse((cx-r,350-r,cx+r,350+r),255)
        first=opening_wipe()[f-6500].copy()
        if f>=6504:
            # Withdraw the old clause in one piece, before the circle can cut across it.
            first.paste(sheet(7).crop((214,261,395,320)),(214,261))
        first.paste(b,(0,0),m);el(first,cx,350,r,r,None,W,3)
        if f>=6504:
            first.paste(b.crop((0,45,1280,108)),(0,45))
        return first
    if f>=6625:
        t=q(f,6625,6634)
        for j in range(9):
            for k in [0,1]:
                u0=760+(j-4)*60;w0=round(232*t)
                ln(b,[(u0,580-w0),(u0,580+w0)] if k==0 else [(760-w0,580+60*(j-4)),(760+w0,580+60*(j-4))],Q,1)
    return b
from types import SimpleNamespace
wet['support']=SimpleNamespace(glove=support['glove'])
wet['put']=lambda b,i,x=0,y=0:put(b,i,x,y)

