from edge import *
R='#b47b61';Y='#d99a39'
def leaf(b,x,y,r,a,c,wide=.36):
 def pos(t,v):return (x+r*(t*cos(a)-v*sin(a)),y+r*(t*sin(a)+v*cos(a)))
 def edge(t):return wide*max(0,sin(pi*t))**.65*(.6+.8*t)
 u=np.linspace(0,1,24);p=[pos(t,edge(t)) for t in u]+[pos(t,-edge(t)) for t in u[::-1]]
 poly(b,p,c,N,2)
 for j in range(-4,5):ln(b,[pos(t,edge(t)*j/5) for t in u[:-2]],W if j in (-2,-3) else B)
@lru_cache(120)
def blossom(stage,r):
 z=I.new('RGBA',(2*r+12,2*r+12));x=r+6
 for i in range(10 if stage else 3):
  a=-pi/2+((i-4.5)*stage*.14 if stage else (i-1)*.22)
  leaf(z,x,x,round(r*(1-.08*(i%3))),a,[U,V,'#bb80fd',V][i%4],.32)
 if stage>=2:
  for i in range(16):dot(z,*polar(x,x,r*.18,22.5*i),3,H,N)
  dot(z,x,x,round(r*.12),G,N,2)
 return z
def flower(b,x,y,stage,r):put(b,blossom(stage,r),x-r-6,y-r-6)
def pottery(b):
 t=1
 if t:oval(b,460,540,round(84*t+7),5,S)
 if t>.06:
  z=I.new('RGBA',(180,98))
  poly(z,[(23,10),(157,10),(140,92),(40,92)],'#af7365',N,3)
  for i in range(30,157,3):ln(z,[i,17,90+(i-90)*.76,88],B if i>107 else '#e7bfa6')
  for j in [30,36,71,78]:ln(z,[22+j*.21,j,158-j*.21,j],N if j%2 else W,2)
  box(z,16,5,148,18,R,N,3);oval(z,90,6,72,5,N);ln(z,[25,13,155,13],Y,2)
  for i in range(5):poly(z,[(48+i*21,54),(55+i*21,42),(62+i*21,54),(55+i*21,66)],B,W)
  put(b,z.resize((max(2,round(180*t)),max(2,round(98*t))),L),460-90*t,540-96*t)
def project(x,y):return (449+round(x*460/1024),170+round(y*460/1024))
tips=[(204,432),(380,112),(500,41),(702,99),(808,247)]
@lru_cache(2)
def palm(etched=True):
 import hashlib
 assert hashlib.sha256(Path('../92/raw.png').read_bytes()).hexdigest()=='979c44516995314706379883d0b2b69778662c4f181c69c74d8f9aee86e2ee5a'
 src=np.array(I.open('../92/raw.png').convert('RGB'))
 contour=max(cv.findContours(cv.inRange(src,(0,0,0),(248,241,240)),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)[0],key=cv.contourArea)
 mask=cv.drawContours(np.zeros((1024,1024),'uint8'),[contour],0,255,-1)
 assert mask[112,380] and mask[990,440] and not mask[340,452]
 z=I.fromarray(src);d=ID.Draw(z,'RGBA')
 def stroke(points,w=2,c='#744454'):
  d.line(curve(points,65),c,w,joint='curve')
 if etched:
  # Pairs of flexion creases at each joint. Local tangent follows the original axis.
  for x,y,sl,w in [(385,205,-.10,21),(393,308,-.16,25),(501,168,.02,21),(502,279,.03,28),(678,198,.31,21),(643,311,.32,24),(777,329,.46,16),(738,405,.52,18),(232,502,-.76,21),(278,582,-.63,25)]:
   for j in [0,7]:
    r=w-j
    stroke([(x-r,y-r*sl+j),(x-5,y+4+j),(x+r,y+r*sl+j)],3 if not j else 2)
   for j in range(5):
    stroke([(x+w-7+j*3,y+sl*w-13),(x+w-14+j*3,y+sl*w-4)],2,R)
  for pts in [[(351,566),(397,586),(452,660),(471,771),(453,826)],[(373,489),(465,512),(564,557),(682,575)],[(416,458),(517,480),(642,482),(725,515)],[(379,850),(475,877),(571,880),(647,862)],[(408,898),(484,903),(602,893)],[(671,462),(651,490),(632,494)],[(456,422),(445,441),(445,455)]]:
   stroke(pts,3);stroke([(x+6,y+7) for x,y in pts[1:]],2,R)
  for i in range(18):
   stroke([(292+i*5,648+i*6),(323+i*6,727+i*4),(391+i*3,798+i*2)],2,'#b27469')
   stroke([(597+i*6,786-i*3),(643+i*5,704-i*4),(656+i*5,636-i*5)],2,'#ae756b')
  for k,(x,y) in enumerate(tips):
   for j in range(4):
    a=[.55,.12,0,-.31,-.42][k]
    stroke([(x+15+j*4,y+31),(x+19+55*a+j*4,y+62),(x+22+87*a+j*4,y+90-j*5)],2,R)
  for i in range(-800,1024,10):d.line((i,1024,i+630,0),(124,64,73,25),2)
 z.putalpha(I.fromarray(mask));return z.resize((460,460),L)
paths=[
 [(500,920),(462,802),(385,674),(275,555),(210,452)],
 [(510,920),(502,787),(451,611),(409,445),(391,300),(380,127)],
 [(530,920),(533,747),(523,574),(504,417),(501,268),(501,56)],
 [(549,920),(562,759),(596,562),(621,385),(668,227),(702,114)],
 [(568,920),(604,778),(670,609),(704,476),(764,358),(804,263)]]
@lru_cache(1)
def channels():
 from scipy.interpolate import PchipInterpolator
 return [[project(*v) for v in PchipInterpolator(range(len(p)),p)(np.linspace(0,len(p)-1,128))] for p in paths]
