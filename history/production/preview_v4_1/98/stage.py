from plates import *
from words import *
import hashlib
ranges={'d':(7318,7420),'f':(7523,7626),'h':(7727,7779),'j':(7915,8272)}
IND='#20233f';PLUM='#543969';OCH='#99502d';LIT='#fff4ce';BR='#da9937';TEAL='#336c68';MIST='#a09a9e';DUSK='#675678'
def layer():return I.new('RGBA',(1280,720))
def ink(b,z,q=1,x=0,y=0):
 if q<=0:return
 if q<1:z=z.copy();z.putalpha(z.getchannel('A').point(lambda a:round(a*q)))
 if b.mode=='RGBA':b.alpha_composite(z,(round(x),round(y)))
 else:put(b,z,x,y)
def diamond(b,x,y,r,c,o=None):
 poly(b,[(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c,o)
def star(b,x,y,r,c):
 poly(b,[(x+i*r,y+j*r) for i,j in [(0,-1),(.2,-.2),(.86,0),(.2,.2),(0,1),(-.2,.2),(-.86,0),(-.2,-.2)]],c)
def disc(b,x,y,r,c,outline=None,k=1):dot(b,round(x),round(y),round(r),c,outline,k)
def arc(b,x,y,r,start,end,c,w=1):
 ID.Draw(b).arc((x-r,y-r,x+r,y+r),start,end,c,w)
def axis(b,x,y,r,a,z,step,col,small,large):
 for j,t in enumerate(np.arange(a,z,step)):ln(b,[polar(x,y,r,t),polar(x,y,r-(small if j%5 else large),t)],col,2 if j%10==0 else 1)
def bolt(b,x,y,r=6):
 disc(b,x+2,y+3,r,IND);disc(b,x,y,r,'#965537',N)
 disc(b,x,y,r-2,'#efcb8f',W);ln(b,[x-r+3,y+2,x+r-3,y-2],IND,2)
def shadow(b,z,x,y,alpha=82):
 sh=I.new('RGBA',z.size,IND);sh.putalpha(z.getchannel('A').point(lambda a:round(a*alpha/255)));ink(b,sh,1,x,y)
@lru_cache(40)
def brass(w,h,vertical=False):
 # Engraved stock with two silver-gold reflections, darker return face and bevels.
 if vertical:return brass(h,w).transpose(I.Transpose.TRANSPOSE)
 u=np.arange(w)[None,:];v=np.arange(h)[:,None]
 t=v/max(1,h-1)
 base=np.array([207,164,118])+np.interp(t,[0,.06,.11,.28,.52,.68,.78,.92,1],[20,55,-31,30,15,-26,16,32,-46])[...,None]
 n=np.random.default_rng(3).normal(0,4,(h,w))+np.sin(v*4)*4
 a=base+(n+12*np.cos(.053*u)+22*np.exp(-((u+.65*v-.58*w)/16)**2))[...,None]
 z=I.fromarray(np.uint8(np.clip(a,0,255)))
 box(z,0,0,w,h,None,N,2);ln(z,[2,h-4,2,2,w-3,2],LIT);ln(z,[3,h-3,w-3,h-3,w-3,3],OCH,2)
 return z
def scale_marks(b,x,y,w,sign=1):
 for j in range(0,w,4):
  ln(b,[x+j,y,x+j,y+sign*(13 if j%40==0 else 9 if j%20==0 else 5)],IND,1)
@lru_cache(2)
def stock98(quiet):
 b=fx.stock(1280,720,[245,237,222] if not quiet else [244,239,229],139,3.65)
 d=ID.Draw(b,'RGBA')
 for i in range(0,1281,40):d.line([i,0,i,674],(90,70,108,11 if not quiet else 5))
 for i in range(0,675,40):d.line([0,i,1280,i],(90,70,108,11 if not quiet else 5))
 if not quiet:
  for y in range(80,670,120):
   for x in range(80,1270,120):
    d.line([x-3,y,x+3,y],(80,67,90,51));d.line([x,y-3,x,y+3],(80,67,90,51))
 return b
@lru_cache(2)
def sunlight(quiet):
 z=I.new('RGBA',(1610,674));d=ID.Draw(z)
 def glade(x,w,color):
  d.polygon([(x,0),(x+w,0),(x+w-393,675),(x-393,675)],color)
 glade(360,152,(86,61,112,9 if quiet else 25));glade(534,397,(255,249,194,32 if quiet else 119))
 glade(952,55,(255,244,154,19 if quiet else 89));glade(1100,302,(121,79,107,7 if quiet else 17))
 for y in range(0,674,6):
  for x in range(0,1610,6):
   u=x+y*.582
   if 332<u<515 or 540<u<961 or 1086<u<1382:
    r=1 if (u<515 or u>1086) else 0
    k=x+y%12//2
    d.ellipse((k-r,y-r,k+r,y+r),(93,61,102,11 if quiet else 33) if r else (199,113,41,37 if quiet else 88))
 return z
def field(f,quiet=False):
 b=stock98(quiet).copy();ink(b,sunlight(quiet),1,-144+round(29*sin(f*.026)+6*cos(f*.08)),0)
 return b
def furniture(b,f,n,lab):
 s=f//30;a,e=ranges[n];q=(f-a)/(e-a)
 bottom(b,f,lab)
 box(b,0,0,1280,43,IND);box(b,0,42,1280,2,OCH);box(b,0,44,1280,2,LIT)
 box(b,18,8,126,26,'#e6d6c2');tx(b,81,21,'VIII / '+n.upper(),19,N)
 txt(b,163,21,lab,19,'#f6e9d4')
 for i in range(70):
  x=365+8*i;active=i<=round(q*69)
  box(b,x,12 if i%5==0 else 16,5,18 if i%5==0 else 11,(G if i%5 else '#ffeabc') if active else '#4c5268')
 diamond(b,367+round(q*69)*8,7,4,'#ffc86e')
 tx(b,1104,21,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',19,W)
 for sign,x in [(1,18),(-1,1261)]:
  ln(b,[x,62,x,654],B)
  for j in range(98):
   y=67+j*6;ln(b,[x,y,x+sign*(13 if j%10==0 else 7 if j%2==0 else 3),y],S)
  for y in (65,652):
   ln(b,[x,y,x+sign*35,y],IND,2);diamond(b,x,y,5,N);diamond(b,x,y,2,W)
  diamond(b,x,round(78+554*q),6,U);diamond(b,x,round(78+554*q),2,W)
def caption(b,f,y=82):
 text=shown(f)
 if not text:return
 i=lineat(f);a=cues[i][0];x=65;sz=31
 z=layer()
 ln(z,[53,y+27,1226,y+27],S);ln(z,[53,y+30,1226,y+30],W)
 for k in range(51):
  xx=1220-5*k;ln(z,[xx,y+26,xx,y+26-(10 if k%8==0 else 4)],J)
 for j,word0 in enumerate(text.split()):
  w=round(fx.font(sz).getlength(word0))
  if j==len(text.split())-1:
   box(z,x-7,y-20,w+14,41,PLUM);txt(z,x,y,word0,sz,W)
   u=prog(f,a[j]-1,a[j+1] if j+1<len(a) else cues[i][1])
   box(z,x-7,y+21,1+round((w+14)*u),5,TEAL)
  else:txt(z,x,y,word0,sz,IND)
  x+=w+21
 ink(b,z,{7763:.72,7764:.28}.get(f,1))
glyph.update(L=[[16,0],[16,164],[110,164]],W=[[10,0],[10,164],[55,130],[100,164],[100,0]],_=[[0,164],[103,164]])
@lru_cache(96)
def letter(ch,h,c):
 # Stroke skeleton and ink layers from IV-h. I has a narrower native form.
 a=typeplate(ch,h,c).copy()
 return a.crop(a.getbbox())
def logotype(b,x,y,t,h,tracking,c):
 x0=x
 for ch in t:
  if ch==' ':x+=round(.32*h);continue
  a=letter(ch,h,c)
  ink(b,a,1,x,y+(h-a.height)//2 if ch!='_' else y+h-a.height)
  x+=round(h*.72+tracking)
 return x-x0

