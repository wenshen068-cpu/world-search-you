"""Layered intaglio, cut-stock depth, contact light. Preserve the 12px reach."""
from pen import *
Z=module('hover',PRE/'r04/shot53.py')
RANGES=[(730,840)]
skin='#FFEAD2';salmon='#eaa08c';edge='#ab5b61';deep='#703652';shell='#fff9db'
def gild():
 p=Page(740,610,2)
 # The heel, palm underside and far thumb take the occlusion, while the knuckles stay in the light.
 p.p([(-7,267),(31,311),(48,377),(134,469),(271,404),(438,300),(715,198),(712,586),(-9,597)],grad(198,320,232,484,'#fdd1af','#da927f','#ab6673'))
 p.p([(201,451),(263,433,279,402,314,369),(355,343,373,340,431,335),(436,365),(346,426,289,442,234,443)],grad(279,378,308,442,'#ca7c73','#f5b89c','#fbd4b0'))
 p.p([(372,254),(652,204),(653,328),(462,371),(418,324)],grad(519,231,542,331,'#e59f87','#f6be9c','#c47776'))
 p.p([(424,244),(529,261),(625,221),(665,276),(441,320)],'#fac5a4')
 p.p([(518,274),(600,248),(616,259),(566,303),(559,281)],'#dc8b7d')
 # Hand-painted planes. Shapes clip against the original NAI silhouette and stay behind the ink.
 p.p([(13,360),(277,176),(478,41),(606,33),(716,12),(695,53),(668,89,605,99,543,126),(519,147,471,186,462,198),(345,326),(283,403,232,442,185,447),(72,524),(31,523)],grad(280,211,380,393,'#fff5d9','#ffe6c5','#ffdec0','#efb498'))
 p.p([(390,177),(484,140),(563,101,657,85,704,38),(691,75),(556,133),(456,203)],'#e8a389')
 p.p([(398,186),(464,176),(549,113),(584,108),(522,142),(456,197)],'#f8bc99')
 p.p([(329,330),(379,324),(450,353),(508,409),(521,543),(475,555),(451,460),(412,396),(350,361)],'#dc937f')
 p.p([(307,254),(353,243),(394,292),(468,355),(495,407),(512,538),(490,522),(468,471),(456,433),(431,388),(368,353),(333,340)],grad(357,290,487,508,'#ffe7cd','#ffeacd','#ffdab6'))
 p.p([(366,266),(410,223),(478,256),(545,309),(603,402),(628,533),(578,510),(545,434),(487,361),(471,346),(407,316)],'#dd897d')
 p.p([(349,211),(387,185),(425,248),(525,304),(552,346),(585,400),(615,509),(599,500),(577,463),(554,411),(504,345),(405,296),(380,270)],grad(450,271,553,447,'#ffebce','#ffe5c8','#ffe4c1'))
 p.p([(379,157),(519,189),(671,255),(731,396),(675,397),(583,330),(518,273),(445,255),(404,232)],'#e59a81')
 p.p([(366,155),(547,189),(624,246),(690,330),(715,390),(684,379),(648,350),(609,301),(552,258),(493,253),(407,223)],grad(479,175,561,313,'#ffefd4','#ffe6c5','#ffdbb1'))
 # Veins are subtle; shaped ink shadows sit inside each bend.
 for pts in [[(126,354),(192,333,243,285,306,264)],[(181,344),(271,306,306,286,344,281)],[(172,312),(276,251,307,235,330,225)]]:
  p.l(pts,('#be695a',.23),2)
  p.l([(pts[0][0]-2,pts[0][1]-3),tuple(v-3 for v in pts[1])],(shell,.78),4)
 for pts in [[(408,194),(447,204,468,200,490,201)],[(391,245),(426,260,441,277,457,290)],[(349,290),(377,306,394,327,405,339)],[(271,351),(294,362,324,357,345,350)],[(477,399),(477,401,472,405,469,406)],[(573,393),(570,398,564,401,558,401)]]:
  p.l(pts,('#ba6867',.49),1.6)
 for x,y,a,ln in [(662,45,-18,43),(679,350,46,48),(594,468,65,45),(491,492,71,42)]:
  with p.tr(x,y,a):
   p.p([(0,0),(5,-5,10,-5,ln,-1),(ln-3,5,ln-14,11,6,11),(-1,10,-2,5,0,0)],grad(4,-1,6,11,'#ffefe1','#fbcbb5','#ebb094'),edge,1.45)
   p.l([(3,3),(9,0,19,1,ln-5,0)],'#fffbe7',2.1)
   p.l([(3,5),(8,4,13,4,19,3)],'#ffe6ca',1.3)
 # Etched hatch groups describe curved volumes.
 for x,y,n,ang,step,ln in [(306,375,16,-19,4.9,18),(237,426,11,-6,5.7,12),(396,323,8,34,5,14),(455,428,10,68,5,11),(541,418,9,61,5,10),(618,338,9,40,5,10),(454,186,11,-29,5,10),(26,423,14,70,5,24),(96,468,13,-28,5,19),(455,265,10,19,5,14)]:
  with p.tr(x,y,ang):
   for i in range(n):
    j=i*step;r=ln*(.36+.64*sin(i*pi/n))
    p.l([(j,0),(j+1,r*.46,j+5,r)],('#83465a',.66),1.08)
 for pts in [[(39,366),(90,318,128,319,211,272)],[(145,307),(186,292,242,255,277,234)],[(350,176),(372,157,379,159,403,159)],[(409,161),(464,137,512,94,525,90)],[(537,88),(590,80,620,69,654,57)],[(575,244),(598,262,617,280,635,299)],[(427,253),(471,275,505,298,521,315)],[(413,329),(461,360,464,372,474,397)]]:
  p.l(pts,('#ffffef',.85),5.4)
 z=np.array(Z.arm);a=z[70:680,502:1242];shade=np.asarray(p.done())
 y,x=np.indices(a.shape[:2],dtype=np.float32)
 m=np.clip((a[:,:,0].astype('f')-120)/125,0,1)*np.minimum(1,a[:,:,1].astype('f')/190)*shade[:,:,3]/255
 a[:,:,:3]=np.clip(a[:,:,:3]*(1-m[:,:,None])+m[:,:,None]*shade[:,:,:3],0,255)
 # A second ink separation is visible on just the warm terminator.
 r=(x*.81+y*.59)%6<1.2;h=(x*.59-y*.81)%6<1.85
 a[:,:,:3]=np.clip(a[:,:,:3].astype('float32')-(m*r*h*(1-np.clip((a[:,:,1].astype('f')-153)/69,0,1)))[:,:,None]*[35,56,44],0,255)
 return texture(I.fromarray(z),1.45)
def locks():
 h=np.array(Z.hair);y,x=np.indices(h.shape[:2],dtype='float32')
 light=(np.exp(-((x-347+.64*(y-470))/39)**2)*.76+np.exp(-((x-409+.64*(y-470))/13)**2)*.46+np.exp(-((x-184+.44*(y-380))/38)**2)*.3)
 m=np.clip(h[:,:,2].astype('f')/200,.08,1)
 h[:,:,:3]=np.clip(h[:,:,:3].astype('f')+(light*m)[:,:,None]*[93,67,54],0,255)
 p=Page(713,713,2);l=p.l
 for j in range(8):
  l([(82,290+j*2),(122,515+j,283,426+j*8,417,472+j*8),(501,496+6*j,578,401+j*22,616,484+j*9)],('#f4cfff',.46 if j%3==0 else .27),1.26)
 for j in range(6):l([(222,478+j*11),(325,567+10*j,457,457+13*j,554,538+j*11)],('#a360ed',.7),1.5)
 z=I.fromarray(h);a=z.getchannel('A');z.alpha_composite(p.done());z.putalpha(a)
 return z
arm=gild();hair=locks()
@cache(16)
def layers(w):
 size=(w,round(w*.8));aa=arm.resize(size,I.Resampling.LANCZOS);hh=hair.resize(size,I.Resampling.LANCZOS)
 shadow=tinted(aa,'#341835',.285,7)
 shade=tinted(hh,'#260e3d',.47,3.8)
 return aa,hh,shadow,shade
@cache(1)
def desk():
 p=Page(644,502,2,-287,-84)
 # Drafting compass: reading rises around the wrist, under the hand only.
 x,y=573,429
 for r,c in [(216,'#826380'),(220,'#9c8495'),(239,'#94758d'),(242,'#7d6879'),(286,'#af8263')]:
  p.l([pol(x,y,r,t) for t in np.linspace(-2.68,.49,241)],c,1 if r==242 else .7)
 for i in range(146):
  t=-2.54+.0196*i
  p.l([pol(x,y,220,t),pol(x,y,238 if i%10==0 else 232 if i%5==0 else 226,t)],'#664767',1.1 if i%5==0 else .72)
  if i%20==0:
   xx,yy=pol(x,y,239,t);p.d(xx,yy,4,'#fbf1d5','#977147',1);p.d(xx,yy,1.9,'#896057')
 for j in range(5):
  p.l([pol(x,y,164+8*cos(6*t+j*.54),t) for t in np.linspace(-2.8,.75,260)],'#876f89',.6)
 for r in [24,33,43]:
  p.d(x,y,r,None,'#795674',.9)
 return p.done()
@cache(20)
def hand(tx,ty,w,lag,ledge):
 x=tx-round(602*w/640);y=ty-round(51*w/640)
 aa,hh,sh,shade=layers(w)
 b=Z.blank()
 k=q(tx,650,875)
 if k>.01:
  z=desk().copy();z.putalpha(z.getchannel('A').point(lambda v:round(v*k*.425)))
  b.alpha_composite(z,(287,84))
 b.alpha_composite(sh,(x+8,y+14))
 b.alpha_composite(tinted(aa,'#744066',.22),(x+2,y+3))
 b.alpha_composite(aa,(x,y))
 c=round(tx-ty-w)
 bed=Z.blank();Z.bench(bed,c)
 # Stock and burnished metal between the two occluding planes.
 raw=np.array(bed);yy,xx=np.indices((720,1280),dtype='float32')
 u=yy-xx+c
 keep=(yy>255)&(xx>237)&(yy<673)&(u>6)&(u<38)
 glint=(15*np.cos((xx+yy)*.026)+11*np.cos((xx+yy)*.041)+27*np.exp(-((u-10)/3)**2)-24*np.exp(-((u-32)/8)**2))
 raw[keep,:3]=np.clip(raw[keep,:3]+glint[keep,None],0,255)
 b.alpha_composite(I.fromarray(raw))
 b.alpha_composite(shade,(x+3,y+lag+7));b.alpha_composite(hh,(x,y+lag))
 return b
Z.hand=hand
@cache(42)
def frame(f):
 z,s=Z.render(f)
 return np.array(z)[91:660,:961]
def apply(f,rgb):
 base=frame(min(f,764))
 rgb[91:660,:961]=base
 return rgb

