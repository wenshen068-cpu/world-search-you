import hands as h,domestic as d,life_build as lb
from domestic import *
dest=ROOT/'Mixed_R2';dest.mkdir(exist_ok=True)
@cache(150)
def spoon(j,t):
 surf=sk.Surface(1600,360);old=getattr(press,'b',None);press.b=surf.getCanvas();press.b.scale(5,5)
 press.b.clear(rgb('#325b60'))
 for x in range(-72,320,9):line(x,0,x+72,72,a(H,.16),1)
 h.grip(t,j)
 x=seq(t,0,278,6,259,14,237+j*6,20,237+j*6,28,278)
 y=seq(t,0,41,12,32,16,32,18,37,21,32,29,41)
 with tr(x,y,-11+5*j,.74):
  poly([(0,0),(-17,30),(-6,26),(-6,44),(6,44),(6,26),(17,30)],W,N,3)
 k=q(t,7,17)
 ang=.13+.065*q(t,1,5)-.43*(q(t,5,10)-q(t,12,20))
 if t<27:
  mx=mix(46+74*cos(ang),x,k);my=mix(34+74*sin(ang),y-2,k)-3*sin(k*pi)
  if 8<=t<=15:
   for i in [0,1]:line(mx-40,my+i*5,mx-22,my+i*5-1,cream,1.3)
  with tr(mx,my,-10*sin(pi*k),(.76+.2*k)*(1-q(t,23,27))):
   draw('M-23 0 C-19 -25 16 -25 23 0 Z',grad(0,-18,0,0,pink,'#b03c32'),N,2)
   oval(0,0,23,5,cream,N,1.8)
   for u in range(-4,5):line(u*3,-2,u*4,2,wood,1)
   for xx,yy in [(-11,-7),(0,-13),(9,-7)]:dot(xx,yy,2.8,W)
 if 17<=t<=21:
  for s in [-1,1]:line(x+s*27,y-9,x+s*36,y-13,L,2)
 for x in (0,160):
  for i in (x+7,x+153):
   for y in (6,66):bolt(i,y,2.3)
  box(x+1,1,158,70,None,W,2)
 press.b=old
 return I.fromarray(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)[:,:,:3]).resize((320,72),I.Resampling.LANCZOS)
def varied(g,row,col,side,f):
 t=cells.key(g,row,col,f)
 if g==1 and col==0:z=spoon(row,t)
 elif g==3 and col==1:z=h.upgraded(g,row,t)
 else:z=d.revised(g,row,t)
 return z.crop((side*160,0,side*160+160,72))
def proof():
 cells.life91=varied
 I.fromarray(grid(6719)).save(dest/'6719.png')
 z=I.new('RGB',(1280,576))
 for j,t in enumerate([3,9,16,24]):
  for i,img0 in enumerate([spoon(j,t),h.upgraded(3,j,t)]):z.paste(img0.resize((640,144),I.Resampling.LANCZOS),(i*640,j*144))
 z.save(dest/'hands.png')
 before=I.open(ROOT/'6719.png')
 after=I.open(dest/'6719.png')
 cmp=I.new('RGB',(1280,568))
 for i,im in enumerate([before,after]):cmp.paste(im.crop((640,58,1280,626)),(640*i,0))
 cmp.save(dest/'compare.png')
if __name__=='__main__':
 lb.out=dest;lb.proof=proof
 if 'test' in sys.argv:proof()
 else:lb.run()
