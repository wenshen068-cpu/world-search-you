"""A21 R2 • 8–9. Expose the actor only, and add the one enamel star in screen space."""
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
include(BASE,'q put ln el poly font txt lyrics pointer clear art sheet room capkey pet'.split(),globals())
from disperse import memory, TIME, pixel_entry
ranges=[(7727,7831),(8273,8426)]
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
    foreground(b,f)
    if f<=8343:lyrics(b,f,[(8279,'If'),(8316,"you're"),(8323,'a'),(8328,'dog')])
    elif f<=8409:lyrics(b,f,[(8366,'A'),(8372,'little'),(8386,'puppy')])
    elif f>=8418:lyrics(b,f,[(8418,'Going')])
    return b
def move(a,M,edge=cv.BORDER_CONSTANT):
    if a.mode=='RGBA':
        return I.fromarray(cv.warpAffine(np.asarray(a.convert('RGBa')),M,(1280,720),flags=cv.INTER_CUBIC,borderMode=edge),'RGBa').convert('RGBA')
    return I.fromarray(cv.warpAffine(np.asarray(a),M,(1280,720),flags=cv.INTER_CUBIC,borderMode=edge))
@lru_cache(18)
def keyboard(angle,h):
    b=clear();d=D.Draw(b)
    d.rounded_rectangle((16,478,1258,692),26,'#835b62',N,width=4)
    d.rounded_rectangle((18,478,1256,675),26,'#dbb99d',N,width=4)
    for x,l in zip([116,273,608,765,922,1079],['B','N',',','.','/','?']):capkey(b,x,561,0,l,102)
    capkey(b,445,561,angle,'M',112,h)
    return b
def room8(f,base):
    if f<=7753:return I.open(V/f'A21_memory/late/tuft/{f}.png').convert('RGB')
    if f>=7832:return base
    lev=q(f,7759,7763);flip=q(f,7764,7768);camera=q(f,7773,7782)
    ang=11.5*(1-lev+flip)+4*sin(pi*q(f,7766,7771))
    C=cv.getRotationMatrix2D((445,561),-11.5*camera,1.)
    b=move(room(),C,cv.BORDER_REPLICATE).convert('RGBA')
    actor,hand,s,p,angle=pose8(min(f,7802),C)
    keys=keyboard(round(ang,3),round(6*(lev-flip))).copy()
    memory(b,actor,f,8,tuple(s),tuple(p),103,-11.5*camera+angle)
    if 7795<=f<=7802:
        keep=I.new('L',actor.size)
        D.Draw(keep).ellipse((742,273,940,464),255)
        keep=keep.filter(ImageFilter.GaussianBlur(3))
        b.paste(actor,(0,0),I.fromarray(cv.min(np.array(keep),np.array(actor.getchannel('A')))))
    entry,full=TIME[8][:2]
    if entry<f<full:
        # Preserve the fingertip cells crossing the keyboard lip. They already
        # exist in the actor pass. Punch out only the coincident cells of the
        # desktop, using the identical arrival seed, tile scale and grid origin.
        front=clear()
        pixel_entry(front,hand,f,8,entry,full)
        keys.paste((0,0,0,0),(0,0,*keys.size),front.getchannel('A'))
    put(b,move(keys,C),0,0)
    # pose8 includes the entire hand in actor. Until memory() has resolved it,
    # no high-resolution contact shadow or fingertip may bypass pixel_entry.
    if full<=f<=7769:
        # A contact shadow belongs to the key, not to the dissolving figure.
        shadow=I.new('RGBA',b.size,N)
        matte=hand.getchannel('A').filter(ImageFilter.GaussianBlur(3))
        matte.paste(0,(0,0,1280,486))
        shadow.putalpha(matte.point(lambda x:round(.27*x*(q(f,7758,7761)-q(f,7766,7769)))))
        put(b,shadow,1,3)
    if full<=f<=7778:put(b,hand,0,0)
    if f<=7829:
        D.Draw(b).rectangle((34,31,597,84),P)
        lyrics(b,f,[(7735,"You're"),(7742,'the'),(7749,'only'),(7759,'perfect'),(7786,'human'),(7808,'for'),(7819,'me')],42,57)
    x=round(375-215*q(f,7772,7784))
    D.Draw(b).rounded_rectangle((x-92,169,x+92,223),7,N)
    txt(b,x,193,'(^  M)',30,W)
    ln(b,[(x-9,197),(x-9,181),(x-18,190),(x-9,181),(x,190)],W,3)
    return b
def render(f,base):
    if 7727<=f<=7831: b=room8(f,base)
    elif 8273<=f<=8426: b=last(f,base)
    else:raise ValueError(f)
    return I.fromarray(np.maximum(np.asarray(b.convert('RGB')),np.uint8((12,10,24))))

# Analytical in-betweens for ink contours. All positions are in source pixels.
_ts=np.linspace(0,1,19)[1:,None]
_B=np.column_stack(((1-_ts)**3,3*_ts*(1-_ts)**2,3*_ts**2*(1-_ts),_ts**3))
def bez(*a):
    p=np.array(a).reshape(-1,2)
    assert len(p)%3==1, a
    return np.vstack([p[:1]]+[_B@p[i:i+4] for i in range(0,len(p)-1,3)])
def painter(canvas,scale=4,origin=(0,0)):
    d=D.Draw(canvas)
    def draw(pts,fill=None,outline=None,width=1):
        pts=[tuple(x) for x in np.rint((np.array(pts)-origin)*scale).astype(int)]
        if fill:d.polygon(pts,fill)
        if outline:d.line(pts,outline,max(1,round(width*scale)),joint='curve')
    def oval(x,y,r,h,c,o=None,w=1):
        x,y=(x-origin[0])*scale,(y-origin[1])*scale
        d.ellipse((x-r*scale,y-h*scale,x+r*scale,y+h*scale),c,o,width=round(w*scale))
    return draw,oval
def isolate(src,pts):
    m=I.new('L',src.size);D.Draw(m).polygon([tuple(p) for p in pts],255)
    a=src.copy();a.putalpha(I.fromarray(cv.min(np.asarray(m),np.asarray(src.getchannel('A')))))
    return a
def chain(*mats):
    m=np.eye(3)
    for x in mats:m=m@np.vstack([x,[0,0,1]])
    return m[:2]
def rig(src,mat,linear=False):
    # Work on the trimmed plate, keeping subpixel registration.
    x,y,u,v=src.getbbox()
    m=mat.copy();m[:,2]=mat@[x,y,1]
    crop=src.crop((x,y,u,v))
    if linear:
        return I.fromarray(cv.warpAffine(np.asarray(crop.convert('RGBa')),m,(1280,720),flags=cv.INTER_LINEAR),'RGBa').convert('RGBA')
    return move(crop,m)
@lru_cache(1)
def parts8():
    # Single open-eyed drawing throughout. Separate the arm at the sleeve top,
    # the hand at the wrist flexion crease, the chin and the far side-lock.
    a=I.open(ART/'A20_hands_NAI_R1/DUAL_REVIEW/08_7756_layer.png').convert('RGBA')
    patch(a,[(923,134),(953,170),(977,177),(963,197),(971,245),(944,216),(899,209),(923,182)],843,1,1,.0,3)
    patch(a,[(932,216),(945,226),(955,232),(943,243),(943,255),(931,244),(916,239),(931,230)],843,-4,1,0,3)
    a=trimwhite(a)
    # Extend the cropped bust only in the portion occluded by the desk in the source.
    for y in range(479,539):
        a.paste(a.crop((631,477,1190,478)),(631,y))
        a.paste(a.crop((748,477,998,478)),(748+round((y-478)*.55),y))
    edge=[(712,340),(725,344),(744,347),(752,355),(779,364),(797,372),(830,375),(839,383),(852,395),(874,395),(889,399),(915,392),(938,386),(959,387),(976,391),(992,399),(1006,412),(1013,430),(1017,470),(1019,544)]
    # One drawing over the full neck and shoulder, including the original hair tips.
    head=isolate(a,[(676,7),(1200,7),(1200,544),(1005,544),(986,410),(939,391),(889,404),(844,401),(814,380),(762,371),(724,351),(714,331),(676,309)])
    support_hair=clear()
    D.Draw(support_hair).polygon([(725,337),(737,305),(741,355),(768,369),(709,383)],'#0f0819')
    put(support_hair,head,0,0)
    head=support_hair
    lining=clear()
    d=D.Draw(lining)
    d.polygon([(735,354),(807,368),(959,373),(1003,421),(1003,526),(713,524)],'#10011f')
    lock=None
    hand=isolate(a,[(390,301),(662,301),(667,380),(657,389),(643,388),(635,393),(625,403),(619,428),(598,454),(568,483),(397,483)])
    # Restore the sleeve under the wrist with the native cuff edge visible.
    sleeve=isolate(a,[(649,310),*edge,(631,544),(629,393),(645,388),(649,317)])
    d=D.Draw(sleeve)
    d.polygon([(644,329),(654,332),(684,349),(677,387),(663,394),(647,388),(641,389)],'#ffe6c8')
    d.line([(642,389),(648,389),(656,392),(665,397)],'#371a2c',1)
    return head,lining,sleeve,hand,lock

@lru_cache(18)
def expression(blink,joy,laugh):
    a=parts8()[0].copy()
    if not (blink or joy):return a
    left,top=760,248
    zone=a.crop((left,top,921,348)).resize((644,400),L)
    dr,ov=painter(zone,4,(left,top))
    lash='#270c25';skin='#ffe5c8'
    for side in (-1,1):
        # Ink contour follows the original lower lash line as the lid descends.
        if side<0:
            mask=[(769,260),(784,261),(808,264),(817,277),(812,287),(787,288),(773,278)]
            iris=798
        else:
            mask=[(858,275),(869,264),(892,260),(913,259),(912,273),(901,286),(871,285)]
            iris=885
        dr(mask,skin)
        x=838+side*47
        y=272+7*blink-joy*3
        def lashcurve(ax,ay,bx,by,cx,cy,dx,dy):
            return bez(x+side*ax,ay,x+side*bx,by,x+side*cx,cy,x+side*dx,dy)
        upper=lashcurve(-22,y+1,-9,y-8-4*joy,7,y-7-6*joy,26,y-10+10*blink)
        if blink<.93:
            # The iris remains round, clipped by the approaching eyelid.
            extra=20*(1-blink)
            al=I.new('L',zone.size)
            da,_=painter(al,4,(left,top))
            low=lashcurve(-22,y+1,-8,y+extra*.78,11,y+extra*.7,26,y-10+10*blink)
            da(np.vstack([upper,low[::-1]]),255)
            eye=I.new('RGBA',zone.size,'#fff9ee')
            _,eo=painter(eye,4,(left,top))
            eo(iris,269,12,14,'#f400a1' if side<0 else '#ffc138',lash,1.5)
            eo(iris,273,2,6,lash);eo(iris+3,268,1.65,1.6,'#fff9f2')
            zone.paste(eye,(0,0),al)
        lower=lashcurve(-22,y+1,-9,y-3-4*joy,11,y-1-6*joy,26,y-10+10*blink)
        dr(np.vstack([upper,lower[::-1]]),lash)
        dr(lashcurve(7,y-5,17,y-4,19,y-6,24,y-13+5*blink),lash,lash,.65)
        dr(lashcurve(12,y-4,18,y-4,18,y,21,y+3),lash,lash,.5)
        if joy:
            for j in range(3):
                xc=x+side*8+5*j
                dr([(xc,291),(xc-4*joy,295)],None,(242,round(222-65*joy),round(191-50*joy)),1)
    if joy:
        ov(839,331,13,5,skin)
        x=839;y=332-5*joy;w=7+15*joy
        u=bez(x-w,y,x-6,y+3*joy,x+9,y+4*joy,x+w,y-1)
        v=bez(x+w,y-1,x+8,y+19*laugh,x-5,y+22*laugh,x-w,y)
        dr(np.vstack((u,v)),'#89364d','#371932',1.2)
        if laugh>.24:
            dr(bez(x-w+3,y+1,x-6,y+4*joy,x+9,y+4*joy,x+w-3,y),None,'#fff6e1',1.8)
            dr(bez(x-8,y+10*laugh,x-4,y+7*laugh,x+4,y+8*laugh,x+8,y+10*laugh),None,'#ed8990',2)
    a.paste(zone.resize((161,100),L),(left,top))
    return a

def pose8(f,C):
    press=q(f,7756,7763)-q(f,7764,7771)
    release=q(f,7765,7776)
    tilt=q(f,7783,7794)
    blink=q(f,7759,7763)-q(f,7765,7769)+q(f,7786,7791)
    joy=q(f,7787,7794)
    bump=sin(pi*q(f,7789,7796))+.55*sin(pi*q(f,7796,7802))
    head,lining,sleeve,hand,lock=parts8()
    head=expression(round(blink,4),round(joy,4),round(.79*joy+.21*bump,4))
    def trans(pivot,angle,x=0,y=0):
        m=cv.getRotationMatrix2D(pivot,angle,1.)
        m[:,2]+=[x,y]
        return m
    # Damped reaction after the cap springs back. No layer changes on any beat.
    nod=q(f,7756,7765)-q(f,7765,7776)
    angle=-5.1*tilt-.42*nod+.42*sin(pi*q(f,7771,7783))
    body=trans((915,454),.55*press-1.6*tilt,-4*press-5*release-10*tilt,4*press-5*bump)
    headmat=trans((840,355),angle,-2*nod-3*release-15*tilt,3*nod-4*bump+2*tilt)
    sway=sin(pi*q(f,7758,7769))-sin(pi*q(f,7769,7780))-.65*sin(pi*q(f,7785,7799))
    # Lag increases with free hair length. Its root and shoulder contact are fixed.
    head=head.copy()
    yy,xx=np.mgrid[275:544,1030:1210].astype('f')
    drift=np.clip((xx-1030)/148,0,1)**1.75*sway
    curl=cv.remap(np.asarray(head.convert('RGBa')),xx+6*drift,yy+8*drift,cv.INTER_CUBIC)
    head.paste(I.fromarray(curl,'RGBa').convert('RGBA'),(1030,275))
    armmat=chain(body,trans((975,429),2.6*press-1.6*release-.7*bump,7*press,-2*press))
    handmat=chain(armmat,trans((646,358),7.5*press-3.8*release-.45*bump))
    z=clear()
    for part,M in [(lining,body),(head,headmat),(sleeve,armmat)]:
        put(z,rig(part,chain(C,M)),0,0)
    h=rig(hand,chain(C,handmat),True)
    put(z,h,0,0)
    # The upper joint is already below the face. Re-ink only the knuckle area
    # that crosses the desktop after compositing the board.
    h=h.copy()
    h.paste((0,0,0,0),(0,0,1280,425))
    m=chain(C,headmat)
    return z,h,m@[949,187,1],m@[1014,164,1],angle


# FOREST_PUPPY. The new dog stays on a separate focal plane. Interpolate
# ink contours, not rendered poses. The nose, forefeet and heels have distinct
# time curves. All support points are in world coordinates on the floor.
RUSSET='#e89354'; VELVET='#a94d28'; CREAM='#fceada'; PEN='#20131a'
@lru_cache(1)
def ears9():
    ear=pet('turn').copy()
    arc=bez(220,73,191,109,220,153,221,164,237,190,233,200,231,209,
            245,240,251,271,238,291,265,359,219,408,182,410,166,437,20,432,0,393)
    ear=isolate(ear,[(0,70),(136,41),(203,51),*arc,(0,71)])
    return ear,pet('ear_R').copy(),pet('tail').copy()
def side_head(im,draw,oval,u,hx,hy,lift):
    ink=PEN
    # Head turn around the cervical joint, in local coordinates 0..160 x 0..130.
    def point(x,y,a,b):return np.array([x+(a-x)*u+hx,y+(b-y)*u+hy])
    def curve(start,finish):
        return bez(*((np.array(start)*(1-u)+np.array(finish)*u).reshape(-1,2)+[hx,hy]).ravel())
    def draw_piece(p,x,y,w,h,angle=0):
        a=p.resize((round(w*3),round(h*3)),L)
        if angle:a=a.rotate(angle,I.Resampling.BICUBIC,center=(a.width*.55,40),expand=False)
        put(im,a,(x+hx)*3,(y+hy-280)*3)
    near,far,_=ears9()
    draw_piece(far,134-35*u,5+30*u,74-38*u,168-66*u)
    outline=curve([55,8, 91,-9,133,1,146,12, 163,21,166,43,165,60,
             166,70,167,79,167,90, 168,106,152,117,138,119, 125,127,104,125,87,119,
             69,110,47,84,45,57, 44,33,43,20,55,8],
            [43,18, 70,1,99,-2,119,15, 139,23,140,46,143,55,
             146,63,157,57,165,62, 167,82,164,99,142,103, 118,108,130,125,106,126,
             86,125,40,109,37,81, 32,57,22,29,43,18])
    draw(outline,RUSSET)
    # The far eye rotates out of view behind the growing muzzle.
    def eye(cx,cy,rx,ry,depth):
        if rx<1.8:return
        oval(cx,cy,rx,ry,'#f9ab36',ink,1.5)
        oval(cx+rx*.2,cy-ry*.32,rx*.77,ry*.72,'#1b1010')
        oval(cx+rx*.30,cy-ry*.49,rx*.215,ry*.205,'#fffff9')
        if depth:
            draw(bez(cx-rx,cy+1,cx-rx*.9,cy-ry*1.1,cx+rx*.37,cy-ry*1.35,cx+rx*.72,cy-ry*.65),None,ink,2.1)
            draw(bez(cx-rx-7,cy-ry-6,cx-rx-6,cy-ry-14,cx,cy-ry-22,cx+3,cy-ry-15),None,ink,1.15)
    eye(*point(145,60,144,49),10*(1-q(u,.22,.76)),11-5*q(u,.22,.76),False)
    blaze=curve([84,6, 102,-1,118,3,119,16, 128,14,115,42,126,60,
                 135,73,158,82,157,104, 145,121,111,127,90,117,
                 78,95,109,80,109,57, 110,37,101,17,84,6],
                [57,15, 88,0,104,9,117,14, 144,29,138,54,146,58,
                 153,64,174,51,161,85, 153,109,118,97,111,125,
                 93,112,105,108,119,87, 149,47,127,9,57,15])
    draw(blaze,CREAM)
    # White blaze runs on into the jowl. The underside follows the chin.
    fill=curve([83,114,100,126,137,128,155,109,157,106,159,99,157,92,142,86,117,87,83,114],
               [73,103,105,130,113,139,126,110,135,103,165,101,162,76,139,82,113,98,73,103])
    draw(fill,CREAM)
    draw(outline,None,ink,1.4)
    top=curve([76,10,86,3,95,6,97,6,95,2,91,1,89,1,95,0,100,1,104,3,101,0,99,-1,97,-1,109,-2,115,3,119,9],
              [58,12,64,8,75,9,79,9,75,6,72,5,67,5,74,2,80,2,88,5,85,2,80,1,78,1,99,-2,109,7,119,16])
    draw(top,CREAM,ink,1.15)
    eye(*point(87,69,124,60),11.7-u*2,12+1.5*u,True)
    nx,ny=point(124,79,161,65)
    oval(nx,ny,11-5*u,7,'#1e1414',ink,.7)
    oval(nx+2,ny-4,2.6-u,1.45,'#fff8f3')
    draw(curve([124,84,124,97,115,105,110,100],[165,66,165,81,161,85,151,88]),None,ink,1.3)
    draw(curve([123,93,126,101,132,104,139,98],[165,80,165,82,162,85,158,85]),None,ink,1.25)
    # The leading ear keeps the same tuft contours all the way through the turn.
    # Complete the bridge into the ear without changing the facial markings.
    draw(curve([45,31,54,20,63,14,84,12,78,22,63,30,62,43],
               [36,42,55,20,67,15,76,16,83,19,72,26,68,46]),RUSSET)
    # Chest fur extends behind the ear, so turning never uncovers the paper.
    draw(curve([34,45,57,58,26,118,60,139,63,129,69,119,80,117,60,97,75,47,34,45],
               [39,49,23,69,28,126,63,146,72,138,80,119,103,111,77,96,87,43,39,49]),VELVET)
    draw_piece(near,-3+4*u,0-1.5*u,111+53*u,188-16*u)
    x,y=point(60,30,83,30)
    draw(bez(x-10,y+12,x-3,y-11,x+5,y-4,x+15,y-13,x+7,y-6,x+7,y-1,x+5,y+6,x+13,y-5,x+22,y-3,x+26,y-7,x+17,y,x+14,y+11,x+11,y+18),VELVET)
    draw(bez(x+4,y+1,x-1,y+10,x+5,y+25,x+12,y+32),None,'#5c281d',.9)

@lru_cache(100)
def puppy(f):
    size=(508,345)
    im=I.new('RGBA',(size[0]*3,size[1]*3))
    dr,ov=painter(im,3,(0,280))
    # A short reach clear of the cursor. Then plant the near paw, roll the
    # shoulders up over it and tuck the hind hock a few frames later.
    step=q(f,8327,8344);lift=sin(pi*step)
    arm=q(f,8338,8354)
    hip=q(f,8334,8358)
    chest=q(f,8333,8353)
    yaw=q(f,8337,8357)
    rock=sin(pi*q(f,8351,8359))

    def line(a,b,t=chest,fill=CREAM,stroke=PEN,width=1.4):
        pts=bez(*(np.array(a)*(1-t)+np.array(b)*t))
        dr(pts,fill,stroke,width)
    def mark(*xy,w=.9,col=PEN):dr(bez(*xy),None,col,w)
    # Tail is articulated at its actual root, just under the rump.
    x=116+119*hip;y=517+7*hip
    tail=ears9()[2].resize((316,432),L)
    sw=-7*hip+4*sin(pi*step)+3*sin(pi*q(f,8338,8355))
    tip=I.new('RGBA',(460,525));put(tip,tail,70,20)
    if sw:tip=tip.rotate(-sw,I.Resampling.BICUBIC,center=(298,410))
    put(im,tip,(x-71)*3-70,(y-280-134)*3-20)
    # Far foreleg and underside of the far paw. The toes curl under on landing.
    px=390-42*arm+15*lift-11*sin(pi*arm);py=599-54*lift-4*arm-7*sin(pi*arm)
    dr(bez(345,478-33*chest,359,492-41*chest,px-18,py-44,px+8,py-25,
           px+29,py-25,px+33,py-3,px+22,py-1,px-8,py+3,px-42,py+5,px-45,py-18,
           px-56,py-34,287,530-35*chest,320,486-33*chest), '#f1decc',PEN,1.5)
    pad=1-q(f,8339,8349)
    # The retreating sole foreshortens vertically, while the paw keeps its girth.
    dr(bez(px-33,py-12,px-34,py-34-12*pad,px-2,py-27-19*pad,px+8,py-25-19*pad,
           px+27,py-25-19*pad,px+33,py-13-20*pad,px+35,py-14,
           px+34,py-3,px+20,py+1,px+10,py+1,px-13,py+3,px-22,py-4,px-33,py-12),CREAM)
    mark(px+8,py-25-19*pad,px+27,py-25-19*pad,px+33,py-13-20*pad,px+35,py-14,
         px+34,py-3,px+20,py+1,px+10,py+1,px-13,py+3,px-22,py-4,px-33,py-12,w=1.25)
    mark(px-23,py-27-9*pad,px-17,py-28-16*pad,px-2,py-27-19*pad,px+8,py-25-19*pad,w=1.15*pad)
    if pad>.04:
        for xx,yy in [(-10,-29),(5,-34),(21,-29)]:
            ov(px+xx,py-3+(yy+3)*pad,5+pad,5*pad,'#f4b59b',PEN,.8*pad)
        ov(px+6,py-1-12*pad,11,6*pad,'#f4b59b',PEN,.8*pad)
    for j in (0,8):
        mark(px+9+j,py-2-17*(1-pad),px+15+j,py-1-14*(1-pad),px+16+j,py-5*(1-pad),px+13+j,py,w=.9*(1-pad))
    # Rolling contact of the back foot, followed by the curved belly and spine.
    xx=136+141*hip
    ov(xx,578,40,14,'#e6cebc',PEN,1.25)
    line([72,557, 87,404,225,493,264,461, 292,446,308,444,350,450,
          376,452,370,509,364,531, 344,583,292,579,225,589, 163,594,105,586,69,563],
         [204,552, 221,481,262,471,306,455, 330,440,341,416,375,418,
          395,450,396,505,367,517, 347,541,330,560,288,575, 258,590,215,578,207,562],hip)
    line([72,557,87,404,225,493,264,461,284,460,268,499,243,516,
          253,506,249,508,245,517,223,536,223,523,206,548,213,538,213,542,210,548,173,523,143,541,72,557],
         [204,552,221,481,262,471,306,455,308,460,314,479,303,502,
          307,490,311,485,311,482,309,508,293,512,291,515,296,512,297,509,297,507,256,536,228,532,204,552],hip,RUSSET,None)
    line([72,557,87,404,225,493,264,461,275,455,296,448,306,449],
         [204,552,221,481,262,471,306,455,319,446,326,436,334,429],hip,None,PEN,1.6)
    # Haunch and hock, rear toes stay on the floor.
    x=54+138*hip
    def leg(*pts,fill=CREAM,outline=PEN,w=1.3):
        dr(bez(*(np.array(pts).reshape(-1,2)+[x,0]).ravel()),fill,outline,w)
    leg(27,531,22,552,-12,569,7,582,11,591,21,588,27,593,
        31,601,63,594,93,599,110,600,118,587,104,578,102,573,94,574,87,573,
        119,560,108,516,84,502,73,490,59,484,52,486)
    leg(10,561,20,556,29,542,27,531,35,499,52,489,56,489,50,491,50,498,49,499,61,491,66,493,68,492,
        57,496,53,500,51,503,77,491,89,511,93,530,80,516,77,520,73,519,86,521,65,545,58,548,
        53,552,46,548,41,561,44,553,43,556,40,559,31,577,17,570,19,587,10,588,-1,579,10,561,fill=RUSSET,outline=None)
    leg(25,532,20,557,-9,566,7,582,10,588,16,589,21,590,fill=None)
    leg(23,593,17,585,23,576,28,574,fill=None,w=1)
    for j in [0,8]:
        leg(91+j,597,96+j,592,93+j,585,87+j,581,fill=None,w=1.1)
    leg(51,575,61,568,69,575,87,573,fill=None,w=1)
    leg(44,567,45,560,53,556,58,555,fill=None,w=.75)
    leg(35,509,37,503,43,501,46,500,outline='#9b512e',fill=None,w=.8)
    leg(29,571,29,565,32,562,37,559,outline='#b9704b',fill=None,w=.8)
    leg(66,566,72,566,76,565,80,563,outline='#9b553e',fill=None,w=.7)
    # Near foreleg folds from an extended elbow underneath the shoulder.
    line([261,499,255,512,218,533,206,557,192,578,209,594,226,594,
          254,599,276,594,301,601,326,605,346,593,331,576,
          324,564,311,566,304,565,290,546,308,543,325,522,339,501,337,502,338,482],
         [320,470,304,496,303,525,309,547,311,568,308,595,324,600,
          328,602,336,603,342,602,360,602,368,593,356,581,
          351,576,347,576,342,576,344,556,342,539,352,523,359,511,364,502,364,478],arm)
    line([208,580,205,553,225,535,258,517,253,521,253,527,244,538,
          261,519,283,521,282,512,276,529,228,543,221,567,214,579,220,581,219,586],
         [317,506,321,479,332,479,339,479,331,487,336,486,330,492,
          335,489,345,483,349,475,345,489,326,489,322,496,324,491,323,491,319,496],arm,'#eb9d66',None)
    line([228,573,233,564,243,567,248,560,243,566,240,566,247,564,242,567,235,568,228,573],
         [312,531,313,520,313,519,319,513,316,518,313,525,319,519,317,525,315,522,312,531],arm,'#ba855f',None)
    line([209,584,209,577,210,572,215,568],[315,549,314,540,315,536,316,534],arm,None,'#ac6348',.7)
    x,y=304+38*arm,565+11*arm
    for j in [0,10]:
        mark(x+3+j*.9,y+6,x+11+j*.8,y+9,x+12+j*.7,597,x+9+j*.6,600-3*arm-j*.16,w=1.1)
    mark(x-14,y+3,x-9,y+2,x-7,y-1,x+2,y)
    # Collar, head, drooping ears and the swinging identification tag move on
    # separate pivots. Text is typeset only after the paper settles in its frame.
    hx=213+45*yaw;hy=354-41*chest+4*rock-6*lift
    # Stitch the shoulder to the collar, drawn behind the lower jowl.
    dr(bez(hx+57,hy+92,hx+68,hy+133,285,491,292,499,318,528,342,488,360,470,
            hx+148,hy+137,hx+122,hy+117,hx+127,hy+84),CREAM)
    ov(hx+108-11*yaw,hy+126,38-5*yaw,15,'#3f3763',PEN,1.5)
    side_head(im,dr,ov,yaw,hx,hy,lift)
    cx=323+35*chest;cy=529-49*chest+2*rock-7*lift
    mark(hx+105,hy+130,cx-8,cy-30,cx-10,cy-15,cx-20,cy+6,w=2.2,col=N)
    width=round(198-32*chest)
    tag=I.new('RGBA',(width*3,51*3))
    dt,ot=painter(tag,3)
    dt([(1,16),(12,6),(width-2,6),(width-2,44),(12,44),(1,35),(1,16)],'#f1bc9c',N,2)
    ot(13,25,4.5,4.5,P,N,1.2)
    typ=I.new('RGBA',(550,98))
    txt(typ,275,46,'FOREST_PUPPY',72,N)
    put(tag,typ.resize(((width-28)*3,round(92-11*chest)),L),66,32+4*chest)
    tag=tag.rotate(2+8*lift+7*sin(pi*arm)-2*chest,I.Resampling.BICUBIC,expand=True)
    put(im,tag,cx*3-tag.width/2,(cy-280)*3-tag.height/2)
    return im.resize(size,L)
def foreground(b,f):
    t=q(f,8273,8311);step=q(f,8327,8344);hip=q(f,8334,8358)
    x=round(-485*(1-t)-8*(1-step));y=round(-6*sin(4*pi*t))
    el(b,x+244+52*hip,605+y,214-69*hip,9-2*hip,'#a48c79',None)
    put(b,puppy(min(8359,max(8327,f))),x,y+280)
    lean=q(f,8304,8326); evade=q(f,8344,8355)
    pointer(b,486-100*lean+34*evade,482+116*lean-38*evade,18,.92)

