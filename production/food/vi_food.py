"""Engraved tableware inserts for the moving table and the static VI inset.
All artwork in local coordinates. Does not change the camera or editorial timing.
"""
from math import sin,cos,radians,pi
from random import Random

def install(g):
    tr,draw,oval,grad,rad,a,box=g.tr,g.draw,g.oval,g.grad,g.rad,g.a,g.box
    line,dot,poly,path=g.line,g.dot,g.poly,g.path
    N,W,L,sea=g.N,'#fffceb','#ffdf8c','#23465a'
    ink,wood,honey,milk='#301c32','#74342b','#ffc877','#fff2ca'
    def clip(st):g.crop(g.svg(st))
    def curve(x,y,X,Y,u,v,col,w):
        path(g.sk.Path().moveTo(x,y).quadTo(X,Y,u,v),None,col,w)
    cap='M-141 -2 C-146 -20 -137 -39 -133 -52 C-128 -68 -118 -72 -110 -85 Q-96 -115 -64 -124 C-49 -128 -39 -138 -19 -137 C6 -138 17 -127 34 -128 C57 -128 76 -119 89 -109 Q102 -101 110 -86 Q141 -61 140 -30 Q149 -15 136 9 Q130 35 95 49 C46 71 -34 72 -93 48 Q-136 31 -141 -2 Z'
    mouth='M-140 -3 C-138 -25 -101 -34 -75 -36 C-63 -39 -45 -45 -22 -43 C1 -41 10 -48 37 -45 Q68 -44 90 -38 Q133 -33 139 -12 C144 6 125 30 109 35 Q95 47 72 50 C33 68 1 56 -23 60 Q-49 61 -71 51 Q-95 48 -112 35 C-129 30 -143 12 -140 -3 Z'
    stalk='M-40 -9 Q-26 -27 8 -22 Q27 -20 37 -12 C27 7 23 22 30 45 C38 71 58 80 60 103 Q60 117 41 123 Q21 135 -6 129 Q-36 131 -40 113 Q-44 103 -39 79 C-35 59 -24 32 -31 12 Q-34 -1 -40 -9 Z'
    end='M-37 110 C-36 99 -18 95 -5 96 Q8 91 23 96 Q36 93 51 101 L56 108 Q57 118 39 122 Q21 133 -5 127 Q-19 129 -29 122 Q-37 118 -37 110 Z'
    def sprout():
        # Local pigment, lifted islands of colour, curls of the outer skin.
        rnd=Random(7721).uniform
        draw(cap,rad(-60,-114,199,'#ffdc8c','#e89243','#bb512d','#80312d','#512039',ink),N,5.2)
        with tr():
            clip(cap)
            draw('M-158 1 Q-136 -65 -111 -76 Q-83 -122 -39 -121 Q-11 -133 13 -123 Q-45 -124 -71 -98 Q-111 -81 -129 -13 Z',a('#ffe599',.67))
            draw('M-143 -14 Q-121 -41 -108 -42 Q-84 -70 -56 -61 L-76 -55 Q-17 -69 16 -58 Q37 -58 66 -68 L61 -62 Q90 -60 71 -107 L82 -99 Q74 -115 33 -136 C113 -134 170 -60 146 -4 L118 40 L-131 51 Z',a('#4b1836',.35))
            draw('M43 -127 Q90 -122 104 -86 C120 -78 140 -39 134 -29 Q128 -51 116 -59 Q99 -105 72 -110 Z',a('#ea9355',.69))
            draw('M-118 -38 Q-87 -86 -63 -91 Q-90 -87 -114 -56 L-106 -57 Z M-91 -85 Q-71 -108 -41 -106 L-58 -103 L-50 -102 Z M-26 -117 Q-13 -124 4 -118 Q-15 -119 -26 -113 Z',a(milk,.81))
            for i in range(114):
                x=rnd(-136,136);y=rnd(-122,-29)
                u=x*.13+rnd(-5,6);v=rnd(4,26)
                curve(x,y,x+u*.76,y+v*.48,x+u,y+v,a(ink if i%3 else L,rnd(.13,.43)),rnd(.45,1.25))
            for i in range(200):
                x=rnd(-143,143);y=rnd(-133,-22)
                r=rnd(.38,1.47)*(1.6 if i%9==0 else 1)
                c=ink if i%4 else milk
                with tr(x,y,x*.36):
                    oval(0,0,r*1.4,r*.76,a(c,rnd(.23,.6)))
                    if i%5==0:line(-r*.5,r,r*.7,r*1.06,a(L,.6),.83)
            for cx,cy,d in [(-70,-89,1.3),(-78,-81,.65),(-25,-57,1),(-103,-58,.68),(28,-105,.83),(46,-93,.46),(95,-64,1),(101,-57,.66),(81,-50,.51),(-5,-108,.46)]:
                with tr(cx,cy,cx*.42,d):
                    draw('M-7 0 Q-6 -6 -1 -4 L2 -5 L8 -1 L3 1 L-2 0 L-5 4 Z',a(wood,.81))
                    draw('M-7 -1 Q-6 -7 -1 -5 L2 -6 L7 -2 L2 -1 L-2 -2 L-5 1 Z',a(honey,.95))
            draw('M-138 -9 Q-115 -35 -91 -35 L-81 -48 L-83 -39 Q-36 -54 2 -46 L27 -51 L31 -48 Q85 -47 105 -34 L101 -45 L112 -32 Q141 -24 143 -8 L145 50 L-125 74 Z',milk)
        draw(mouth,rad(-6,0,132,'#23162d','#562338','#8a3c32','#441f34'),ink,2.2)
        with tr():
            clip(mouth)
            # Long lamellae are offset by shorter ones that split near the rim.
            for i in range(95):
                b=(i+rnd(-.22,.22))*2*pi/95
                ix=-4+24*cos(b);iy=-6+12*sin(b)
                ox=147*cos(b);oy=5+57*sin(b)
                hx=-6+86*cos(b)-6*sin(b);hy=7+35*sin(b)+rnd(1,7)
                shade=grad(ix,iy,ox,oy,'#673038','#ca6943','#ffcf82','#ffebbb')
                curve(ix,iy,hx,hy,ox,oy,ink,rnd(2.7,4.1))
                curve(ix,iy-1,hx,hy-1.8,ox,oy-1,shade,rnd(1.1,2.65))
                if i%4:
                    endx=148*cos(b+.032);endy=5+58*sin(b+.032)
                    curve(.65*hx+.35*ix,.65*hy+.35*iy,(hx+endx)*.49,(hy+endy)*.5+3,endx,endy,a(honey,.65),.83)
        draw(mouth,None,milk,5.8)
        draw(mouth,None,a(wood,.47),.8)
        draw('M-140 -5 Q-150 24 -104 45 Q-87 53 -68 55 Q-17 68 6 62 Q-57 69 -100 48 Q-145 34 -140 -5 Z M64 54 Q126 46 141 -5 Q138 35 95 48 Z',ink)
        draw(stalk,grad(-36,54,49,46,'#ad542f','#ecc186','#fff2cd','#fff5d9','#e8b984','#a65332'),ink,3.7)
        with tr():
            clip(stalk)
            box(-55,-23,132,132,grad(0,-17,2,62,ink,a('#742c26',.6),a(wood,.11),a(wood,0)))
            draw('M-45 -10 Q-18 22 -29 68 L-17 35 L-20 78 L-12 47 L-16 112 L-58 115 Z',a('#ad4e29',.28))
            for i in range(52):
                x=rnd(-36,27);y=rnd(-15,98)
                d=rnd(6,43)
                def off(y):return x*(.78+.000088*(y-27)**2)-3+y*y*.00135
                curve(off(y),y,off(y)+rnd(-3,2),y+.59*d,off(y+d),y+d,a(wood if i%3 else milk,rnd(.16,.59)),rnd(.49,1.37))
            draw('M-26 13 L-8 20 L-6 16 Q12 14 28 7 Q21 16 18 17 L5 18 L-5 24 Z',a(milk,.45))
        draw(end,rad(4,110,55,'#ffedbf','#ebad64','#bc5b34'),wood,1.9)
        draw('M-29 110 Q-29 102 -9 100 Q6 96 19 101 L22 98 Q38 97 49 106 Q33 103 25 108 Q18 99 3 105 L-7 103 Q-18 103 -29 110 Z',milk)
        for i in range(31):
            b=rnd(0,6.28);r=rnd(.1,.93)
            x=8+42*cos(b)*r;y=111+14*sin(b)*r
            line(x,y,x+1.2,y+rnd(-1,2),a(wood,.64),rnd(.6,1.5))
    def mushroom(x,y,deg,s):
        with tr(x+58,530+(y-230)*.55,-5,s):
            with tr(0,0,0,1,.23):
                dot(0,0,172,rad(0,0,172,a(ink,.65),a('#734155',.37),a('#ad8352',.12),a('#a88c81',0)))
            with tr(0,0,0,.76,.118):
                dot(0,0,140,rad(0,0,140,a(ink,.18),a(ink,.16),a(ink,0)))
        with tr(x,y,deg,s):sprout()

    bowl='M-11 -123 C-28 -97 -76 -76 -88 -2 C-98 62 -74 108 -33 125 C27 151 92 98 95 29 C99 -48 41 -101 29 -124 Z'
    silver='M5 -111 C-28 -90 -78 -41 -78 19 C-79 86 -44 118 -6 117 C57 120 90 59 82 9 C76 -46 42 -79 18 -106 Q10 -114 5 -111 Z'
    def spoon(x,y,ang,s):
        with tr(x,y,ang,s):
            # Applied shell ornament dropped below the handle. The highlights
            # trail rotation to prevent the reflection turning with the spoon.
            draw('M-9 -800 L29 -800 Q17 -260 22 -162 Q21 -122 43 -100 L-30 -96 Q-4 -133 -7 -164 Z',grad(-12,0,32,0,N,'#97cbd7',W,'#8094b1',sea,N,'#8382a8',milk),N,3.4)
            line(6,-756,7,-171,a(W,.69),1.2)
            line(15,-744,16,-154,a(N,.91),1.4)
            draw('M-12 -121 Q-8 -130 -10 -165 Q-5 -155 2 -153 L10 -184 L17 -154 L26 -166 Q22 -141 31 -118 Q14 -104 -12 -121 Z',grad(-11,0,32,0,wood,L,milk,honey,'#81512e'),N,2)
            draw('M-8 -146 L3 -137 L9 -168 L15 -137 L23 -146 L19 -124 L8 -117 L-2 -126 Z',sea,N,.94)
            draw('M4 -136 Q6 -145 9 -152 Q11 -146 13 -135 Q11 -126 9 -125 Q5 -128 4 -136 Z',honey)
            for j in range(2):
                v=-126+j*6
                curve(-14,v,8,v+8,31,v,N,6)
                curve(-14,v,8,v+8,31,v,grad(-13,0,31,0,wood,honey,W,'#966347',L),3.6)
            draw(bowl,grad(-77,-31,80,66,sea,'#fbffec','#99a5ba','#48507d',W,N,'#9ecbc9',N),N,4.6)
            draw('M-79 -30 Q-107 65 -42 111 Q-9 136 34 115 Q-24 148 -66 97 C-96 63 -95 13 -79 -30 Z',W)
            draw('M-85 3 Q-70 -67 -14 -100 C-57 -62 -72 -31 -85 3 Z M27 -111 Q100 -40 91 35 C93 -20 58 -74 27 -111 Z',milk)
            draw(silver,rad(-12,13,117,'#718391','#93b9c8','#eee9cc','#4c5182',N),N,2)
            with tr():
                clip(silver)
                with tr(1,8,-ang*.72):
                    # Curved horizon of the table, the wavy rim of the dish,
                    # and the compressed, inverted chestnut on its silver face.
                    draw('M-146 150 L-146 -54 Q-66 41 8 26 Q90 23 144 -62 L144 150 Z',grad(0,17,0,123,'#67659a','#513968','#312449',N))
                    for i in range(-6,9):
                        curve(i*19,14,i*22+26,58,i*13+2,135,a('#e58a91',.25),5)
                        curve(i*19+7,14,i*22+31,58,i*13+6,135,a(L,.35),.6)
                    draw('M-130 -42 Q0 107 132 -58 Q0 81 -130 -42 Z',sea)
                    for n,c,w in [(27,N,1.4),(23,L,1.6),(15,sea,4),(12,W,1.2),(10,honey,1.1),(-5,a(N,.37),1.3),(-8,W,1)]:
                        curve(-128,n-73,1,n+77,128,n-93,c,w)
                    for i in range(-6,7):
                        u=i*13
                        v=13-.076*u-.00484*u*u
                        with tr(u,v,-.53*u-5):
                            poly([(-5,0),(0,-1.1),(5,0),(0,1.1)],'#83d7d8')
                    draw('M-136 -60 Q-56 -13 -15 -29 Q49 -30 104 -75 L120 -152 L-149 -152 Z',grad(0,-112,14,-33,N,'#312851',sea))
                    curve(-128,-62,-20,19,107,-88,a(W,.75),2.2)
                    curve(-128,-77,-28,7,117,-91,a(L,.88),1.12)
                    with tr(-9+(ang-10)*.33,-11,206-ang*.56,.269,.15):
                        sprout()
                draw('M-51 -41 C-86 11 -75 93 -24 105 Q9 118 38 92 Q-17 117 -47 57 C-62 29 -61 -9 -51 -41 Z',grad(-65,-20,-29,101,a(N,.04),a(W,.86),a('#79b7bf',.44),a('#5a7f9d',.32)))
                draw('M-51 -47 Q-82 26 -41 71 Q-79 42 -68 -9 Z M-56 73 Q-35 99 -20 97 Q-43 96 -56 73 Z',a(W,.93))
                draw('M44 -63 Q88 10 40 88 Q94 36 81 -12 Z',grad(23,-36,81,55,a(N,.18),a(N,.79),a(sea,.7)))
                draw('M70 -30 Q91 19 64 61 Q82 21 70 -30 Z M49 82 Q69 67 74 45 Q69 72 49 82 Z',W)
                for i in range(17):
                    h=i%5
                    g.arc(-1,13,70-h*1.8,7+i*17,8+i%9,a(W if i%2 else N,.32),.57,97-h*2.18)
                draw('M-27 -69 Q-5 -100 7 -101 Q17 -101 33 -77 Q17 -93 9 -92 Q-3 -93 -27 -69 Z',a(W,.68))
            draw(silver,None,a(W,.9),1.05)
            draw('M-79 -27 Q-44 -90 -6 -108 Q-50 -71 -79 -27 Z M78 72 Q64 110 33 120 Q58 104 78 72 Z',W)
            # Two moving glints break up the lower edge.
            with tr(42+.37*ang,115-.3*ang,-ang):
                g.star(0,0,8,'#f7eec0')
                line(-12,0,12,0,W,.6);line(0,-16,0,16,W,.75)
    def crockery(f):
        t=g.q(f,5535,5559)
        box(-10,-10,1300,740,grad(360,0,540,950,'#372344',g.U,'#6e3857'))
        for i in range(-3,20):
            line(i*96,0,i*96-449,721,a(g.pink,.27),18)
            line(i*96+34,0,i*96-415,721,a(g.L,.38),1)
            line(i*96+38,0,i*96-411,721,a(g.L,.19),1.3)
        with tr(607-237*t,615-37*t,10-22*t,1+t*.43):
            oval(0,28,858,314,N)
            oval(0,11,853,311,grad(0,0,0,265,g.B,g.H,g.V,g.B),N,6)
            oval(0,0,856,302,grad(-9,-283,39,270,'#ffe7b6',W,'#ebc695','#fbefcc',W,'#b1c4cc'),N,6)
            oval(0,0,828,289,grad(0,-290,70,190,'#fff9d7','#ddc3a3','#95adc8','#e0d9c6',W))
            oval(0,0,795,279,grad(0,-290,70,230,'#184663','#398585',sea,'#32707a',sea))
            oval(0,0,737,255,grad(-134,-242,9,213,W,'#c7c1c5','#9c9ec0',W,'#e7d0ab'))
            oval(0,0,620,210,rad(-71,-106,637,W,'#fcebc6','#d9cad0','#817c9e'))
            for r,c,w in [(848,g.G,6),(836,N,3),(824,g.G,2),(794,g.ol,4),(781,g.sun,2),(747,g.ol,4),(737,L,2),(718,a(W,.7),2),(668,g.A,2),(625,g.A,2),(613,W,2)]:
                oval(0,0,r,r*.35,None,c,w)
            for i in range(56):
                b=i*2*pi/56
                with tr(765*cos(b),268*sin(b),0,1,.35):
                    with tr(0,0,i*360/56-90):
                        draw('M-39 0 Q-20 0 0 -16 Q13 -4 39 0 Q18 4 0 15 Q-20 0 -39 0 Z','#f2c975',N,1.6)
                        poly([(-24,0),(0,-8),(24,0),(0,8)],g.jade,N,1)
                        dot(0,0,4.4,W)
                        dot(42,0,5.4,L)
            for i in range(4):g.arc(0,0,576-i*12,205,129,a(g.jade,.19),2,178-i*10)
            rnd=Random(612).uniform
            for cx,cy in [(-266,-64),(-321,40),(212,21),(417,-61),(109,140),(-11,-98),(-367,-86)]:
                for j in range(8):
                    dx=rnd(-60,60);dy=rnd(-16,17)
                    with tr(dx+cx,dy+cy,rnd(-25,25),rnd(.33,1.12)):
                        oval(4,2,8,3,a(wood,.25))
                        draw('M-8 2 L-4 -3 L1 -4 L6 -1 L7 2 Q2 5 -8 2 Z',grad(0,-4,0,4,honey,wood,ink),ink,.68)
                        line(-3,-2,1,-2,milk,.92)
    g.spoon,g.crockery,g.mushroom=spoon,crockery,mushroom
    g.vi_sprout=sprout
    if hasattr(g.window_pic,'cache_clear'):g.window_pic.cache_clear()

