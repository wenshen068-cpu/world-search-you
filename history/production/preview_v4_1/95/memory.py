from titles import *
sys.path.insert(0,'../..')
from runtime_v41 import playback
S9=651;X9=315;Y9=48
@lru_cache(16)
def actor(k,dy):
 n='K'+str(k);a=art(n+'under').copy()
 a.alpha_composite(art(n+'pet'),(round(dy*.28),dy))
 a.alpha_composite(art(n+'over'))
 return a.resize((S9,S9),L)
def pose(f):return 1+sum(f>=i for i in (8331,8337,8342))
def archive(b,f):
 corner(b,40,30,1200,654,40,J)
 box(b,58,46,528,42,PAPER)
 tx(b,322,67,'ARCHIVE_PLAYBACK // 0009 // PUPPY',24,U)
 for x,y in [(359,58),(367,73),(371,61),(383,71),(388,60),(397,68),(406,57),(415,70),(423,63)]:
  box(b,x,y,4,3,PAPER)
 for x in [40,1240]:
  for y in [30,684]:
   box(b,x-3,y+(-18 if y>350 else 18),7,3,PAPER)
 tx(b,1133,65,'MEMORY_09',23,U);dot(b,1044,65,14+round(2*sin(.14*f)),None,U,2);dot(b,1044,65,7,None,V,2)
 ln(b,[65,682,1205,682],F);ln(b,[65,682,65+round((f-8320)*32.55),682],U,2)
 caption(b,f)
def memory(f):
 st=playback.at(f);k=pose(f)
 b=darkroom().copy() if f<8356 else I.new('RGB',(1280,720),PAPER)
 if 8351<=f<=8355:b=I.blend(b,I.new("RGB",b.size,PAPER),prog(f,8350,8355))
 if f<=8354:put(b,art('dial'+str(f)),334,61)
 if f<=8355:archive(b,f)
 star=art('K4star').resize((S9,S9),L)
 l,t,r,h=star.getbbox();cx=X9+(l+r)//2;cy=Y9+(t+h)//2
 if f<=8353:
  d=seq(tick(f,8324),8324,0,8331,22) if k==1 and f>=8324 else seq(tick(f,8331),8331,-15,8336,0) if k==2 else 0
  z=actor(k,d)
  if st.body=='grid':
   p=st.pitch;z=z.resize((ceil(S9/p),)*2,I.Resampling.BOX).resize((S9,S9),I.Resampling.NEAREST)
   mask=I.new('L',z.size)
   for x,y,j,v in playback.rectangles(st,(X9,Y9,X9+S9,Y9+S9)):box(mask,x-X9,y-Y9,j-x,v-y,255)
   z.putalpha(I.fromarray(cv.bitwise_and(np.asarray(mask),np.asarray(z.getchannel('A')))))
  put(b,z,X9,Y9)
 if st.crystal_count:
  for i,(x,y) in enumerate([(554,300),(628,469),(775,386)]):
   size=(36,27,22)[i]-(f-8354)*8;u=round(size*.55)
   poly(b,[(x-u,y),(x,y-size),(x+u,y-4),(x,y+size)],V,U,2)
   poly(b,[(x-u,y),(x,y-size),(x+1,y+3)],H);poly(b,[(x+u,y-4),(x,y+size),(x,y)],U)
 if 8352<=f<=8357:
  if f>=8356:dot(b,cx,cy,61,None,'#ded4e3',1)
  put(b,star,X9,Y9)
 if f==8358:dot(b,cx,cy,8,V)
 return b
