"""R2.1 native pixels for three layers: the A20 paper, the two paths, and the final handoff."""
from press import *
from PIL import Image,ImageDraw
LEFT=(640,380)
TRACES=[[(640,380),(653,405),(685,351),(753,297),(859,224),(983,179),(1023,131)],[(640,380),(595,344),(559,353),(548,382),(574,410),(609,403),(638,383)]]
def plate_motion(f):
 # Face centre y, face width, height, cursor x,y, rotation, scale, finger pressed.
 return {
  6108:(529,.974,.876,1083,530,-45,1.29,False),
  6109:(539,.907,.734,1036,470,-40,1.23,False),
  6110:(553,.840,.551,960,453,-31,1.16,False),
  6111:(564,762/896,68/106,919.148148,468,-29.88889,1.12365,False)
 }.get(f,(525,1,.96,1084,563.4,-47+3*sin(85*.19),1.36,True))
def plate_draw(f):
 from crash import lead
 from key import RETURN_MARK,metal
 if f==6111:
  # New colour is confined to the inside of the existing 762 x 68 face.
  # Never re-sample the type or the A20 pointer.
  outer=grad(259,529,1021,597,'#b07837',L,G,'#bf7d36','#ffe3a6')
  box(261,532,758,64,None,outer,1.6)
  box(984,549,30,30,grad(982,548,1009,579,'#594073',D,N),G,1.45,5)
  with tr(999,564,0,.39):
   with tr(0,44):poly(RETURN_MARK,'#fff6da')
  line(960,533,1002,533,W,1.4)
  return
 yy,sx,sy,x,y,rot,sc,down=plate_motion(f)
 if f>=6108:
  k=f-6107;wid=(936,861,785)[k-1];h=(130,111,85)[k-1]
  brass=metal(640-wid/2,0,wid,0)
  box(640-wid/2,598-h,wid,h,N,N,2,6)
  box(642-wid/2,600-h,wid-4,h-4,None,brass,k*.65,5)
  box(647-wid/2,592,wid-14,3,brass)
 with tr(640,yy,0,sx,sy):
  with tr(-640,-470):
   lead(f,False)
 cursor(x,y,rot,sc,down)
def over_rgb(out,layer):
 bg=out.astype(np.uint16)
 alpha=layer[:,:,3:4].astype(np.uint16)
 return np.minimum((bg*(255-alpha)+127)//255+layer[:,:,:3],255).astype(np.uint8)
def native(f,layer):
 # Retain the A20 chart and clock. Drawing the paths on native pixels avoids endpoint resampling.
 if f==6111:
  out=np.array(Image.open(AS/'join.png').convert('RGB'))
  nxt=np.asarray(Image.open(AS/'A20_6112.png').convert('RGB'))
  out[452:544,886:975]=nxt[452:544,886:975]
  return over_rgb(out,layer)
 out=Image.open(AS/'board.png').convert('RGB')
 d=ImageDraw.Draw(out)
 if f>=6095:
  for deg in range(0,360,90):
   d.line(tuple(round(v) for v in (*pol(640,380,6,deg),*pol(640,380,24,deg))),fill='#664383',width=2)
  d.ellipse((627,367,653,393),outline='#664383')
  for j,pts in enumerate(TRACES):
   # Preserve R2 growth times. Both paths start at (640,380) with no animated carrier.
   v=6*q(f,6094,6104-2*j);k=int(v);pp=pts[:k+1]
   if k<6:pp.append(tuple(round(mix(u,w,v-k)) for u,w in zip(pts[k],pts[k+1])))
   col=['#b66e27','#745182'][j]
   d.line(pp,col,8,joint='curve')
   x,y=pp[-1];d.ellipse((x-7,y-7,x+7,y+7),fill=col)
   for x,y in pp[1:-1]:d.ellipse((x-3,y-3,x+3,y+3),fill='#f6f2ea')
 # Native A20 header, lower bar and subtitle, all from this exact global frame.
 strips=Image.open(AS/'twins'/f'{f}.png')
 out.paste(strips.crop((0,0,1280,39)),(0,0))
 out.paste(strips.crop((0,39,1280,149)),(0,610))
 return over_rgb(np.asarray(out),layer)

