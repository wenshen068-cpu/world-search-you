"""Camera between the last answer and the existing memory #6. F5276..5381."""
from boards import *
import style as st,act4 as g
from key import metal as gild
sys.path.insert(0,str(g.pr/'preview_v4_1/A21_memory'))
from pin import tile
@cache(None)
def pinart():
 im,r=tile(200,0,False)
 return g.sprite(im),r
def gem(x,y,size,rot=0):
 im,r=pinart()
 with tr(x,y,rot,size/200):
  pic(im,-r+6,-r+9,alpha=.32,tint=N)
  pic(im,-r,-r)
def chassis(f):
 k=f<5321
 search(f)
 grow=q(f,5313,5324)
 with tr(640,376):
  clip(-680,-225*grow,1360,450*grow)
  with tr(-640,-376):
   for side in [-1,1]:
    with tr(640,360,0,side,1):
     for y in [-107,129]:foilbar(292,y,467,21)
     wheel(565,20,145,f*1.5+10*(1-grow))
     reel(500,-160,57,-f*2)
     beam(563,19,477,-148,26)
     beam(564,21,474,187,27)
     nail(470,192,24)
   plate(174,233,932,284,grad(174,230,1106,515,oil,N,ind),18)
   for i,x in enumerate([400,560,720,880]):
    c='' if k else ('DOPE' if f<5328 else 'LOPE' if f<5336 else 'LOVE')[i]
    slot(x,376,140,188,c,i in [1,3],max(.025,abs(cos(pi*q(f,5324+4*i,5332+4*i)))) if not k and i in (0,2) else 1)
   for x in (245,1026):
    dot(x,376,51,None,st.steel,1.6)
    tick(x,376,61,48,0,st.steel,1,5,9)
    if x==245:
     dot(x,376,42,st.slate,N,3)
     for i in range(4):
      with tr(x,376,i*90-13+104*q(f,5357,5366)):box(-3,12,6,22,st.steel)
     st.screw(x,376,10)
 if k:
  t=g.ly(f,[5270,5278,5284,5291],"What's that word again?")
  if f<5312:
   u=q(f,5275,5289);w=min(895,len(t)*mix(24,41,u))
   box(640-(1-u)*345-w*.5-12,111+80*(1-u),24+w,64,a(N,1-q(f,5280,5285)))
   word(t,640-(1-u)*345,143+80*(1-u),w,26+28*u, W if f<5283 else plum,'m')
  if 5283<=f<5315:
   from desktop import key
   key("SEARCH  >",836,seq(f,5283,715,5290,556),245,67,f>=5310,st.cyan)
  gem(seq(f,5275,990,5287,1026),seq(f,5275,248,5290,353,5313,353,5321,376),seq(f,5275,103,5287,86,5291,78),-11+11*q(f,5275,5290))
  cursor(seq(f,5275,274,5292,492,5311,972,5321,309),seq(f,5275,700,5292,403,5311,587,5321,376),-22,1.25,5310<=f<5315)
  return
 if f>=5349:lit('?',1026,375,48,75)
 if f>=5328:
  text='-o-' if f<5336 else '-o-o-' if f<5347 else '-o-o-o-'
  word(text,640,143,len(text)*48,46,red,'g')
 else:tag('R E C A L L',640,144,18,umber)
 # A loose enamel pin catches on the arrow, seats and depresses the return.
 u=q(f,5343,5358);depress=q(f,5358,5362)
 x=1026-221*u-28*sin(pi*u)
 y=376+212*u+17*depress-13*sin(pi*u)
 ky=588+17*depress
 line(805,534,805,518,st.slate,12)
 line(805,534,805,518,st.steel,7)
 for j in range(4):
  xx=841+j*24
  box(xx,532,18,6,G if f>=5359+j else st.slate)
 box(755,ky-35,311,90,st.steelbar(755,ky,311,0),N,2,4)
 plate(755,ky-45,311,90,plum if f<5360 else '#9d452d')
 word('ENTER',954,ky-1,169,37,W,'c')
 dot(805,ky,37,N,st.steel,2)
 tick(805,ky,34,20,0,st.steel,1.2,4,6)
 if f>=5357:
  dot(805,ky,37,None,gild(768,ky-37,70,74),4)
  r=58+46*q(f,5358,5366)
  dot(805,ky,r,None,a(G,1-q(f,5358,5366)),2)
  if f>=5360:
   t=q(f,5359,5366)
   for s in [-1,1]:
    x1=805+(301 if s>0 else -630)*t
    line(805,514,x1,514,G,4)
    star(x1,514,11,L)
    line(805,530,805,514,G,6)
 gem(x,y,78-14*u+8*sin(pi*u),-48*sin(pi*u))
 cursor(seq(f,5321,309,5330,455,5343,1036) if f<5343 else x+10,seq(f,5321,376,5330,479,5343,397) if f<5343 else y+21,-22,1.23,f>=5343)
def core(f):
 # Behind the casing is the actual paired shutter in VI, with its 26-pixel perforations.
 u=q(f,5364,5380)
 turn=-9*q(f,5367,5380)
 gap=seq(f,5363,0,5373,1,5379,3,5380,7,5381,19)
 with tr(640,366,turn):
  box(-950,-750,1900,1500,rad(0,0,628,'#8139a5',D,N))
  for side in (-1,1):
   with tr(0,0,0,1,side):
    box(-890,gap,1780,665,N)
    if f<5380:
     with tr():
      clip(-860,gap,1720,699)
      z=q(f,5373,5380)
      with tr(0,760*z):
       dot(0,0,484,rad(0,0,503,'#572b75','#282245',N))
       for rr in [124,167,189,240,251,296,311,433]:
        dot(0,0,rr,None,a(G,.53),1.25)
       for rr in [180,242,303]:
        tick(0,0,rr,120,turn*3,G,1.2,5,14)
       for deg in range(0,180,30):
        with tr(0,0,deg+turn):oval(0,0,313,66,None,a(L,.51),1)
       for k in [-1,1]:
        with tr(k*510,0,side*(f-5363)*3):
         dot(0,0,130,None,gild(0,0,145,0),6)
         tick(0,0,122,96,0,L,1.5,9,19)
         for deg in range(0,360,45):
          with tr(0,0,deg):box(26,-6,77,12,gild(0,-6,0,12))
       if side==1:tag('P L A Y B A C K     /     0 0 0 6',0,129,17,L)
    box(-890,gap,1780,5,gild(0,gap,0,5))
    for j in range(63):
     xx=-810+j*26
     line(xx,gap+7,xx+15,gap+23,a(L,.72),1.3)
  if f<5379:
   scale=seq(f,5363,.24,5369,1.07,5371,1,5375,1,5379,.001)
   with tr(0,0,0,scale):
    box(-169,-52,338,104,gild(-169,-52,338,104),N,2,9)
    box(-164,-47,328,94,grad(0,-47,0,47,B,D,N),N,2,6)
    for s in [-1,1]:star(146*s,0,10)
    word('LOVE?',0,0,228,51,W,'i')
def show(f,n):
 pic(st.bg())
 with tr(30,35,0,1220/1280,634/720):
  clip(0,0,1280,720)
  chassis(f)
 box(30,35,1220,634,None,st.slate,1.5)
 for x in (30,1250):
  for y in (35,669):cross(x,y,7,st.slate)
 st.strip(f,n,False)
 osbar(f)
 if f<5364:return
 im=ps.b.getSurface().makeImageSnapshot()
 core(f)
 dist=seq(f,5363,0,5366,9,5370,112,5376,430)
 if dist<374:
  for s in [-1,1]:
   with tr(640,366,0,1,s):
    box(-640,dist,1280,8,st.brass(-640,dist,1280,0),N,1)
    with tr(0,dist+7,0,1,s):
     clip(-640,-366 if s<0 else 0,1280,366 if s<0 else 354)
     pic(im,-640,-366,1280,720)


def search(f):
 from desktop import tx, panel, key,meter,blue,sl,chalk,lav,sea
 sheet(f)
 u=q(f,5278,5295)
 if f<5280 or f>=5321:return
 with tr():
  clip(73,369-157*u,1135,322*u)
  panel(74,208,1130,314,'SEARCH_OS  //  01',chalk,N)
  box(92,270,1090,172,'#e6e2d8',blue,1)
  box(98,276,1078,160,chalk,sl,1)
  tx('world.',169,354,34,blue,129)
  tx('search',315,355,34,N,134)
  tx('(',416,355,57,plum)
  tx(');',1108,355,56,plum)
  for i in range(4):
   x=458+128*i
   for y in [294,414]:
    for k in range(8):line(x+k*13,y,x+k*13+8,y,plum,1.8)
   for xx in (x,x+100):
    for k in range(10):line(xx,295+12*k,xx,302+12*k,plum,1.5)
   box(x+19,393,62,5,plum if i%2 else blue)
  if f%17<11:box(468,310,4,83,plum)
  tx('SCOPE: ALL   /   LOCAL_CACHE   /   LAST_SEEN  03:12:44',109,481,16,blue,716,1)
  meter(837,473,309,q(f,5280,5321),plum,sl)
def osbar(f):
 from desktop import tx,sea
 box(143,678,845,38,N)
 box(145,682,222,29,W)
 tx('[ SEARCH_OS ]',255,696,15,N)
 if f<5306:
  x=seq(f,5276,502,5298,502,5306,256)
  with tr(x,695,0,max(.03,1-q(f,5298,5306)),1):tx('[ QUERY ]',0,0,14,sea)

