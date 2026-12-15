"""Vector mechanism at 720p screen units, drawn in layers into supersampled Skia."""
import plate as p
from plate import sk,box,dot,oval,line,ln,poly,grad,a,tr,clip,paint,rect,cache,seq,q,mix,steelbar
from math import *
from motion import state,pointer
from glyphs import draw_face
INK='#13182a'
FILL='#15192a'
DEEP='#101427'
HI='#fcf9f3'
FOIL='#bccde1'
TEAL='#9fe0d2'
MUTE='#68789b'
LAV='#ceb9e5'
LIGHT='#f6e5fc'
DARK='#433962'
MID='#8a75a9'
def shadow(x,y,w,h,r,sigma,alpha,color='#070b19'):
    if alpha<=0 or w<=0 or h<=0:return
    style=paint(a(color,alpha))
    if sigma>.18:style.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,sigma,True))
    p.b.drawRoundRect(rect(x,y,w,h),r,r,style)

def chrome(x,y,w,h):
    return grad(x,y,x+w,y+h,'#46577b','#95adcb','#f2f4f0','#8190ac','#e1e8ef','#8194b2','#556289',
                stops=[0,.17,.32,.64,.82,.87,1])
def screw(x,y,r,an):
    with tr(x,y,an,r/10):
        dot(0,1.25,10.7,a(HI,.74))
        dot(0,0,10.4,INK)
        dot(0,-.3,8.2,chrome(-9,-9,18,18))
        p.arc(0,0,7.8,203,102,HI,.9)
        line(-5.7,.8,5.7,.8,a(HI,.72),1.9)
        line(-5.7,-.2,5.7,-.2,INK,2.5)

@cache(None)
def label():
    # A transient quotation of the source hint, using vector Chinese glyphs
    # from the local system. It folds under the left cheek of the case.
    font=sk.Typeface.MakeFromFile('./inputs/Windows/Fonts/msyh.ttc',0)
    if font is None:font=sk.Typeface.MakeFromName('Microsoft YaHei',sk.FontStyle.Normal())
    ff=sk.Font(font,200);ff.setLinearMetrics(True)
    ids=ff.textToGlyphs('切换模型'); assert len(ids)==4 and min(ids)>0
    shape=sk.Path()
    for i,g in enumerate(ids):shape.addPath(ff.getPath(g),200*i,0)
    bounds=shape.computeTightBounds()
    return shape,bounds

def cap(t):
    f=t.f;k=t.k; l=t.label; w=t.w/k; h=144; x=-w/2; y=-h/2
    depth=18-7*t.load
    with tr(t.x+5*k,t.y+(12+10*(1-t.load))*k,t.ang,k):
        shadow(x-6,y-3,w+16,h+depth+11,23,12,.46)
    with tr(t.x,t.y,t.ang,k):
        shadow(x-2,y+8,w+7,h+depth,24,3,.68)
        # A shallow contact skirt. The lavender plastic has a matte bevel and
        # a slotted return flange, sitting over the two hinged steel saddles.
        box(x-1,y+depth-1,w+2,h+1,INK,INK,3,23)
        box(x+1,y+depth-2,w-2,h,grad(x,0,-x,0,DARK,MID,'#675686','#9883ae','#564371',DARK),INK,2,20)
        with tr():
            clip(x+20,62,w-40,7+depth)
            for i in range(-int(w/2)+15,int(w/2),10):
                line(i,63,i-6,89,a(INK,.62),2.1)
                line(i+2,68,i-4,89,a(LIGHT,.4),1)
        line(x+25,67+depth,-x-25,67+depth,a(LAV,.63),1.2)
        box(x,y+3,w,h,grad(0,y,0,-y,LAV,'#74608e',DARK),INK,3,22)
        box(x,y,w,h,grad(0,y,0,-y,LIGHT,'#cbb8e5','#ae96cb','#8371a3',
                            stops=[0,.1,.78,1]),INK,2.6,22)
        box(x+3.5,y+3.5,w-7,h-7,None,a(HI,.75),1.7,19)
        box(x+6,y+6,w-12,h-12,None,a(MID,.8),1,16)
        # Inlaid black tooltip. Keep the sign itself stark, completely unlit
        # from the sides. The rim receives the metal speculars instead.
        edge=46
        iw=w-2*edge
        box(x+edge-4,-65,iw+8,134,a(LIGHT,.83),None,1,20)
        box(x+edge-4,-68,iw+8,134,grad(0,-68,0,66,'#302548','#5c4d78','#75678d'),None,1,20)
        box(x+edge-1.5,-65.5,iw+3,129.5,INK,INK,1.3,17)
        box(x+edge,-64,iw,127.4,grad(0,-64,0,64,'#141625','#151727','#191d30'),None,1,15)
        with tr():
            p.crop(sk.Path().addRoundRect(rect(x+edge+1,-63,iw-2,125),15,15))
            phase=seq(f,4766,-440,4776,320,4801,486,4818,520)
            line(x+edge+12,-62,-x-edge-12,-62,a(FOIL,.37),1)
            if -300<phase<280:line(phase-53,-62,phase+65,-62,a(HI,.6),2)
            line(x+edge+12,60,-x-edge-12,60,a(MUTE,.44),1.3)
            cx=l*156
            if l>0:
                shape,bounds=label()
                # Letters and the closing label pass behind the window edge.
                tx=cx-116-148-290*(1-l)
                with tr(tx,0,0,292/bounds.width(),69/bounds.height()):
                    with tr(-bounds.centerX(),-bounds.centerY()):
                        p.path(shape,HI,HI,1.2)
            draw_face(cx,0,t.unit()/k,HI)
        for d in (-1,1):
            sx=d*(w/2-24)
            screw(sx,0,9.2,-36 if d<0 else 32)
            for s in (-1,1):
                for off in [28,36,44]:
                    yy=s*off
                    line(sx-6,yy+1,sx+6,yy+1,a(LIGHT,.84),2)
                    line(sx-6,yy,sx+6,yy,a(DARK,.9),2)
        # Score the outer lip so the arrow touches the physical chamfer.
        line(x+24,y+1.8,-x-24,y+1.8,HI,1.6)
        line(x+20,70,-x-20,70,a(DARK,.89),2.4)

def rail(t):
    left,_=t.toe(-1);right,_=t.toe(1)
    k=t.k
    y=627; x=left-84*k;w=right-left+168*k
    shadow(x+4,y-7*k,w,20*k,5,5*k,.55)
    box(x,y-10*k,w,17*k,grad(x,0,x+w,0,MUTE,FOIL,MUTE,FOIL,MUTE),INK,2*k,2*k)
    box(x+5*k,y-7*k,w-10*k,10*k,'#303a56',INK,1*k,1*k)
    line(x+4*k,y-8.6*k,x+w-4*k,y-8.6*k,a(HI,.92),1*k)
    # Narrow engraved tie bar between the fixed feet.
    for i in range(-11,12):
        u=t.x+i*(t.gap-62*k)/12
        line(u,y+1*k,u,y-(5 if i%5==0 else 2)*k,a(FOIL,.83),1.1*k)
    for d,X in ((-1,left),(1,right)):
        with tr(X,y,0,k):
            shadow(-55,-20,116,22,3,3,.6)
            box(-62,-18,124,21,chrome(-62,0,124,0),INK,2,3)
            box(-63,-18,126,4,FOIL,INK,1.3,1)
            line(-61,-17,61,-17,HI,1)
            for ix in range(-38,39,5):
                line(ix,1,ix,-6 if ix%10 else -10,INK,1)
            for j in (-50,50):screw(j,-6,5,-30+25*d)
            box(-45,-26,90,9,DARK,INK,1.5,2)
            box(-44,-25,88,3,LAV)
            box(-40,-27,80,2,INK)
def helix(t,d):
    # Each return spring has its own live pitch. The rear turns disappear
    # behind a telescoping guide. The exposed near turns cover that guide.
    k=t.k
    x,y=t.mount(d); bx,by=t.toe(d)
    by-=26*k
    h=by-y
    if h<.2:return
    theta=degrees(atan2(x-bx,by-y))
    length=hypot(bx-x,by-y)
    with tr(x,y,theta,k):
        h=length/k
        n=6;pitch=h/n
        load=min(max((135-h)/100,0),1)
        w=34
        shadow(-w+2,0,2*w+8,h,7,5,.36)
        width=max(1.8,min(7,pitch*.78))
        def coil(i,near):
            # A half-ellipse with a tangent reversal at either end of a turn.
            y0=pitch*i
            path=sk.Path()
            direction=1 if near else -1
            for j in range(21):
                u=j/20
                xx=-direction*w*cos(pi*u)
                yy=y0+pitch*u*.5
                (path.moveTo if j==0 else path.lineTo)(xx,yy)
            p.path(path,None,INK,width+2.4)
            if near:
                p.path(path,None,chrome(-w,y0,2*w,4),width)
                if width>=3:
                    with tr(0,-width*.29):p.path(path,None,a('#f4f4fc',.82),max(.78,width*.18))
            else:
                p.path(path,None,grad(-w,0,w,0,'#5d6b88','#313a55','#465470','#8794ac'),width*.9)
        for i in range(n):coil(i+.5,False)
        box(-8,-1,16,h+1,chrome(-8,0,16,0),INK,1.5)
        box(-13,h*.54,26,h*.46+2,grad(-13,0,13,0,'#222b42','#4c6479','#8292a6','#29344b'),INK,1.5,2)
        line(-10,h*.54+1,10,h*.54+1,TEAL,1.5)
        for i in range(n):coil(i,True)
        box(-w-7,0,2*w+14,max(.01,min(h,35)),grad(0,0,0,max(.1,min(h,35)),a('#080b1c',.67),a(INK,0)))
        box(-w-6,max(0,h-11),2*w+12,min(h,11),grad(0,h-11,0,h,a(INK,0),a(INK,.42)))
    with tr(x,y,0,k):
        box(-42,-7,84,10,chrome(-42,0,84,0),INK,2,2)
        line(-39,-5,39,-5,HI,1.2)
        box(-27,-13,54,6,DARK,INK,1.4,2)
        shadow(-40,-10,78,10,4,2,.65)
        with tr(0,-8,t.ang):
            box(-28,-22,56,21,chrome(-28,0,56,0),INK,1.8,5)
            dot(0,-2,7.7,INK)
            screw(0,-2,6.5,30)
def arrow(t):
    f=t.f
    x,y,an,size,down=pointer(f,t)
    if down or 4777<=f<=4784 or 4803<=f<=4807 or 4813<=f<=4816:
        if f<4770:
            oval(x+1,y+3,7,3,a(INK,.42))
        else:
            with tr(x,y,t.ang):
                shadow(-22,0,44,6,4,2,.72)
                line(-12,2,12,2,HI,1.75)
            # Displaced shadow on the bevel is clipped optically by the front.
    p.cursor(x,y,an,size,down)
def actor(f):
    t=state(f)
    rail(t)
    for d in (-1,1):helix(t,d)
    cap(t)
    arrow(t)

