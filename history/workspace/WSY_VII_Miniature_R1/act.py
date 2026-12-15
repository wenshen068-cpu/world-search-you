from world import *
from PIL import ImageDraw as ID
import subprocess as sp
memory=VROOT/'A21_memory_time/parts/07.mkv'
vi_src=AS.parent/'media/VI_R3_1_F5321-6220_RGB_PCM.mkv'
viii=VROOT/'A21_memory/A21_I-IX_F0000-8856.mp4'
def decode(src,n,count):
 cmd=['ffmpeg','-nostdin','-loglevel','error','-threads','3','-i',str(src),'-vf',f'trim=start_frame={n}:end_frame={n+count}','-an','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
 with sp.Popen(cmd,stdout=sp.PIPE) as p:
  for i in range(count):
   data=p.stdout.read(2764800)
   assert len(data)==2764800
   yield np.frombuffer(data,np.uint8).reshape(720,1280,3)
  assert not p.stdout.read(1) and p.wait()==0
@cache(1)
def sign():
 return render(lambda f:p8(f),6500)[658:703,37:461]
def seven(f,arr):
 if f>6545:return arr
 if f<=6514:
  u=q(f,6500,6523);x=round(55+330*u);r=round(10+1580*u)
  mask=I.new('L',(1280,720));d=ID.Draw(mask)
  d.ellipse((x-r,350-r,x+r,350+r),255)
  if f>=6504:d.rectangle((0,45,1279,98),255)
  out=still(f)
  cv.copyTo(arr,np.asarray(mask),out)
 else:out=arr.copy()
 out[658:703,37:461]=sign()
 return out
@cache(1)
def last7():
 z=list(decode(memory,134,1))[0]
 return bitmap(I.fromarray(z))
def hand(x,y,angle,closed=False):
 with tr(x,y,angle):
  if closed:
   draw('M-143 28 L-59 -24 Q-37 -47 7 -33 L48 -21 L51 14 L16 54 L-33 44 L-105 88 Z',cream,N,5)
   for j in range(4):
    with tr(-29+21*j,-2+4*j,14):
     box(-11,-15,23,53-4*j,grad(0,-15,0,38,cream,'#efa583'),N,3,11)
     box(-7,-8,13,12,W,wood,1,4)
   draw('M-46 -14 Q-37 -43 1 -42 L37 -26 Q41 -8 23 -10 L4 -15 L-11 1',cream,N,4)
  else:
   draw('M-186 33 L-77 -6 Q-40 -38 6 -30 L54 -59 Q78 -64 70 -43 L40 -18 L105 -32 Q122 -31 113 -14 L87 0 Q100 8 80 18 Q88 28 60 36 Q57 51 22 48 L-55 45 L-160 93 Z',cream,N,5)
   for j in range(3):draw(f'M{11-j*4} {12+j*13} Q45 {15+j*11} {92-j*13} {-2+j*18}',None,wood,2.5)
   draw('M-73 15 Q-35 9 -29 32 M-56 -6 Q-42 -5 -25 3',None,wood,2.2)
  poly([(-382,95),(-101,-11),(-55,68),(-382,231)],grad(-174,0,-120,120,U,N,D),N,5)
  for j in [0,8,17]:line(-101-j,-10+j*.35,-55-j,68+j*.4,L,2.4)
  bolt(-109,35,8)
def duet(f):
 u=q(f,6634,6646)
 if f==6635:return pic(last7())
 if u<1:pic(last7())
 else:pic('board')
 with tr():
  x=mix(760,640,u);y=mix(580,360,u);w=238+404*u;h=235+126*u
  if u<1:
   for j in range(-4,5):
    line(x+j*w/4,y-h,x+j*w/4,y+h,U,1)
    line(x-w,y+j*h/4,x+w,y+j*h/4,U,1)
  if u:
   with tr():
    clip(x-649*u,y-360*u,1298*u,720*u)
    pic('board')
    for i in range(2):
     with tr(43+610*i,116):
      box(7,10,582,469,a(N,.35),None,1,24)
      box(0,0,582,469,gradmetal(291,291,i),N,4,24)
      box(9,9,564,451,grad(0,0,440,446,D if not i else '#763d4b',B,N),N,3,18)
      for j in (0,1):
       for k in (0,1):bolt(23+536*j,22+423*k,7)
      for r in [132,137,170,185,191,202]:
       dot(291,232,r,None,a(G if i else H,.43),1.4)
      for j in range(96):line(*pol(291,232,180 if j%4 else 171,j*3.75),*pol(291,232,188,j*3.75),L if i else A,1.4)
      with tr(291,431,0,1.37,.77):skyline(0,195,98,i)
    t=seq(f,6643,0,6648,-.15,6654,1,6665,.36,6674,.56)
    v=q(f,6651,6669)
    drop=seq(f,6666,0,6669,17,6674,0)
    with tr(238,403-50*t,5-23*t,2):
     box(-146,-9,245,19,grad(0,-8,0,10,W,A,B),N,2,9)
     for j in range(-126,83,15):ln([(j,3),(j+6,-3),(j+12,3)],cream,1.2)
     oval(116,4,49,22,B,N,3);oval(116,-2,49,19,F,N,2)
     oval(116,-2,40,12,grad(76,0,148,0,D,A,W),N,2);arc(116,-2,33,161,89,W,2,10)
    hand(214,398-50*t,-16*t,True)
    ax=1031-68*q(f,6643,6657);ay=445-66*q(f,6643,6657)+drop
    with tr(ax,ay,6, -1,1):hand(0,0,8)
    theta=radians(5-23*t)
    mushroom(mix(238+232*cos(theta),ax-9,v),mix(403-50*t+232*sin(theta)-53,ay-69,v)-134*4*v*(1-v),14+360*v,2.28)
    if f>6641:cursor(mix(582,ax-124,u),mix(537,ay+73,u),-28,1.16)
 if f>=6642:captions(f)
def grid(f):
 m=q(f,6856,6869);z=q(f,6840,6844)
 b=I.new('RGB',(1280,720),N)
 if m:
  b=I.blend(b,prev.old,m)
  if m>.24:
   overlay=prev.art('d6869');prev.put(b,overlay,0,0)

 g=next((i for i,(aa,ee) in enumerate(prev.windows) if aa<=f<=ee),None)
 if g!=None:
  start,end=prev.windows[g]
  eng=prev.engineering(g,q(f,start+7,end-2))
 for j in range(8):
  for i in range(8):
   group=i//4+2*(j//4);row=j%4;col=i%4
   delay=(row+col)*.77
   u=q(f,6674+delay+(group%2)*2,6684+delay+(group%2)*2)
   if not u:continue
   im=pairs.life91(group,row,col//2,col%2,min(f,6840))
   flip=0
   if group==g:
    flip=q(f,start-1+delay,start+4+delay)-q(f,end-7+.55*delay,end-2+.55*delay)
    if flip>.5:im=eng.crop((col*160,row*72,col*160+160,row*72+72))
   k=min(i,7-i)+min(j,7-j)
   v=q(f,6856+k*.76,6867+k*.28)
   x=(i+.5)*160;y=58+(j+.5)*71
   x=round(mix(x+copysign(5*z,x-640),430+(i+.5)*52.5,v))
   y=round(mix(y+copysign(4*z,y-340),112+(j+.5)*60,v))
   w=max(2,round(mix(157,52,v)*abs(cos(pi*flip))*u))
   h=max(2,round(mix(68,59,v)*(.92+.08*u)))
   l=x-w//2;r=y-h//2
   prev.box(b,l+3,r+3,w,h,wood if group%2 else T)
   if flip:prev.box(b,l-3,r,5,h,L)
   if v>.67:
    dest=mergeplate().crop((430+round(i*52.5),112+j*60,430+round((i+1)*52.5),172+j*60))
    im=I.blend(im,dest.resize(im.size),q(v,.67,.98))
   b.paste(im.resize((w,h),I.Resampling.BILINEAR),(l,r))
 if g!=None:
  x=640*(g%2);y=58+284*(g//2)
  prev.box(b,x+1,y+1,638,282,None,G,3)
  prev.box(b,292,646,696,42,green,N,2)
  prev.tx(b,640,667,f'SHARD_0{g+1} // '+prev.tags[g],25,N)
  prev.arrow(b,x+599,y+round(35+211*q(f,start,end)),38,.81)
 if f<=6750:prev.log(b,f)
 if f>=6865:
  b=I.blend(b,mergeplate(),q(f,6864,6868))
 if f>=6857:prev.box(b,0,0,1280,55,N)
 prev.pieces(b,f)
 prev.line(b,f)
 if f>=6845:
  y=round(749-82*q(f,6844,6850)+6*q(f,6853,6855)+87*q(f,6856,6862))
  prev.box(b,514,y-22,252,48,green if f>=6855 else D,L,3)
  prev.tx(b,640,y,'[ MERGE ]',28,N if f>=6855 else W)
  prev.arrow(b,round(seq(f,6845,1187,6851,722,6856,722,6868,886)),round(seq(f,6845,565,6851,656,6855,663,6868,586)),seq(f,6845,44,6851,-142,6856,-142,6868,-45))
 if f<6692:
  a=duoend().copy()
  for j in range(8):
   for i in range(8):
    delay=(j%4+i%4)*.77+(i//4)*2
    u=q(f,6674+delay,6684+delay)
    w=round(80*u);x=i*160+80;y=58+j*71
    if w:a.paste(b.crop((x-w,y,x+w,y+71)),(x-w,y))
  a.paste(b.crop((0,0,1280,58)),(0,0));a.paste(b.crop((0,626,1280,720)),(0,626));b=a
 return np.asarray(b)
@cache(1)
def mergeplate():
 b=prev.old.copy();prev.put(b,prev.art('d6869'),0,0);return b
@cache(1)
def duoend():
 b=I.fromarray(render(duet,6674));b.paste(I.open(AS/'board.png').crop((0,58,1280,102)),(0,58));return b
def finale(f):
 # Retain 91 typography and hinge construction, remove duplicate status.
 b=prev.old.copy();prev.chrome(b,f,'MERGE' if f<6998 else 'BLOOM_LAB',True)
 prev.box(b,0,0,910,41,prev.PAPER)
 if f<6998:prev.tx(b,105,20,'07 / MERGE',20,prev.J)
 prev.merge(b,f)
 if f<6977:b.paste(prev.old.crop((889,46,1182,99)),(889,46))
 if 6961<=f<6986:
  t=q(f,6961,6978);s=.52+.48*t
  im=prev.view().crop((183,235,280,324)).resize((round(97*s),round(89*s)),I.Resampling.LANCZOS)
  x=430-220*q(f,6961,7012)
  im.putalpha(im.getchannel('A').point(lambda a:round(a*(q(f,6961,6972)-q(f,6978,6985)))))
  prev.put(b,im,x-27*s,280-45*s)
 prev.line(b,f);prev.log(b,f)
 return np.asarray(prev.fx.clean(b))
def frame(f):
 if f<6500:return still(f)
 if f<=6634:return seven(f,list(decode(memory,f-6500,1))[0])
 if f==6635:return list(decode(memory,134,1))[0]
 if f<=6674:return render(duet,f)
 if f<=6868:return grid(f)
 return finale(f)
if __name__=='__main__':
 for n in sys.argv[1:]:
  I.fromarray(frame(int(n))).save(n+'.png')


