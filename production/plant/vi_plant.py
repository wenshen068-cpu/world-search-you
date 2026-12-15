"""Hand-cut greenhouse drawings for the existing WSY sill. Geometry in pursuit.py units.
The exposed shelf, walking camera, winds, frame shutters and cursor belong to pursuit.
"""
from math import cos,sin,pi,sqrt
from functools import lru_cache
import random

def install(g):
    tr,alpha,grad,rad=g.tr,g.a,g.grad,g.rad
    dot,oval,line,path,crop=g.dot,g.oval,g.line,g.path,g.crop
    sk=g.sk
    navy='#142842'; sun='#ffedb0'; ivory='#fff9d6'; sea='#21485b'
    def p(coords,fill=None,ink=None,t=1):
        q=sk.Path();q.moveTo(*coords[0])
        for arr in coords[1:]:
            {2:q.lineTo,4:q.quadTo,6:q.cubicTo}[len(arr)](*arr)
        if fill is not None:q.close()
        return path(q,fill,ink,t)
    def curve(coords,col,width=1):return p(coords,None,col,width)
    def memo(fn):
        @lru_cache(128)
        def bake(*args):
            # Record vectors, not pixels: the window still picks up its own supersampling.
            recorder=sk.PictureRecorder()
            old=g.ps.b
            g.ps.b=recorder.beginRecording(sk.Rect.MakeLTRB(-410,-530,410,180))
            try:fn(*args)
            finally:g.ps.b=old
            return recorder.finishRecordingAsPicture()
        def replay(*args):g.ps.b.drawPicture(bake(*args))
        return replay

    # Base, core, outer lamina, sunlit midrib, folded underside.
    palette=[
        ('#183854','#1e6066','#4d9986','#b5d88b','#326365'),
        ('#1f4b57','#388473','#83b768','#f2e999','#528668'),
        ('#1c3a57','#236776','#62baa5','#daeda6','#2c6d75'),
        ('#365959','#739555','#adc75f','#fff2a3','#818f50'),
        ('#13273e','#1b4558','#2c756c','#74b9a1','#2a5564'),
    ]
    # Asymmetric blade width, twist, arch, inclination and inward rolling tips.
    shapes=[(46,12,27,-14,12),(37,-8,-19,27,3),(48,16,-11,-6,15),
            (31,5,30,-18,11),(45,-17,5,28,5),(35,9,-26,38,17),
            (53,8,17,-12,8),(42,-13,-3,-24,17),(28,3,15,33,5),
            (48,-17,-18,12,16),(38,10,-28,29,22),(33,14,20,-15,10)]
    @memo
    def blade(i,tone):
        rng=random.Random(2672+i)
        dark,core,lit,rim,under=palette[tone]
        width,slope,bow,tip,roll=shapes[i%len(shapes)]
        sign=1 if i%3==0 else -1
        def axis(t):
            return (bow*sin(t*pi)+slope*t+tip*t**4,-143*t+roll*t**6)
        def pos(t,d=0):
            x,y=axis(t)
            side=1 if d>0 else -1
            w=max(0,sin(pi*t))**(.63+.08*side*sign)
            asym=.92+.12*sin(5*t+i)+.13*side*sin(i+2*t)
            r=width*w*(1.18-.41*t)*asym
            # Subtle waviness, broad lobes, and the leading edge folding toward the tip.
            fold=1-.44*t**3 if side==sign else 1
            wav=1+.052*cos(16*t+i+side)+.021*sin(35*t+i*3)
            dx=d*r*fold*wav
            dy=abs(d)*r*(.14+.25*cos(t*4-.9))+d*r*(.20*sin(t*4+i))
            return x+dx,y+dy
        def contour(side,lo=0.,hi=1.,n=29):
            return [pos(lo+(hi-lo)*t/n,side) for t in range(n+1)]
        base=contour(-1)+contour(1,1,0)
        cut=p(base,grad(-24,0,26,-147,dark,core,lit,rim),navy,2.3)
        with tr():
            crop(cut)
            p(contour(-1)+contour(0,1,0),grad(-48,-20,8,-119,alpha(dark,.78),alpha(core,.55),alpha(lit,.23)))
            # Sun shining through the thin outer edge, irregular fan of pale markings.
            p(contour(1)+contour(.85,1,0),grad(10,0,22,-138,alpha(lit,.20),alpha(rim,.76),ivory))
            p(contour(-1)+contour(-.90,1,0),alpha(dark,.56))
            for side in (-1,1):
                for j in range(7):
                    t=.05+j*.114+(.023 if side>0 else 0)+rng.uniform(-.014,.014)
                    dt=.13+.043*sin(j*.56+i)
                    end=min(.989,t+dt)
                    edge=rng.uniform(.61,.94)
                    # Tapering lateral veins. Their bases merge with the midrib.
                    tippt=pos(end,side*edge)
                    p([pos(t,.01*side),(*pos(t+.018,.34*side),*pos(t+.043,.63*side),*tippt),
                       (*pos(t+.07,.52*side),*pos(t+.077,.23*side),*pos(t+.044,.017*side))],
                      alpha(rim,rng.uniform(.13,.31) if side==1 else rng.uniform(.08,.18)))
                    curve([pos(t),(*pos(t+.013,.40*side),*pos(t+.036,.67*side),*tippt)],
                          alpha(rim,.64 if side==1 else .39),.72)
                    for z in range(3):
                        tt=t+.025+.019*z
                        curve([pos(tt,.36*side),(*pos(tt+.035,.63*side),*pos(min(.99,tt+.13),.87*side))],alpha(dark,.31),.48)
                    # Isolated variegation, with dry-brush gaps.
                    if rng.random()>.38:
                        x,y=pos(t+.045,side*rng.uniform(.44,.8))
                        oval(x,y,1.9,.85,alpha(rim,.60))
                        dot(x-4,y+2,.78,alpha(rim,.52))
            # Narrow rolled selvage with a second, warm underside ink.
            side=sign
            curl=contour(side,.49,1,21)+[pos(1-.51*t/18,side*(1-(.18+.12*(i%2))*sin(t*pi/18))) for t in range(19)]
            p(curl,grad(-5,-59,16,-139,under,lit,rim),alpha(dark,.8),.8)
            for a,b in [(.14,.33),(.36,.45),(.51,.78),(.8,.95)]:
                curve(contour(.96,a,b,9),alpha(ivory,.64),1.35)
            for _ in range(30):
                x,y=pos(rng.uniform(.19,.92),rng.uniform(-.97,.99))
                dot(x,y,rng.uniform(.28,.94),alpha(rng.choice([dark,lit,rim]),.40))
            curve(contour(0,0,1),alpha(dark,.8),3.3)
            p(contour(-.029,0,1)+contour(.026,1,0),grad(0,-2,0,-142,lit,rim,ivory))
            curve(contour(0,.02,.94),alpha(rim,.9),1.1)
        path(cut,None,navy,1.65)

    def leaf(x,y,r,sz,c):
        # Independently posed, darker leaves passing close to the lens.
        i=(round(x/86)+6)%len(shapes)
        with tr(x,y,r,sz):blade(i,4 if c==g.sea else 1)

    @memo
    def ceramic():
        rng=random.Random(441)
        # Contact shadow, shallow saucer, then a wheel-thrown foot.
        oval(2,2,97,8,alpha(navy,.39))
        p([(-96,-17),(-94,0,-80,4,-65,5),(-25,10,67,8,82,3),(93,0,95,-9,96,-17)],
          grad(-94,-10,96,-10,navy,'#405365','#b98259','#e9a469','#8d4a3e',navy),navy,3)
        oval(0,-16,96,10,grad(-93,-19,95,-11,'#5d3443','#b87547','#e7a466','#69353b'),navy,2)
        curve([(-85,-12),(-44,-2,51,-3,88,-12)],sun,1.6)
        oval(0,-16,75,8,'#4f3141')
        body=p([(-93,-143),(-90,-114,-84,-74,-74,-47),(-70,-34,-65,-21,-57,-17),
                (-38,-8,43,-10,60,-16),(70,-21,76,-42,80,-61),(86,-90,93,-118,93,-143)],
               grad(-90,-48,90,-58,'#613344','#96483b','#ce673e','#f19a53','#ffd88b','#e68446','#913e37'),navy,3.2)
        def band(y,col,w=1,x=101):
            curve([(-x,y),(-.58*x,y+13,.57*x,y+14,x,y-1)],col,w)
        with tr():
            crop(body)
            # Ceramic slip over the bare clay. Drips flow unevenly below the brush line.
            p([(-99,-147),(102,-145),(101,-109),(82,-92,82,-111,76,-94),
               (68,-77,66,-99,53,-96),(38,-90,46,-105,37,-99),(20,-86,23,-46,14,-74),
               (9,-96,-7,-80,-21,-90),(-36,-102,-33,-75,-43,-93),
               (-55,-111,-62,-83,-83,-104),(-110,-113)],
              grad(-92,-94,96,-103,'#392941','#773b3e','#b54c38','#e17e40','#f3b564','#b9573c'))
            for j in range(54):
                y=-123+2.1*j
                band(y,alpha('#783544',.065+.13*rng.random()),rng.uniform(.25,1.3))
            for j in range(110):
                x=rng.uniform(-89,90);y=rng.uniform(-114,-14)
                oval(x,y,rng.uniform(.22,1.6),rng.uniform(.17,.7),alpha(rng.choice([sun,navy,'#963942']),.39))
            # A hand-painted indigo vine in the memory of the old violet lozenges.
            for side in (-1,1):
                with tr(0,0,0,side,1):
                    curve([(6,-52),(25,-49,42,-74,63,-65),(77,-59,87,-69,91,-70)],'#4d334e',1.7)
                    for x,y,k in [(21,-54,1),(37,-61,-1),(54,-66,1),(68,-64,-1)]:
                        with tr(x,y,0,1,k):
                            p([(0,0),(1,-13,10,-15,20,-20),(19,-11,15,-3,0,0)],
                              grad(0,0,20,-20,'#48334f','#63477e','#8d7390'),navy,.8)
                            curve([(2,-2),(10,-9,15,-14)],alpha(sun,.83),.8)
                            dot(4,-12,1.4,sun)
            with tr(0,-61):
                p([(0,-25),(3,-9,7,-4,15,-2),(7,3,5,6,0,22),(-3,7,-8,0,-16,-2),(-6,-6,-3,-10,0,-25)],
                  '#5b3972',navy,1.55)
                p([(0,-12),(2,-4,7,-2),(2,1,0,9),(-2,0,-7,-2),(-2,-5,0,-12)],sun)
            for y,c,w in [(-42,'#9b483e',2),(-39,sun,1.25),(-30,'#76343b',2),(-27,'#ad583d',1)]:
                band(y,c,w)
            p([(-104,-137),(106,-138),(96,-108),(71,-89,-36,-78,-102,-105)],alpha('#421f38',.42))
            curve([(48,-108),(49,-80,43,-56,42,-41)],alpha(ivory,.25),7)
            curve([(53,-96),(54,-84,52,-78,49,-68)],alpha(ivory,.61),1.7)
            curve([(39,-38),(38,-33,34,-28)],alpha(ivory,.56),2.6)
            curve([(80,-91),(75,-57,69,-31,60,-26)],alpha(sun,.63),1.8)
            for n in range(21):
                x=-84+n*1.7
                curve([(x,-95+n*.65),(x-5,-83+n*.86)],alpha('#502e40',.38),.66)
        # The top ellipse is behind the stems, its near edge is painted after.
        oval(0,-145,102,21,grad(-99,-153,101,-140,'#2f4156','#87b5a1','#edf2c1','#dea65c'),navy,3)
        oval(0,-144,91,15,'#512f3c',navy,1.2)
        oval(0,-141,89,12,grad(-70,-151,69,-136,'#452a39','#724235','#ae6b42','#50333e'))
        for j in range(72):
            x=rng.uniform(-85,85); y=-142+rng.uniform(-9,12)*sqrt(1-(x/87)**2)
            oval(x,y,rng.uniform(1,4),rng.uniform(.75,2.6),rng.choice([navy,'#6c3934','#b17e51','#392c39','#764439']))
            if j%3==0:curve([(x-1,y-1),(x+1,y-1.6)],alpha(sun,.7),.7)

    @memo
    def lip():
        p([(-102,-146),(-96,-124,83,-117,102,-145),(102,-132,101,-118,96,-116),
           (72,-97,-65,-95,-95,-116),(-102,-120,-102,-135,-102,-146)],
          grad(-100,-114,99,-123,navy,'#2d5c63','#317e79','#64ae95','#9ed3a9','#60a68f','#214c59'),navy,3.1)
        curve([(-100,-144),(-76,-119,82,-121,101,-144)],sun,2.3)
        curve([(-99,-137),(-69,-116,73,-117,99,-139)],alpha(navy,.74),1.45)
        curve([(-96,-120),(-68,-100,62,-98,96,-120)],'#edb35d',2)
        curve([(22,-121),(43,-121,69,-124,74,-126)],alpha(ivory,.78),2.9)
        curve([(-61,-124),(-43,-122,-39,-122)],alpha(ivory,.67),1.6)
        for j in range(35):
            x=-94+j*5.4;y=-116-.00122*x*x
            curve([(x,y-1-2*cos(j*9)),(x+.4,y+2)],alpha(navy,.18),.76)
        for x,y,w in [(42,-120,6),(51,-120,2),(75,-127,2),(-53,-119,1.7)]:
            curve([(x,y),(x-.4,y+4)],alpha(ivory,.6),w)

    # Per-stem root, blade base, inclination, scale and palette. Front leaves
    # cross the rim, the high blades stay behind their stems, as the sill moves.
    stems=[(-16,-55,-274,-22,.9,3,1),(16,55,-268,21,.95,2,3),
           (2,6,-298,-12,.81,8,2),(-17,-98,-228,-46,1.02,4,2),
           (17,96,-211,56,.98,1,1),(-21,-96,-190,-85,.96,0,0),
           (4,25,-226,17,.95,6,1),(-8,-40,-212,-24,.81,9,0),
           (13,71,-173,83,.88,5,2),(-14,-48,-175,-64,.84,2,1),
           (-24,-77,-161,-127,.72,10,0),(23,70,-159,115,.64,7,1)]
    def pot(x,y,s,ang,wind):
        with tr(x,y,ang,s):
            ceramic()
            with tr(0,0,0,-1 if x<0 else 1,1):
                for j,(base,u,v,tilt,size,shape,pal) in enumerate(stems):
                    if j==10:lip()
                    stagger=1 if x<0 else -1
                    v+=stagger*8*cos(j*2.7)
                    sway=sin(wind+j*8)*3.7
                    u+=sway*(.027*(-v-145))
                    v+=sway*1.2*cos(j*3)
                    ctrl=(base+(u-base)*.19,-195,(u+base)*.55,v-12,u,v)
                    curve([(base,-143+(j%3)*2),ctrl],navy,7 if j<9 else 6)
                    curve([(base,-143+(j%3)*2),ctrl],'#57916e',4)
                    curve([(base+1,-143+(j%3)*2),ctrl],alpha(sun,.79),1.05)
                    with tr(u,v,tilt+sway+(5 if x<0 else 0),size):
                        blade(shape,pal)
    g.leaf=leaf
    g.pot=pot
    g.window_pic.cache_clear()
