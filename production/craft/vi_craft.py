"""VI / The wooden trestle, enamelled return press and brass train.
The caller owns the camera, palette, pins, action, type and cursor.
All surface coordinates below are in the original 1280 x 720 drawing.
"""
from math import atan2, cos, degrees, exp, hypot, pi, radians, sin, sqrt
from random import Random
from functools import lru_cache


def install(g):
    if getattr(g, '_bench_fitted', False):
        return
    sk=g.sk
    grad,rad,a,tr=g.grad,g.rad,g.a,g.tr
    N,D,W,L,G,H,K,V,B=g.N,g.D,g.W,g.L,g.G,g.H,g.K,g.V,g.B
    q,pol,mix=g.q,g.pol,g.mix
    box,poly,ln,line,dot,arc=g.box,g.poly,g.ln,g.line,g.dot,g.arc
    path,oval=g.path,g.oval
    copper='#9a4f2d'
    violet='#6a518f'
    apricot='#ffcc82'
    pearl='#fff5ca'
    iron='#433553'
    brass='#db9345'
    def rolled(x,y,w,h):
        return grad(x,y,x+w,y+h,'#74402b','#d4893f','#ffe48c','#fcce70','#ad5c2b','#ffc460','#fceabd','#9e562b')
    def nickel(x,y,w,h):
        return grad(x,y,x+w,y+h,'#655772','#fce7c5','#fffbf0','#afa8b7','#625771','#b5b4c3')
    def screw(x,y,r,tilt=0):
        # The shoulder is wider than the countersunk screw and catches
        # the low light. The slot does not protrude through the washer.
        with tr(x,y,tilt,r*.05):
            dot(1,3,21,K)
            dot(0,0,20,grad(-12,-16,14,16,'#50344b',N,'#deb485'),K,1.45)
            dot(0,0,16,grad(-13,-9,9,15,'#92512a',pearl,'#edab4d','#6f3d32'),N,1.6)
            arc(0,0,13.5,196,83,W,1.3)
            line(-9,9,9,-6,pearl,3)
            line(-10,8,9,-8,K,3.8)
    @lru_cache(None)
    def grain(seed):
        # Long growth rings bend around the same embedded branch. The
        # annual bands and fine pores stay registered during the pan.
        rnd=Random(seed)
        center,root={41:(132,503),9:(84,397),28:(198,415),54:(92,369),72:(118,199)}.get(seed,(174,548))
        marks=[]
        for i in range(79):
            x=i*4.7-19+rnd.uniform(-1.9,1.9)
            amp=rnd.uniform(2,6)
            slope=rnd.uniform(-.007,.007)
            pts=[]
            for j in range(48):
                y=j*18
                v=y-root
                dx=x-center
                crest=exp(-abs(dx/88)-v*v/(143*143))
                bend=(1 if dx>0 else -1)*(42-abs(dx)*.13)*crest
                u=x+amp*sin(.013*y+.015*x)+3*sin(y*.032+x*.014)+bend+slope*v
                pts.append((u,y))
            p=sk.Path().moveTo(*pts[0])
            for j in range(1,len(pts)-1):
                u,y=pts[j];xx,yy=pts[j+1]
                p.quadTo(u,y,(u+xx)*.5,(y+yy)*.5)
            marks.append((p,i%6,rnd.uniform(.42,1.65)))
        knots=[]
        for j in range(8):
            v=3.7+j*4.3
            p=sk.Path().moveTo(0,-v*3.28)
            p.cubicTo(v*.78,-v*1.7,v*1.22,-v*.55,v*.88,v*.61)
            p.cubicTo(v*.63,v*1.49,v*.36,v*1.83,-v*.09,v*2.28)
            p.cubicTo(-v*1.16,v*.69,-v*.95,-v*.81,0,-v*3.28).close()
            knots.append(p)
        return marks,knots,center,root

    def timber(points,base,inkcol,seed,along=False,shine=0):
        if along:points=[points[i] for i in [1,2,3,0]]
        with g.project(320,800,points):
            box(0,0,320,800,grad(0,0,320,0,inkcol,base,base,inkcol),N,5.6)
            g.clip(1,1,318,798)
            marks,knots,u,v=grain(seed)
            for p,j,stroke in marks:
                if j==0:
                    path(p,None,a(inkcol,.123),11)
                path(p,None,a('#ffe399' if j in (1,5) else '#321936',.19+.055*(j%4)),stroke)
                if j in (2,4):
                    with tr(1.6):path(p,None,a(apricot,.44),stroke*.7)
            with tr(u,v,-2):
                for j,p in enumerate(knots):
                    path(p,a('#512333',.83) if j==0 else None,a(inkcol,.86 if j<3 else .54),1.85 if j%2==0 else 1.2)
                    with tr(1.9,1.6):path(p,None,a(apricot,.61),1.05)
                ln([(1,3),(-2,24),(1,33),(-5,52)],a(N,.67),1.6)
            rnd=Random(seed)
            for i in range(95 if seed in (41,9,28) else 23):
                x=rnd.uniform(4,314);y=rnd.uniform(7,790)
                co=N if i%3 else W
                line(x,y,x+rnd.uniform(-.6,.6),y+rnd.uniform(1,9),a(co,.33),rnd.uniform(.54,1.64))
            # A planed arris and narrow rebate run along the sawn face.
            box(2,0,10,800,grad(2,0,12,0,a(apricot,.77),a(W,.49),a(apricot,.31)))
            line(13,0,13,800,a(N,.67),1.4)
            line(16,0,16,800,a(g.sun,.74),1.2)
            box(302,0,15,800,grad(301,0,319,0,a(N,.26),a(K,.58)))
            line(300,0,300,800,a(g.sun,.52),1.65)
            if seed in (9,41):
                for x in (23,291):
                    line(x,0,x,800,a(inkcol,.74),2.6)
                    line(x+2,0,x+2,800,a(apricot,.53),1.35)
            if seed==41:
                # Mortise and end grain of a wedged through tenon.
                with tr(247,455,-2):
                    box(-29,-50,58,100,'#5b302d',N,3,2)
                    box(-25,-46,50,90,grad(-24,0,21,0,'#af6837','#e19751','#ad5933'),g.sun,1.3,1)
                    with tr():
                        g.clip(-24,-45,47,89)
                        for k in range(2,16):
                            oval(33,38,5*k,7.9*k,None,a('#834127',.77),1)
                    poly([(-5,-46),(7,-46),(3,30),(-1,22)],'#68333a',N,1.5)
                    line(-6,-43,-2,21,apricot,.95)
            if seed==9:
                # Inset channels on the foreground brace. They share the
                # original two screws rather than adding stray hardware.
                for x in (32,288):
                    line(x,125,x,613,a(N,.44),6)
                    line(x+2,125,x+2,613,a(apricot,.72),1.8)
                box(1,749,318,44,grad(0,750,0,796,a(K,.14),a(N,.6)))
        if seed==9:
            for x,y,r in ((135,488,28),(163,554,18)):
                dot(x+2,y+4,r*1.43,a(K,.7))
                dot(x,y,r*1.41,rolled(x-r,y-r,r*2,r*2),N,2.8)
                dot(x,y,r*1.18,N)
                arc(x,y,r*1.3,189,126,W,1.4)

    def timberleg(f,d):
        with tr(640,346+d,-13):
            # Contact shadow under the plinth; the original pin and glints
            # are applied by the compositor after this shot.
            poly([(-158,71),(253,11),(270,26),(148,85),(-163,81)],a(K,.69))
            timber([(-53,-719),(274,-771),(156,75),(-149,75)],'#d38648','#6e3342',41)
            timber([(274,-771),(402,-705),(257,19),(156,75)],'#80413e','#351f35',28)
            timber([(164,-302),(201,-377),(1012,-563),(977,-400)],'#b15c2d','#63283b',72,True)
            poly([(-122,-167),(166,-149),(168,-98),(-139,-91)],grad(0,-155,0,-101,a(N,0),a(N,.77)))
            # Cast side, return seam and ribs viewed in the original perspective.
            with g.project(130,190,[(151,-116),(276,-173),(257,20),(151,75)]):
                box(0,0,130,190,grad(0,0,130,150,N,D,'#49355f',K),N,4,2)
                box(10,14,114,160,None,violet,1.7,3)
                box(19,38,98,99,grad(20,41,93,136,N,'#382655'),N,2,6)
                for y in (1,23,152,178):
                    box(0,y,130,8,rolled(0,y,0,8),N,1)
                for j in range(5):
                    yy=49+j*16
                    box(43,yy,50,6,K,a(H,.36),.85,3)
                    line(46,yy,89,yy,a(apricot,.46),1)
                for x in (27,106):
                    for y in (45,128):screw(x,y,8,25)
            box(-160,-117,321,195,grad(-154,0,155,0,N,D,violet,D,N),K,5,5)
            box(-156,-113,314,180,grad(-151,-104,156,53,'#42364e','#563876',D,N,'#39264c'),N,2,4)
            for x in range(-149,155,5):line(x,-91,x,55,a(L,.112),.85)
            for y,h in [(-118,15),(-92,5),(52,7),(65,11)]:
                box(-161,y,324,h,rolled(0,y,0,h),K,1.6,2)
                line(-157,y+2,157,y+2,pearl,1.35)
                line(-150,y+h+1,154,y+h+1,a(K,.63),2.2)
            for j in range(57):
                x=-146+j*5.3
                line(x,-86,x,-80+5*(j%4==0),a(apricot,.8),1)
            for side in (-1,1):
                with tr(0,0,0,side,1):
                    # A pierced side flange carries the two screw heads.
                    plate=[(112,-87),(148,-87),(148,53),(111,53),(103,41),(103,-52)]
                    with tr(3,4):poly(plate,a(N,.82))
                    poly(plate,rolled(110,-82,24,135),N,2)
                    box(111,-80,30,128,grad(111,0,142,0,N,iron,N),N,1.45,4)
                    for y in (-54,30):screw(126,y,13,8)
                    for k in range(6):line(119,-30+k*7,133,-30+k*7,brass,1.4)
                    for x in (78,84,90):line(x,-64,x,37,a(L,.67),1.1)
                    ln([(68,-68),(79,-68),(99,-43),(99,21),(82,43),(67,43)],a(L,.74),1.5)
                    for y in (-56,29):dot(92,y,2.9,apricot,N,1)
            dot(2,3,74,a(N,.8))
            for r,c in ((72,N),(69,rolled(-66,-40,128,120)),(63,N),(61,D),(51,brass),(48,K)):
                dot(0,0,r,c)
            arc(0,0,67,195,124,pearl,1.55)
            g.tick(0,0,60,72,f*.13,G,1.25,6,8)
            for j in (0,90,180,270):g.star(*pol(0,0,55,j),5)

    # The original angular rate and the six-spoke eccentric remain unchanged.
    # Light is held still relative to the lens as the blank turns beneath it.
    @lru_cache(None)
    def tooth_blank(n):
        p=[]
        for j in range(n):
            for t,rr in ((-.5,94),(-.34,94),(-.27,102),(-.17,104),(.18,104),(.29,102),(.34,94)):
                p.append(pol(0,0,rr,(t+j)*360/n))
        return g.polygon(p)

    def wheel(x,y,r,t):
        scale=r/100
        with tr(x,y,0,scale):
            teeth=32 if r>=160 else 22
            blank=tooth_blank(teeth)
            with tr(2.05,3.7,t):path(blank,'#6c342e',N,2.25)
            with tr(0,0,t):path(blank,'#b3612f',N,1.42)
            # The rings are brushed brass with a narrow blued-steel bearing.
            for rr,c in ((95.5,N),(94,rolled(-87,-94,177,177)),(91,N),(89,'#9b532e'),(86.7,rolled(-64,80,132,-159)),(83,N),(80,'#332145'),(76,K)):
                dot(0,0,rr,c)
            arc(0,0,92.7,191,99,pearl,.86)
            arc(0,0,85,19,53,L,.67)
            with tr(0,0,t):
                for j in range(teeth):
                    phi=j*360/teeth
                    with tr(0,0,phi):
                        poly([(-5.2,-98),(-4.4,-102),(4.4,-102),(5.5,-98)],a(L,.53))
                        line(-4.2,-102,3.8,-102,pearl,.58)
                # A hollow flywheel, cast in one piece, with lightening slots.
                for j in range(6):
                    with tr(0,0,j*60):
                        p=[(-13,-81),(-7.4,-70),(-7,-39),(-11,-26),(11,-26),(7,-39),(7.4,-70),(13,-81)]
                        with tr(2,3):poly(p,'#633333',N,1)
                        poly(p,rolled(-10,0,20,0),N,1.15)
                        box(-3.65,-73,7.3,40,N,copper,.83,3.6)
                        box(-2.2,-71.3,4.4,37,'#4f3447',None,1,2)
                        line(-5.6,-68,-5.6,-39,pearl,.74)
                        line(5,-68,5,-40,copper,.96)
                        screw(0,-85.6,4.4,-3)
                g.tick(0,0,78,96,0,L,.74,4,6)
                for j in range(6):dot(*pol(0,0,72,j*60+30),1.35,brass)
            dot(1,2,33.5,N)
            dot(0,0,32.5,rolled(-23,-27,50,52),N,1.6)
            dot(0,0,28,'#6b3c44',N,.95)
            dot(0,0,24,rad(-10,-12,35,'#73529f','#3b225c',N),N,1.6)
            arc(0,0,30.4,216,49,W,.92)
            with tr(0,0,t):
                for j in range(8):dot(*pol(0,0,26.4,j*45),.86,L)
                g.star(0,0,20)

    phase=[5682]
    def lever(x,y,deg,s=1):
        f=phase[0]
        # The compression is tied to the feed catches and the final strike.
        press=(.23*(q(f,5684,5693)-q(f,5693,5707))
              +.31*(q(f,5708,5718)-q(f,5718,5728))
              +.27*(q(f,5728,5735)-q(f,5735,5746))
              +q(f,5748,5753)-.18*(q(f,5753,5756)-q(f,5756,5760))
              -q(f,5776,5790))
        top=-145+22*press
        with tr(x,y,deg,s):
            # Twin guides, spring, rear turns occluded by the polished shaft.
            for side in (-1,1):
                u=side*24
                box(u-4,-175,8,106,rolled(u-4,0,8,0),K,1.4,2)
                line(u-2,-171,u-2,-82,pearl,.68)
                box(u-5,-81,10,15,rolled(u-5,0,10,0),N,1.05,1.5)
                box(u-4.6,-78,9.2,2,N)
            pitch=(-77-top)/7.5
            for j in range(8):
                yy=top+j*pitch
                p=sk.Path().moveTo(-16,yy).quadTo(2,yy+pitch*.8,16,yy+pitch*.55)
                path(p,None,N,5)
                path(p,None,'#695678',3.45)
            box(-10,-164,20,95,nickel(-10,0,20,0),N,1.4,3)
            box(-4,-160,8,82,N,None,1,2)
            for j in range(13):line(-3,-155+j*6,3,-155+j*6,brass,1.7)
            for j in range(8):
                yy=top+j*pitch
                p=sk.Path().moveTo(-16,yy+pitch*.69).cubicTo(-14,yy+pitch*.18,14,yy+pitch*.28,16,yy)
                path(p,None,N,5.15)
                path(p,None,nickel(-16,yy,32,0),3.5)
                with tr(0,-.65):path(p,None,a(W,.71),.58)
            for yy,h in ((top-12,15),(-82,10)):
                box(-35,yy+2,70,h,K,K,.95,2.4)
                box(-35,yy,70,h,rolled(-35,yy,70,0),N,1.5,2.4)
                box(-14,yy+2,28,h-4,grad(-14,0,13,0,N,D,N),K,.61,1.1)
                for k in range(7):line(k*3.2-10,yy+3,k*3.2-10,yy+h-3,brass,.55)
                for side in (-1,1):screw(side*24,yy+.46*h,3.75,15)
            # The arrow and original star remain locked to the old face.
            # A stepped enamel layer is set into a thick die-cast frame.
            box(-53,-58,106,58,grad(-53,0,53,0,K,'#3e3055',N,'#5c405a',K),K,2,8)
            box(-51,-16,102,13,rolled(-51,-16,103,4),N,1.4,4)
            box(-40,-13.2,80,7.9,grad(0,-13,0,-5,K,'#48324f',N),copper,.7,2.1)
            for j in range(25):
                xx=-36+j*3
                line(xx,-12,xx,-7.6 if j%4==0 else -9.4,L if j%4==0 else H,.55)
            for k in (-1,1):screw(k*45,-9.2,3.1,k*14)
            box(-54,-71,108,58,grad(-54,0,54,0,'#562c2c',brass,copper,'#72352b',brass),K,1.6,9)
            box(-54,-74,108,57,rolled(-51,-71,88,62),K,1.6,9)
            box(-51.4,-71.5,102.8,52.4,None,pearl,.64,8)
            box(-50,-70.5,100,50.5,N,K,.72,7)
            box(-48.6,-69.2,97.2,47.8,grad(-6,-70,2,-21,'#7f68a4','#423061','#2d214b',N),violet,.51,6.6)
            with tr():
                g.clip(-46,-67,92,42)
                # Broken reflections in vitreous enamel. They slide a little
                # with the same carriage angle, never crossing the symbol.
                dx=-4-deg*.34
                poly([(-46,-67),(dx+20,-67),(dx+4,-24),(-49,-24)],a('#e7c7fc',.05))
                for j in range(15):
                    xx=-43+((41*j)%85)
                    yy=-66+(j*13)%41
                    line(xx,yy,xx+1.45,yy-.22,a(W,.19),.18)
            box(-46.5,-67.1,93,43.5,None,'#b796cb',.56,5)
            for xx in (-41,41):
                for yy in (-61,-30):screw(xx,yy,1.8,-12)
            sign=[(30,-59),(30,-42),(25,-38),(-15,-38),(-15,-30),(-32,-42),(-15,-54),(-15,-46),(20,-46),(20,-59)]
            with tr(1,1.9):poly(sign,K,K,.9)
            with tr(0,.9):poly(sign,'#b79061',N,.45)
            poly(sign,grad(-6,-58,2,-31,'#fffbf2','#fff8e5','#efdbb8'),W,.42)
            ln([(-31,-42),(-15,-53),(-15,-45.6),(20.25,-45.6),(20.25,-58.8),(29.4,-58.8)],W,.57)
            line(-43,-72,35,-72,W,.94)
            g.star(42,-15,5)

    original_device=g.device
    def device(f):
        phase[0]=f
        try:return original_device(f)
        finally:phase[0]=5682

    g.timber=timber
    g.timberleg=timberleg
    g.wheel=wheel
    g.lever=lever
    g.device=device
    for fn in (g.window_pic,g.plates,g.mats):
        if hasattr(fn,'cache_clear'):fn.cache_clear()
    g._bench_fitted=True

