from gesture import *
import press
R4=ROOT/'Plate_R4'
black='#201931';plum='#44235e';violet='#78428c';lilac='#bc8ad5';stock4='#f4e6c9';auburn='#8b4625';gold='#d48932';honey='#ffc653'
def surface(w,h,fn,mag=2):
 old=getattr(press,'b',None);surf=sk.Surface(w*mag,h*mag);press.b=surf.getCanvas();press.b.clear(0);press.b.scale(mag,mag)
 fn()
 im=surf.makeImageSnapshot();press.b=old
 return im
def foil4(x,y,w,h):
 return grad(x,y,x+w,y+h,auburn,G,cream,gold,'#914326',L,cream,R)
def sprig(x,y,theta,s,col):
 with tr(x,y,theta,s):
  draw('M0 0 C-3 -8 6 -15 2 -29 M2 -18 Q-9 -20 -7 -26 Q-1 -26 2 -18 M1 -11 Q10 -13 10 -19 Q3 -16 1 -11',None,col,1.45)
  dot(2,-28,2,col)
def brocade():
 for j in range(5):
  for i in range(10):
   x=i*63+49+31*(j%2);y=441+j*55
   with tr(x,y,0,.85):
    ln([(0,-32),(37,0),(0,32),(-37,0),(0,-32)],'#70528c',1.3)
    if (i+j)%3==0:
     for k in range(5):
      with tr(0,-2,k*72):oval(0,-8,4,8,None,lilac,1.4)
     dot(0,-2,3,honey)
    elif (i+j)%3==1:
     arc(0,0,14,180,180,lilac,2);oval(0,0,14,3,None,lilac,2);ln([(-3,3),(-4,11),(5,11),(3,3)],honey,2)
    else:
     with tr(0,0,36):
      oval(0,-9,6,10,None,honey,1.7);line(0,1,0,18,honey,3)
@cache(1)
def intaglio():
 # Colour separations for a static print. Hair follows the source strand contours.
 raw=np.array(I.open(S91/'cache/portrait.png').convert('RGBA'))
 y,x=np.mgrid[:700,:668].astype(np.float32)
 r,g,b=raw[:,:,:3].astype(np.float32).transpose(2,0,1)
 ar=raw[:,:,3]
 hair=(b>g+18)&(b>r-12)
 skin=(r>g+4)&(g>b)&(g>96)
 lum=(r*.34+g*.38+b*.28)/255
 tone=np.clip((lum-.052)*1.43,0,1)
 # Two families of engraved lines over tonal blocks, with untouched skin reserves.
 u=x+.16*y+7*np.sin(y*.035+x*.012)+3*np.cos(.048*x)
 h1=np.cos(1.42*u);h2=np.sin((y-.46*x)*1.36)
 val=tone-.08*hair+.055*h1+.06*h2*(tone<.43)
 val=np.where(hair,np.round(val*7)/7,val)
 val=np.clip(val,0,1)
 def ramp(t,cols):
  return np.dstack([np.interp(t,np.linspace(0,1,len(cols)),c) for c in zip(*cols)])
 ink=ramp(val,[(21,17,40),(43,22,74),(86,45,122),(151,84,181),(201,145,222),(239,213,232)])
 flesh=ramp(lum,[(29,17,42),(61,26,57),(173,97,76),(244,195,139),(255,246,214)])
 ink[skin]=flesh[skin]
 iris=(((x-286)/22)**2+((y-293)/20)**2<1)|(((x-382)/22)**2+((y-293)/20)**2<1)
 ink[iris]=raw[:,:,:3][iris]*.89+ink[iris]*.11
 metal=((r>155)&(g>70)&(b<118))|((((abs(x-437)/40+abs(y-210)/53)<.9)|((abs(x-338)/22+abs(y-455)/28)<.92)|((abs(x-338)/32+abs(y-511)/39)<.94)|((abs(x-338)/23+abs(y-650)/36)<.96))& (np.maximum(r,b)>83))
 foil=ramp(np.clip(.49+.23*np.sin(x*.093+y*.034)+.32*(lum-.35)+.15*np.cos(x*.17-y*.07),0,1),[(114,48,31),(194,97,28),(251,170,37),(255,228,117),(255,253,216)])
 metal &= (np.maximum.reduce([r,g,b])-np.minimum.reduce([r,g,b])>63)&(lum>.20)
 ink[metal]=.73*foil[metal]+.27*ramp(lum,[(36,17,44),(149,66,45),(255,227,145)])[metal]
 white=(r>224)&(b>225)&(g>209);ink[white]=[255,247,218]
 # Subtle line embroidery on the dark dress only.
 fabric=surface(668,700,brocade,1).toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
 al=(fabric[:,:,3]/255*.56*((y>425)&(lum<.18)&(abs(x-334)<np.minimum(163,(y-406)*.77))))[:,:,None]
 ink=ink*(1-al)+fabric[:,:,:3]*al
 result=np.dstack([np.clip(ink,0,255).astype('uint8'),ar])
 return bitmap(I.fromarray(result))
def ridge(x,y,sgn,s,c):
 with tr(x,y,0,sgn*s,s):
  draw('M0 0 C62 -14 70 -55 40 -55 C12 -55 16 -20 38 -29 Q56 -39 40 -45',None,c,2)
  draw('M4 1 C55 -5 83 -27 95 -65 Q82 -33 57 -33',None,c,1.3)
  dot(39,-44,3,c);sprig(62,-19,43,1,c)
def clockface(steel=False):
 linecol=G if steel else auburn
 with tr(640,318):
  for i in range(96):
   with tr(0,0,3.75*i):
    line(0,-135,0,-192,a(linecol,.27),.65)
  for r,k,c in [(200,1,linecol),(197,3.5,linecol),(192,1,linecol),(178,1,linecol),(175,2,gold),(160,.8,gold),(148,1,linecol),(143,2,linecol)]:
   dot(0,0,r,None,c,k)
  tick(0,0,191,240,-90,linecol,.95,5,12)
  tick(0,0,158,120,-90,linecol,.9,5,6)
  for j in range(12):
   with tr(0,0,j*30):
    poly([(0,-181),(5,-168),(0,-156),(-5,-168)],linecol)
    dot(0,-169,2.6,cream)
    for side in [-1,1]:
     with tr(0,0,0,side,1):
      draw('M5 -165 Q22 -174 35 -164 Q23 -159 5 -165',None,gold,1.15)
  for ang,rad4 in [(3*30+6+44/120,135),(12*6+4.4,164),(44*6,196)]:
   with tr(0,0,ang):
    poly([(0,-rad4),(-2.5,-rad4+24),(-.65,0),(.65,0),(1.8,-rad4+23)],gold,linecol,1)
  for i in [-1,1]:
   with tr(0,0,0,i,1):
    for j in range(6):arc(0,0,204+j*1.75,234,25,linecol,.7)
    ridge(-197,46,1,.64,linecol)
def printface(dark=False,substrate=True):
 if dark:
  box(430,112,420,480,grad(430,112,850,592,plum,N,'#332552'))
  for i in range(5,410,5):
   line(430+i,114,430+i,590,a(H,.13),.7)
 else:
  if substrate:box(430,112,420,480,rad(640,305,316,'#fff6d6','#f7e7c6','#dfb98f'))
  for j in range(4):
   for side in [-1,1]:
    with tr(640,0,0,side,1):
     draw(f'M{157+7*j} 589 Q{211-2*j} 527 {207-2*j} 383',None,a(auburn,.41),1)
 clockface(dark)
 if not dark:
  for dx,dy,tint,alpha in [(3,3,plum,.50),(-1,-1,cream,1),(0,0,None,1)]:
   pic(intaglio(),441+dx,135+dy,398,417,alpha,tint)
  # Shaped lower impression blends the bodice into the footpiece.
  with tr(640,565):
   for side in (-1,1):
    with tr(0,0,0,side,1):
     draw('M0 -16 Q47 -27 81 -7 L134 -13 L182 8 L207 12 L207 26 L0 26 Z',plum,N,2)
     draw('M0 -15 Q45 -25 81 -4 L134 -11 L180 10 L200 13',None,L,1.3)
     for i in range(5):draw(f'M7 {i*4-9} Q44 {i*4-20} 83 {i*4+1} L135 {i*3-5} L179 {i*2+14}',None,gold,.92)
     with tr(113,7):sprig(3,5,72,1,L);sprig(-3,6,-72,1,L)
   poly([(-19,6),(0,-13),(19,6),(0,20)],foil4(-18,-10,35,34),N,2);bolt(0,5,7)
 else:
  for side in [-1,1]:
   with tr(640,363,0,side,1):
    for j in range(13):
     draw(f'M{192-j*4} 202 Q{81-j*2} 165 {106+j*3} 67 Q{172-j} 22 {156-j*2} -71',None,a(H,.63),1.15)
    for j in range(2):
     ridge(12+j*4,161-j*6,1,1+j*.06,gold)
    for j in range(9):
     draw(f'M{8+j*3} -140 C{55+j*4} -138 {96+j*4} -75 {102+j*4} -39 Q{114+j*4} 44 {94+j*4} 136',None,a(H,.65),1.05)
  bolt(640,318,7)
@cache(2)
def layer4(dark):
 return surface(1280,720,lambda:printface(dark))
def corner4(x,y,i,j,pin,t):
 with tr(x,y,0,i,j):
  edge=[(-12,-12),(51,-12),(64,-1),(31,11),(10,32),(-2,64),(-12,51)]
  poly(edge,foil4(-15,-7,43,35),N,2.3)
  ln([(48,-7),(-7,-7),(-7,49)],cream,1.9)
  ln([(51,-3),(26,5),(5,26),(-3,51)],auburn,1.4)
  for k in (0,1):
   bolt(41 if k else 0,0 if k else 41,4)
  dot(5,5,12,N,L,1.4)
  dot(5,5,7,black,auburn,1.5)
  if pin>0:
   with tr(5-27*(1-pin),5-27*(1-pin),80*pin,pin):
    bolt(0,0,9)
def frame4(x,y,w,h,pin=1):
 for d,c,k in [(7,black,17),(6,foil4(x,y,w,h),14),(3,black,3),(1,L,1.5),(-3,auburn,1.5)]:
  box(x-d,y-d,w+2*d,h+2*d,None,c,k,2)
 for s in (1,-1):
  xx=x if s==1 else x+w
  with tr(xx,y,0,s,1):
   for j in range(12,int(h-12),6):line(-12,j,-6 if j%30 else -2,j,N,1)
   for v in [h*.32,h*.68]:
    box(-19,v-25,18,50,foil4(-17,v-18,15,38),black,2,4)
    for k in [-16,16]:bolt(-10,v+k,4)
    box(-15,v-7,11,14,N,L,1,2)
  corner4(xx,y,s,1,pin,0);corner4(xx,y+h,s,-1,pin,0)
def head4(f):
 fade=(1-q(f,6960,6978))*(1-.68*q(f,6894,6901))
 if not fade:return
 with tr(640,52):
  for x,y,c in [(3,4,black),(1,2,gold),(0,0,plum)]:
   word('EVOLVED',x,y,330,58,a(c,fade if x==0 else fade**3),'i',space=12)
  for s in [1,-1]:
   with tr(0,0,0,s,1):
    line(180,2,236,2,a(auburn,fade),1.7)
    poly([(179,2),(189,-3),(199,2),(189,7)],a(auburn,fade))
    sprig(195,1,64,.85,a(auburn,fade))
def preview(f):
 pic('board')
 pic(layer4(False),0,0,1280,720)
 frame4(430,112,420,480)
 head4(f)
 cursor(897,562,-46,1)
if __name__=='__main__':
 z=I.fromarray(render(preview,6878));prev.line(z,6878);z.save(R4/'proof.png')

