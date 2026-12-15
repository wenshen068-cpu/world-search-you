from common import *
# A pair is authored on a single 320 × 72 stage with a gutter at x=160.
# Four gesture studies per group, echoed with a lag, leading and following on separate beats.
rose='#ed9c98';skin='#f9d8bf';pearl='#fff4e9';sage='#8ce2ce';brass='#e5ac56'
def key(g,row,col,f):
 # Successive poses read top to bottom. Second copy anticipates the next action.
 end=(6772,6794,6817,6840)[g]
 if end-4<=f<=end+5:return (6,12,19,26)[row]+col
 return ((f-6697)//2+row*7+col*3+5)%32
def life91(g,row,col,side,f):
 z=stage(g,row,key(g,row,col,f))
 return z.crop((side*160,0,side*160+160,72))
def sweep(z,p,c,k):ln(z,curve(p,33),c,k)
def scroll(z,x,y,ang,s,back=0):
 for d,c in [(0,N),(1,pearl)]:
  p=[pts(x,y,ang,i*s,j*s) for i,j in [(0,0),(-15+d,30-d),(-5+d,26),(-5+d,43-d),(5-d,43-d),(5-d,26),(15-d,30-d)]]
  poly(z,p,c,N,2 if not d else 1)
def pts(x,y,a,u,v):
 c,s=cos(a),sin(a)
 return (x+u*c-v*s,y+u*s+v*c)
def paw(z,j,t):
 reach=prog(t,1,9)-prog(t,14,25)
 x=57+64*reach;y=37+(j-1)*3-10*sin(pi*reach)
 # Sleeve and toe splay, wrists pass tension to the thread at x+22.
 for c,w in [(N,35),(pearl,30)]:ln(z,[(4,51),(x-11,y+4)],c,w)
 for i in range(3):ln(z,[x-41-i*6,y+2+i*2,x-34-i*6,y+14+i*2],F,2)
 for i in (-1,0,1):
  a=x+16-6*abs(i);b=y+i*(12+4*reach)
  oval(z,a,b,12,9,pearl,N,2);oval(z,a+2,b,5,4,rose)
  if reach>.7:ln(z,[a+9,b-1,a+14,b-4],W,2)
 oval(z,x-4,y,19,19,pearl,N,2)
 for i in (-1,1):dot(z,x-1,y+4*i,6,rose)
 dot(z,x-7,y,8,rose)
 wave=prog(t,7,15)-prog(t,21,31);end=202+96*wave
 length=end-(x+27)
 p=[(x+27+u*length, y*(1-u)+36*u+(10+9*wave)*sin(u*pi*(2+j*.52)-wave*3)*sin(pi*u)) for u in np.linspace(0,1,100)]
 for d,c in [(6,N),(3,'#ce93ff' if j%2 else H)]:ln(z,p,c,d)
 xx,yy=p[-1]
 if j==2:
  oval(z,xx,yy,14,9,U,W,2);sweep(z,[(xx-8,yy+2),(xx+4,yy+2),(xx+7,yy-4),(xx+3,yy-5)],brass,2)
 else:
  dot(z,xx,yy,10,rose,N,2)
  for i in (-4,1,5):ln(z,[xx-6,yy+i-2,xx+5,yy+i+2],A,1)
 if .2<wave<1:
  for i in (-1,1):ln(z,[xx-34,yy+i*18,xx-9,yy+i*14],W,2)
def mushroom(z,x,y,r):
 oval(z,x,y,r,r*.54,'#cc705f',N,2)
 oval(z,x,y+r*.24,r*.96,r*.32,skin,N,2)
 for j in range(-5,6):ln(z,[x+j*r/10,y+r*.14,x+j*r/6,y+r*.45],A,1)
 for j in (-1,0,1):oval(z,x+j*r*.46,y-r*.23,r*.11,r*.073,pearl)
def spoon(z,j,t):
 lift=prog(t,5,10)-prog(t,12,20)
 flight=prog(t,8,18);release=prog(t,24,31)
 a=.13+.065*prog(t,1,5)-lift*.43
 x,y=pts(46,37,a,74,0)
 for d,c in [(10,N),(6,'#95a9bc'),(2,W)]:ln(z,[(14,37-32*sin(a)),(x,y)],c,d)
 for i in range(5):
  ln(z,[pts(46,37,a,10+i*9,1),pts(46,37,a,14+i*9,-2),pts(46,37,a,19+i*9,1)],brass,2)
 oval(z,x,y,24,8,pearl,N,2);oval(z,x,y,18,4,F)
 poly(z,[(4,41),(30,27),(44,27),(55,36),(43,53),(5,65)],skin,N,2)
 for i in range(3):oval(z,31+7*i,38+i*2,6,10,skin,N,2)
 ln(z,[26,33,44,27,52,31],N,3);ln(z,[26,33,44,27,52,31],skin,1)
 poly(z,[(2,36),(21,30),(32,56),(4,68)],U,N,2)
 ln(z,[15,35,25,57],H,3)
 ax=256+26*(1-prog(t,1,9))-10*j
 ay=39-10*prog(t,4,10)+6*(prog(t,16,18)-prog(t,18,22))
 if t>=24:ax+=15*release
 scroll(z,ax,ay,-.13+.07*j,.87)
 if t<8:mx,my=x,y-15
 else:mx,my=119+(ax-119)*flight,15+(ay-7-15)*flight-4*sin(pi*flight)+release*57
 if my<76:mushroom(z,mx,min(51,my),18+j*2)
 if 9<=t<=16:
  for i in range(2):ln(z,[mx-42,my+i*6,mx-21,my-2+i*6],G,2)
 if 17<=t<21:
  for k in (-1,1):ln(z,[ax+30*k,ay-11,ax+39*k,ay-16],W,2)
def window(z,j,t):
 shift=prog(t,2,12)-prog(t,26,31)
 step=prog(t,10,19)-prog(t,22,28)
 x=111-66*shift
 for u in (0,160):
  for i in range(3):ln(z,[u+4,55+i*5,u+156,55+i*5],W if i==0 else F,2)
  ln(z,[u+10,7,u+10,55],F,3)
  for k in range(3):ln(z,[u+17+7*k,9,u+13+7*k,20],F)
 for l in (11,171):
  box(z,l+2,7,140,47,'#885465',N)
  for k in range(4):
   box(z,l+5+34*k,9,31,44,['#985868','#ae6560','#bf7960','#df9656'][k],N)
   ln(z,[l+9+34*k,22,l+19+34*k,12],skin)
  box(z,l+1,18,138,3,brass,N)
  dot(z,l+7,32,6,J,W);ln(z,[l+7,32,l+24,32],W,3)
 # Flowerpot slides away from the common seam. The now empty footprint is picked up on the right.
 for i in range(5):
  dot(z,*polar(x+6,18,9,72*i+j*19),6,H if j%2 else "#ba87ff",N)
 dot(z,x+6,18,4,brass);ln(z,[x+6,23,x,39],sage,3)
 poly(z,[(x,32),(x-17,23),(x-12,31)],sage,N)
 poly(z,[(x-16,35),(x+17,35),(x+12,55),(x-12,55)],'#d18a77',N,2)
 box(z,x-20,34,41,6,skin,N,2)
 for i in range(3):ln(z,[x-9+i*6,42,x-7+i*6,51],A)
 for a in (111,208):
  if shift>.4:
   for xx in (a-23,a+23):ln(z,[xx,47,xx,53,xx+copysign(8,a-xx),53],sage,2)
   for k in range(-19,22,9):ln(z,[a+k,51,a+k+4,51],G)
 if shift>.6:
  for k in range(4):ln(z,[129+k*13,28,135+k*13,28],G,2)
  ln(z,[175,22,182,28,175,34],G,2)
 xx=264-56*step;yy=25+19*step-14*sin(pi*step)
 scroll(z,xx,yy,(-1.15-1.6*step),1.0)
 if step>.92:oval(z,208,49,22,4,None,W,2)
def finger(z,p,width,c):
 for w,col in ((width+3,ink),(width,c)):
  ln(z,p,col,w)
  for x,y in p:dot(z,x,y,w/2,col)
ink='#24192f'
def reach(z,j,t,side):
 # Separate gestures: a palm opening upward on the left, a tentative descending index on the right.
 u=t-(3 if side else 0)
 push=prog(u,0,13)-prog(u,20,29);unfurl=prog(u,3,12)-prog(u,21,28)
 x=46+45*push;sgn=1 if not side else -1
 y=(45 if not side else 29)+(-7 if not side else 9)*push
 def p(a,b):return ((0 if not side else 320)+sgn*(x+a),y+b*(1 if not side else -1))
 color=skin if not side else '#f3e3cd'
 poly(z,[p(-112,-9),p(1,-11),p(16,-8),p(24,8),p(5,15),p(-110,19)],color,ink,2)
 poly(z,[p(-110,-15),p(-12,-15),p(-5,19),p(-110,24)],U if not side else J,ink,2)
 for i in range(5):ln(z,[p(-17-6*i,-11),p(-10-6*i,17)],H if not side else G,2)
 if not side:
  poly(z,[p(-32,-8),p(-29,0),p(-22,3),p(-29,5),p(-31,13),p(-34,5),p(-42,2),p(-34,0)],brass,ink,1)
 else:
  box(z,*p(-15,7),14,15,W,N,2);ln(z,[p(-23,6),p(-23,-5)],J,2)
 # Curl is driven at the knuckle and both interphalangeal joints.
 for i in (3,2,1,0):
  a=unfurl if not side or not i else unfurl*(.25+.07*j)
  start=p(13,2+i*3)
  kn=p(29+i,1+i*3-(1-a)*8)
  middle=p(30+(16-2*i)*a,-2+5*i-(1-a)*12)
  tip=p(20+(38-5*i)*a,1+4*i-(1-a)*11)
  finger(z,[start,kn,middle,tip],7,color)
  ln(z,[middle,p(32+(15-2*i)*a,1+5*i-(1-a)*12)],'#ae745e')
 oval(z,*p(10,3),15,11,color)
 finger(z,[p(3,0),p(13,-10),p(18+13*unfurl,-11-6*unfurl)],8,color)
 ln(z,[p(5,-2),p(12,-3),p(18,0)],A,1)
@lru_cache(540)
def stage(g,j,t):
 c=['#424c75','#3b676a','#704d69','#4e4266'][g];z=I.new('RGB',(320,72),c)
 for i in range(-72,320,9):ln(z,[i,0,i+72,72],J if g!=0 else '#545984')
 if g<3:[paw,spoon,window][g](z,j,t)
 else:
  reach(z,j,t,0);reach(z,j,t,1)
 for x in (0,160):
  for i in (x+5,x+150):
   for y in (5,62):box(z,i,y,5,4,G)
  box(z,x,0,160,72,None,W,2)
 return z

