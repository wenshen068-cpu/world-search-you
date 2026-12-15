from pathlib import Path
from PIL import Image as I,ImageDraw as ID,ImageFont,ImageFilter
import ink_i1 as ink
import cv2 as cv,numpy as np, math,json
from functools import lru_cache
cv.setNumThreads(1)
D=Path(__file__).resolve().parent
P=D.parents[1]; A=P/'art_fill_v4_1/51_ARG12/NAI01'
M=json.loads((A/'map.json').read_text())['layout_trial_only']
N='#191e30';G='#f8b640';V='#7045a3';W='#f4f0e9';S='#687496'
L=I.Resampling.LANCZOS
@lru_cache(None)
def font(s):return ImageFont.truetype(str(P/'fonts/NotoSansMono-Bold.ttf'),s)
@lru_cache(400)
def stamp(t,s,col):
 ft=font(s);l,u,r,b=ft.getbbox(t)
 m=I.new('L',(r-l+6,b-u+6));ID.Draw(m).text((3-l,3-u),t,255,ft)
 a=np.zeros((m.height,m.width,3),'int16');ink.impression(a,np.asarray(m,dtype='f')/255)
 im=I.new('RGBA',m.size,col);im.putalpha(m)
 return im,a
def text(b,x,y,t,s=22,col=N,center=True):
 im,h=stamp(t,s,col)
 x,y=round(x-(im.width/2 if center else 3)),round(y-im.height/2)
 if b.mode=='RGB':
  r=np.array(b.crop((x,y,x+im.width,y+im.height)),dtype='int16')
  b.paste(I.fromarray((r+h).clip(0,255).astype('uint8')),(x,y))
  b.paste(im,(x,y),im)
 else:b.alpha_composite(im,(x,y))
def stock(w,h,base,seed=41,amp=4.65):
 rng=np.random.default_rng(seed);q=rng.normal(size=(h,w)).astype('f')
 f=q*amp+cv.GaussianBlur(q,(11,3),2.6)*5+cv.GaussianBlur(q,(1,19),0)*3
 y,x=np.ogrid[-1:1:h*1j,-1:1:w*1j]
 z=f-3.8*(x*x+y*y)**2
 return I.fromarray(np.clip(np.array(base)+z[:,:,None],0,255).astype('uint8'))
paper=stock(1280,720,[229,223,214])
d=ID.Draw(paper,'RGBA')
for x in range(0,1280,40):d.line((x,0,x,674),(70,65,68,28))
for y in range(0,675,40):d.line((0,y,1280,y),(70,65,68,28))
for x in range(80,1280,160):
 for y in range(80,665,160):
  d.line((x-4,y,x+4,y),(70,65,68,60));d.line((x,y-4,x,y+4),(70,65,68,60))
for x in (18,1262):
 for y in (19,655):
  d.ellipse((x-7,y-7,x+7,y+7),outline=(83,75,70,105))
  d.line((x-9,y,x+9,y),(83,75,70,105));d.line((x,y-9,x,y+9),(83,75,70,105))
for y in (8,29,649,669):
 for x in range(32,1240,16):d.line((x,y,x+8,y),(63,56,61,40))
bar=I.open(P.parent/'review_I1_art_v4_1/F0425.png').convert('RGB').crop((0,674,1280,720))
def shell(b,f):
 n='MEMORY_CARD' if f<842 else 'PAST_QUEUE'
 b.paste(paper.crop((0,0,1280,38)),(0,0));b.paste(bar,(0,674))
 text(b,32,17,'02 / '+n,18,N,False)
 text(b,1048,17,f'00:{f/30:05.2f} // F{f:04}',18,N,False)
 d=ID.Draw(b)
 d.rectangle((145,681,354,708),W);text(b,250,695,'[ ■ '+n+' ]',18)
 d.rectangle((1040,683,1245,709),'#191e30')
 text(b,1143,696,f'12.14 23:57:{f//30:02}',24,W)
def metal(w,h,f):
 return ink.alloy(f).resize((w,h),L)
@lru_cache(40)
def shadow(w,h):
 y,x=np.mgrid[-14:h+16,-14:w+16]
 v=np.maximum(np.maximum(-x,x-w),np.maximum(-y,y-h))
 s=np.exp(-np.maximum(v,0)/9)*(27+12*(x>w-14)+12*(y>h-14))
 s*=np.minimum(1,(16-np.maximum(0,v))/5)
 a=I.new('RGBA',(w+30,h+30),N);a.putalpha(I.fromarray((s*1.46).clip(0,100).astype('uint8')))
 return a
def drop(b,x,y,w,h):
 s=shadow(w,h)
 if b.mode=='RGBA':b.alpha_composite(s,(x-13,y-12))
 else:b.paste(s,(x-13,y-12),s)
def sheen(im,t):
 if not 0<t<1:return im
 y,x=np.ogrid[:im.height,:im.width]
 v=(48*np.exp(-((x+.42*y+110-(im.width+.42*im.height+220)*t)/68)**2)).astype('uint8')
 a=np.asarray(im);return I.fromarray(cv.add(a,cv.cvtColor(v,cv.COLOR_GRAY2RGB)))
def aa(im,x,y,w,h,draw):
 s=3;m=I.new('RGBA',(w*s,h*s));draw(ID.Draw(m),s);m=m.resize((w,h),L)
 if im.mode=='RGBA':im.alpha_composite(m,(x,y))
 else:im.paste(m,(x,y),m)
def cursor(im,x,y):
 def mark(d,s):
  pt=[(s*(a+3),s*(b+3)) for a,b in [(0,0),(2,38),(11,29),(19,45),(27,41),(19,25),(32,24)]]
  d.polygon([(a+2*s,b+2*s) for a,b in pt],(17,23,37,90));d.polygon(pt,'#fffefa');d.line(pt+[pt[0]],N,2*s,joint='curve')
 aa(im,x-2,y-3,42,55,mark)  # outline coverage starts at hotspot
@lru_cache(None)
def six():
 c=M['card'];p=I.open(A/c['asset']).convert('RGBA').crop((392,37,1254,624)).resize(c['resize'],L)
 b=stock(264,180,[245,242,235],8,2.4);d=ID.Draw(b)
 d.rectangle((0,0,263,179),outline=N,width=2);d.rectangle((3,3,260,176),outline='white')
 d.rectangle((10,7,253,172),'#e7e0eb',V);b.paste(p,(11,8),p)
 d.rectangle((12,9,58,43),V);text(b,35,26,'06',24,W)
 for x in range(18,248,5):d.line((x,174,x,175),S)
 b=raised_card(b);lace(b,2,2,260,176)
 return b
def card6(im,x,y):
 drop(im,x,y,264,180);im.paste(six(),(x,y))
def clean(im):
 a=np.array(im.convert('RGB'))
 # Bound dark inks after resampling and multiplication.
 cv.max(a,(20,25,40,0),dst=a)
 bad=(a[:,:,0]==225)&(a[:,:,1]==68)&(a[:,:,2]==92)
 a[bad,0]=224
 return I.fromarray(a)


@lru_cache(64)
def steel(w,h,t=0):
 y,x=np.mgrid[:h,:w]
 n=np.random.default_rng(176).normal(0,6,(h,1))
 u=(x+y*.13)/max(10,w)-t
 a=n+48*np.exp(-((u-.27)/.1)**2)+42*np.exp(-((u-.55)/.025)**2)-37*np.cos(u*6)
 a+=38*(y==0)-48*(y==h-1)
 return I.fromarray(np.clip([156,162,174]+a[:,:,None],0,255).astype('uint8'))
def rivet(b,x,y,r=5):
 d=ID.Draw(b);d.ellipse((x-r,y-r,x+r,y+r),N)
 p=steel(2*r-2,2*r-2);m=I.new('L',p.size);ID.Draw(m).ellipse((0,0,2*r-3,2*r-3),255)
 b.paste(p,(x-r+1,y-r+1),m);d.line((x-r+3,y+2,x+r-3,y-2),N)
@lru_cache(32)
def guilloche_border(w,h,original=False):
 p=I.new('RGBA',(w*2,h*2));d=ID.Draw(p)
 for j,c in enumerate((V,G if original else "#7789a5")):
  for side in range(4):
   n=(w if side<2 else h)*2
   for k in [-1,1]:
    pts=[]
    for i in range(8,n-8):
     v=7+j+round(k*4*math.sin(i*.162+j*1.3)*math.cos(i*.039))
     pts.append([(i,v),(i,h*2-v),(v,i),(w*2-v,i)][side])
    d.line(pts,c,2)
 return p.resize((w,h),L)
def lace(b,x,y,w,h):
 p=guilloche_border(w,h,(w,h)==(260,176));b.paste(p,(x,y),p)
@lru_cache(32)
def hex_lattice(w,h,alpha=22):
 p=I.new('RGBA',(w,h));d=ID.Draw(p)
 for i in range(w//15+2):
  for j in range(h//17+1):
   x=i*15;y=j*17+8*(i%2)
   d.line([(x+5,y-8),(x+10,y),(x+5,y+9),(x-5,y+9)],(76,54,109,alpha))
 return p
def mesh(b,x,y,w,h):
 p=hex_lattice(w,h);b.paste(p,(x,y),p)
def riso_halftone(b,box,pitch=5):
 d=ID.Draw(b,'RGBA');x,y,u,v=box
 for j in range(y,v,pitch):
  for i in range(x+((j-y)//pitch%2)*2,u,pitch):d.point((i,j),(86,49,125,95))
def raised_card(im,sheen_t=0):
 a=np.array(im,dtype='int16');h,w=a.shape[:2]
 y,x=np.ogrid[:h,:w]
 l=np.minimum(x,y);r=np.minimum(w-1-x,h-1-y)
 a+=np.rint(np.maximum(0,1-l/12)*20-np.maximum(0,1-r/12)*14).astype('int16')[:,:,None]
 b=I.fromarray(a.clip(0,255).astype('uint8'));d=ID.Draw(b)
 d.rounded_rectangle((1,1,w-2,h-2),4,outline=N)
 d.line((2,h-4,w-4,h-4,w-4,2),'#b5a99c',2)
 for i in range(14,w-10,11):d.polygon([(i,1),(i+2,4),(i+4,1)],'#bcb5ad')
 return sheen(b,sheen_t)
def cue(b,box,amount):
 if amount<=0:return
 p=b.crop(box);m=p.convert('L').point(lambda v:round(255*(.44+.56*ink.ease((v-62)/78))))
 b.paste(I.blend(p,I.new('RGB',p.size,'#e1dbd1'),amount),box[:2],m)
@lru_cache(2)
def desk_chrome(split):
 b=I.blend(paper,I.new('RGB',paper.size,'#d6d0c6'),.44)
 d=ID.Draw(b)
 def window(x,u,title):
  w=u-x;drop(b,x,44,w,580)
  p=I.blend(paper.crop((x,44,u,624)),I.new('RGB',(w,580),'#fffdf5'),.31)
  b.paste(raised_card(p),(x,44))
  d.rectangle((x,44,u-1,75),N);d.line((x+2,76,u-3,76),S)
  text(b,x+12,59,title,17,W,False)
  for i in range(3):
   k=u-69+i*21;b.paste(steel(17,16),(k,52))
   if i==0:d.line((k+3,63,k+13,63),N,2)
   elif i==1:d.rectangle((k+4,56,k+12,63),outline=N)
   else:d.line((k+4,56,k+12,64),N);d.line((k+4,64,k+12,56),N)
  for k in (x+9,u-10):rivet(b,k,614,4)
 window(35,935 if split else 1245,'PROC // CARD_ALIGN' if split else '02 / PAST_QUEUE')
 text(b,704 if split else 1005,59,'GRID: 40PX   SYNC: 138.5',16,W)
 if split:
  window(947,1245,'TRACE_TELEMETRY // 06');mesh(b,957,82,276,525)
 for i,t in enumerate(('0x02C0 / 0x001E','0x07D0 / 0x04E0')):
  text(b,40,640+i*17,t,13,S,False)
 for x in (18,1261):
  for y in (52,616):
   d.line((x-8,y,x+8,y),S);d.line((x,y-8,x,y+8),S)
 for x in range(238,1245,8):d.line((x,648,x,654+6*(x%40==6)),S)
 return b

