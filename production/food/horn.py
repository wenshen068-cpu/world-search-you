"""WSY III – engraved CH01 receiver. Keep the original RMS, channel window,
speech cue, cat seal, cursor, paper, title, waveform and CH02 transition."""
from pen import *
from math import radians

RANGES=[(2685,2774)]
c=module('receiver_76',PRE/'76/render.py')
pc=module('receiver_press',ROOT.parent/'WSY_VI_Climax_R2/src/press.py')
N='#1b1e32';B='#323a50';W='#fff5d9';L='#ffe1a1';G='#f2b65d';BR='#894538';C='#5b2c39'
TEAL='#62bdaf';PUR='#ad78dd';MINT='#b1ffdb'
def draw(p,s,cl=None,o=None,t=1):
    p.p(pc.svg(s),cl,o,t)
def arc(p,x,y,rx,ry,start,end,col,w=1):
    rect=sk.Rect.MakeXYWH(x-rx,y-ry,rx*2,ry*2)
    p.c.drawArc(rect,start,end-start,False,mat(col,w))
def gear(p,x,y,r):
    p.d(x,y,r+1.3,N)
    p.d(x,y,r,grad(x-r,y-r,x+r,y+r,'#534552','#c0dce0',W,'#7791a5',N))
    p.l([(x-r*.47,y+r*.55),(x+r*.41,y-r*.55)],N,r*.3)
def gilt(x,y,x1,y1):
    return grad(x,y,x1,y1,C,'#af5b36',L,'#ffe5a4',G,'#a55731','#693237',L,'#b57441')
def silver(x,y,x1,y1):
    return grad(x,y,x1,y1,N,'#697482','#e8f7ed','#7b8aa2',B,'#261e36','#a4bbbf',N)
def band(p,x,y,w,h,bright=True):
    st=gilt(x,y-h/2,x,y+h/2) if bright else silver(x,y-h/2,x,y+h/2)
    p.r(x-w*.5,y-h*.5,w,h,st,N,1.5,min(2,w*.33))
    p.l([(x-w*.5+1.9,y-h*.41),(x-w*.5+1.9,y+h*.39)],(W,.58),.7)

@cache(1)
def tubing():
    p=Page(380,263,3,-170,-190)
    # Dual flattened copper leads. The short bored tips retain the original
    # pressure circuit's asymmetric ends.
    lead='M199 408 L199 240 Q199 219 220 219 L360 219 Q380 219 380 238 L380 399 Q380 422 408 422 L493 422'
    with p.tr(3.7,5.3):draw(p,lead,None,(N,.22),20)
    for n,col in [(19,N),(16,'#72303a'),(13,'#ad5e39'),(10,'#d47f46'),(7,L),(4,'#d4834c')]:
        with p.tr(-.071*(19-n),-.125*(19-n)):draw(p,lead,None,col,n)
    draw(p,'M195 398 L195 241 Q195 214 221 214 L366 214',None,(W,.93),1.4)
    draw(p,'M203 410 L203 242 Q203 223 222 223 L354 223',None,(BR,.83),1.08)
    for x in (227,235,316,324,437,445):
        band(p,x,219 if x<420 else 422,6,23,x not in (227,316,445))
    for x in (476,485,493):band(p,x,422,7,25,x!=485)
    with p.tr(199,294,90):
        for x in (-50,-43,94,102,110):band(p,x,0,6,24,x not in (-43,102))
    # A beveled tube with registration marks and a thin gate.
    p.r(187,267,24,91,silver(185,276,213,276),N,1.65,4)
    p.r(191,270,16,84,'#213342',N,1.2,3)
    p.r(194,272,9,78,grad(195,272,202,272,'#18435c','#5c8b97','#23576c'),None,1,3)
    p.l([(195,276),(195,334)],('#cefbea',.56),1.25)
    for i in range(11):
        y=277+7*i
        p.l([(201 if i%5 else 198,y),(205,y)],('#effbe6',.95),.8)
    for y in (263,360):
        with p.tr(199,y,90):band(p,0,0,8,30)
    p.r(487,408,19,28,gilt(492,408,492,436),N,1.76,3)
    p.e(505,422,5.6,13.2,silver(498,409,504,435),N,1.7)
    p.e(506,422,2.84,9.1,N)
    p.r(184,405,30,9,silver(183,410,214,410),N,1.25,3)
    p.e(199,414,14,4.9,BR,N,1.5)
    p.e(199,414,9.6,2.86,N)
    return texture(p.done(),1.3,32)

@cache(1)
def dial():
    # The dial is fixed to the brass hub; only the bellows, needle and glass
    # highlights respond to the local recording.
    p=Page(152,152,3,76,76)
    p.d(2,4,68,(N,.23))
    p.d(0,0,68,gilt(-56,-61,53,56),N,2.65)
    p.d(0,0,63,grad(-36,-53,32,63,'#152436','#22535d','#31485c','#161f37'),N,1.26)
    p.d(0,0,57,gilt(-16,-57,18,56),N,1.38)
    p.d(0,0,54,radial(-13,-17,71,W,'#fae9c9','#ebe1c9','#ae8874'),N,1.22)
    for i in range(72):
        with p.tr(0,0,i*5):
            p.l([(0,-58),(0,-63 if i%3 else -64.5)],L if i%3==0 else '#8da5a0',1 if i%3 else 1.38)
    for i in range(61):
        a=146+4.12*i
        with p.tr(0,0,a):
            p.l([(48,0),(43 if i%5 else 39,0)],N if i<51 else BR,1.05 if i%5 else 1.86)
        if i%10==0:
            p.print(32.5*cos(radians(a)),32.5*sin(radians(a)),str(i),N,10)
    arc(p,0,0,50.6,50.6,146,392,BR,1.15)
    arc(p,0,0,50.6,50.6,146,292,'#327668',2.4)
    for j in range(3):
        arc(p,0,0,24+j*1.75,24+j*1.75,152,215,(BR,.34),.65)
    p.print(0,27,'AIR',N,16)
    p.l([(-13,37),(13,37)],BR,1.17)
    for x in (-15,15):p.d(x,37,1.58,N)
    for x in (-44,44):
        for y in (-44,44):gear(p,x,y,3.7)
    arc(p,1,1,53,52,198,251,(W,.61),3.8)
    arc(p,0,-1,52,52,18,61,(W,.74),2)
    return texture(p.done(),1.22,873)

@cache(54)
def diaphragm(radius):
    p=Page(260,258,2,130,129)
    r=radius
    p.d(2.8,5,r+1,(N,.23))
    p.d(0,0,r,grad(-r*.67,-r*.8,r*.71,r*.69,'#202236','#536173',N,'#463b49',N),N,3)
    p.d(0,0,r-3,None,'#ad6748',1.68)
    p.d(0,0,r-8,gilt(-r*.71,-r*.53,r*.55,r*.68),N,1.46)
    p.d(0,0,r-14,grad(0,-r,0,r,N,BR,'#853b35',N),N,1.64)
    stretch=max(0,r-79)
    # Taut leather folds between two metal bands. The valves can collapse
    # nearly entirely into the centre bezel before the first intake.
    if stretch>2:
        for j in range(4):
            rr=66+(j+1)*stretch*.25
            p.d(0,0,rr,None,radial(0,0,rr+3,N,'#984132',N),1+stretch*.105)
            arc(p,0,0,rr-1,rr-1,116,281,('#f6aa60',.89),1.16)
            arc(p,0,0,rr+1,rr+1,307,352,('#e37945',.83),1.3)
        for j in range(72):
            with p.tr(0,0,j*5):
                x=r-15
                p.l([(60,-4),(x,0)],('#261728',.84),1.18)
                p.l([(62,-2.9),(x,.75)],('#e59a68',.67),.68)
    for j in range(48):
        with p.tr(0,0,j*7.5):
            p.l([(r-7,0),(r-1,0)],N,.9)
            if j%6==0:
                p.r(r-18,-5,12,10,grad(r-18,-1,r-7,0,BR,L,G,C),N,1,2)
                gear(p,r-12,0,4.5)
    arc(p,0,0,r-2,r-2,187,272,W,1.65)
    arc(p,0,0,r-8,r-8,37,85,L,1.23)
    return p.done()

@cache(1)
def bell():
    p=Page(188,210,3,-443,-221)
    # Pressure chamber, curved throat, and spun copper flutes.
    body='M477 311 C520 310 550 289 574 250 Q584 233 595 249 L595 402 Q586 420 574 404 C544 358 526 344 477 344 Z'
    with p.tr(4,5):draw(p,body,(N,.2))
    draw(p,body,grad(512,251,531,401,C,'#6a2f34','#cc7946',L,TAN,'#713234',C,'#dc8451'),N,3)
    with p.clip(pc.svg(body)):
        draw(p,'M473 306 Q542 313 582 249 L589 225 L491 240 Z M474 336 Q546 337 581 401 L574 417 L446 387 Z',('#4a1d31',.57))
        draw(p,'M471 319 Q544 317 580 271 Q564 301 523 318 L567 302 Q545 324 483 325 Z',('#fff1b8',.9))
        draw(p,'M464 331 Q533 325 579 347 L574 363 Q550 340 495 335 Z',('#ffd692',.83))
        draw(p,'M490 343 Q545 345 576 395 L584 415 L501 396 Z',('#ffa55d',.63))
        for j in range(11):
            v=j/10-.5
            a=327+33*v;t=327+150*v
            p.l([(485,a),(526,a,558,327+83*v,584,t)],(C,.69),1)
            p.l([(485,a-1.24),(526,a-1.4,554,326+83*v,584,t-.83)],('#ffda87',.84),.8)
        for j in range(14):
            x=517+j*3
            yy=22+.021*(x-518)**2
            p.l([(x,327-yy),(x-5,316,x-4,340,x,327+yy)],(C,.43),.66)
        draw(p,'M517 306 Q533 323 518 346 Q524 323 517 306 Z M552 279 Q530 321 550 362 Q543 325 560 279 Z',('#fffcc5',.5))
    p.e(585,327,29.3,84,gilt(568,245,600,409),N,2.7)
    p.e(585.8,327,25,79,grad(559,280,602,343,'#7b3328',L,'#a55035',N,BR),N,1.1)
    p.e(586,327,22.5,73,grad(565,294,604,345,'#8b513e',B,'#111728',N,'#2c4150'),N,1.5)
    p.e(579,327,13,51,radial(580,324,56,'#0e1429','#471f56','#192942'),N,1.7)
    p.e(578,327,9.2,30.3,N,'#a56a58',.9)
    # The metal throat remains visible through the close woven grille.
    with p.clip(sk.Path().addOval(sk.Rect.MakeXYWH(564,255,44,144))):
        for i in range(35):
            y=204+i*6.7
            p.l([(566,y),(585,y+23,612,y+50)],('#bc9a90',.5),.8)
            p.l([(608,y),(588,y+18,561,y+50)],('#8ba4b2',.49),.64)
        for j in (-1,1):
            p.l([(587,252),(586+26*j,327,587,403)],('#c37851',.86),1.25)
    arc(p,586,327,22.4,73,128,254,L,1.75)
    arc(p,586,327,25.2,78,287,380,('#ffecb3',.93),1.62)
    arc(p,585,327,28,83,207,261,W,2.6)
    arc(p,585,327,27.5,82,22,96,('#ffa96b',.85),1.6)
    for x in (476,486,499):
        band(p,x,327,11 if x==486 else 7,38 if x!=499 else 44,x!=486)
    for x,y in [(500,311),(501,340)]:gear(p,x,y,2.4)
    return texture(p.done(),1.74,216)

TAN='#da8247'
def level(f):
    n=min(157,max(0,round((f-2693)*157/83)))
    return float(c.env[n])
def bellows(b,f):
    u=q(f,2692,2697);v=q(f,2697,2701)
    env=level(f)
    e=(.44*env+.31*level(f-1)+.17*level(f-2)+.08*level(f-3))
    # Stroke, readout, sound and air are all driven by the same envelope.
    radius=round(97-19*u+30*v+sin(c.tick(f)*.41)*(6 if f<2713 else 2)+(e-.28)*12)
    radius=max(75,min(118,radius))
    c.put(b,tubing(),170,190)
    p=Page(486,267,2,-169,-189)
    p.r(195,347-72*e,5,72*e+1,grad(196,348-72*e,198,347,'#f0d47c','#74dcab','#267a80'),None,1,2)
    p.d(198,347-72*e,2.7,MINT,N,.7)
    p.r(406,316,86,22,gilt(424,314,424,338),N,2.2)
    for i in range(7):band(p,439+i*5,327,6,28+(i%2)*3,i%2==0)
    c.put(b,p.done(),169,189)
    c.put(b,diaphragm(radius),228,198)
    c.put(b,dial(),358-76,327-76)
    c.put(b,bell(),443+e*2,221)
    p=Page(368,184,2,-285,-235)
    amt=(.22+.67*v-.06*u)*(1-v)+(.38+e*.57)*v
    with p.tr(358,327,146+cl(amt)*247.2):
        draw(p,'M-13 -1 L-9 -4 L0 -2 L44 1 L0 5 L-9 8 Z',(N,.33))
        draw(p,'M-14 -3 L-10 -6 L0 -4 L44 0 L0 3 L-10 5 Z',grad(-12,0,41,0,N,'#833867','#c45935'),N,1)
        p.l([(0,-1.42),(33,-.39)],('#fbe190',.89),.78)
        p.d(0,0,7.2,N);p.d(0,0,5.3,TEAL,BR,.85)
        gear(p,0,0,3.28)
    if f>=2698:
        # The original purple beads now condense from acoustic wavefronts;
        # preserve their direction into the extant waveform.
        gate=q(f,2697,2701)
        d=gate*(.35+e*.65)
        for j in range(3):
            k=((f-2698)-4*j)%12/12
            u=585+45*k;h=(38+48*e)*(1-.68*k)
            x=u+9+4*k
            pts=[(u,327-h),(x,327-.52*h,x,327+.52*h,u,327+h)]
            p.l(pts,('#61267a',d*(1-.57*k)),3.7-1.2*k)
            p.l(pts,('#e1a8ff',d*(1-.45*k)),1.3)
        for i in range(6):
            k=(f-2698-i*3)%21/21
            x=590+58*k;y=327+(10+14*e)*sin(i*3+k*5)*(1-.62*k)
            r=(7-4.5*k)*(.78+.65*e)
            p.d(x,y,r,radial(x-r*.35,y-r*.4,r*1.33,'#ede9fc','#d997fa','#8a39bf','#492368'),N,.88)
            p.d(x-.27*r,y-.38*r,.21*r,W)
    c.put(b,p.done(),285,235)

c.bellows=bellows
def apply(f,rgb):
    if not 2685<=f<=2774:return rgb
    z=c.desk.copy();c.meow(z,f)
    y1,y2=196,455
    if f<=2758:
        amount=q(f,2684,2693)
        x=round(1180-1020*amount)
        w=round(1010*amount)
        # Intersect with the true width of the incoming VOICE_CACHE panel.
        l=177;r=min(650,160+w)
        if r<=l:return rgb
        patch=z.crop((l,y1,r,y2))
        x1=x+l-160
    else:
        v=q(f,2758,2776)
        h=round(535-232*v);y=round(72-30*v)
        right=min(650,round(1177-1036*v))
        if right<=177:return rgb
        x1=177
        # Follow the original channel squash and sliding metal separator.
        z=z.crop((141,72,1177,607)).resize((1036,h),I.Resampling.LANCZOS)
        lo=round((y1-72)*h/535);hi=round((y2-72)*h/535)
        patch=z.crop((x1-141,lo,right-141,hi))
        y1=y+lo
    data=np.asarray(c.fx.clean(patch))
    rgb[y1:y1+patch.height,x1:x1+patch.width]=data
    return rgb

