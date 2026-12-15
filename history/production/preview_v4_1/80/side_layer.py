"""Source coordinates, original origin at (0,48). No resampling of face or clothing."""
from PIL import Image,ImageDraw
import numpy as np
import cv2
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
src=np.array(Image.open('raw.png').convert('RGB'))
lo=src.min(2).astype(float)
# White paper and enclosed gaps have neutral highlights. Retain jewel glints.
y,x=np.indices(lo.shape)
mat=np.clip((247-lo)/175,0,1)
mat[(lo<216)&(src.max(2)-lo>24)]=1
mat[(x>386)&(x<516)&(y>212)&(y<331)]=1
mat[(x>=297)&(x<535)&(y>=168)&(y<535)]=1
mat[(x>=412)&(x<536)&(y>=710)&(y<888)]=1
mat[(x>=384)&(x<607)&(y>=540)]=1
mat[(x>=290)&(x<390)&(y>=751)]=1
mat[(x>=221)&(x<401)&(y>=844)]=1
mat[mat<.045]=0
rgb=np.clip(255-(255-src.astype(float))/np.maximum(.01,mat[...,None]),0,255)
rgba=np.dstack([rgb,mat*255]).astype('uint8')
S=3
canvas=Image.new('RGBA',(1330*S,1072*S))
d=ImageDraw.Draw(canvas)
ink='#10051e'
def bez(p):
 t=np.linspace(0,1,91)[:,None]
 return ((1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3])
def line(a,c,w):
 d.line([tuple(v) for v in ((a+[0,48])*S).round().astype(int)],c,round(w*S),joint='curve')
def leaf(a,b,col,n,edge=ink):
 a,b=bez(a),bez(b)
 d.polygon([tuple(v) for v in ((np.vstack([a,b[::-1]])+[0,48])*S).round().astype(int)],col)
 for u in np.linspace(.1,.91,n):
  q=a*(1-u)+b*u
  line(q[:int(69+u*18)],'#712495',1.55)
 for p in [a,b]:line(p,edge,3)
leaf([[405,4],[409,-8],[412,-22],[416,-32]],[[447,4],[436,-9],[425,-23],[416,-32]],'#bd65ef',5)
leaf([[413,3],[414,-7],[415,-17],[416,-26]],[[431,3],[426,-8],[422,-15],[416,-26]],'#ff9294',0,'#8a305f')
# Continue the last source column on separate curved paths. No rectangular overlay.
# Each pixel row enters at the same y with its own original pigment and alpha.
for top,bot,tip,ty,bow in [(567,575,1160,521,39),(586,755,1268,520,141),(755,776,1212,663,98),(776,890,1300,699,95),(890,1024,1241,851,70)]:
 for j in range(top*S,bot*S):
  u=j/S;v=(u-top)/(bot-top)
  a=bez([[1023,u],[1118,u+bow*(.34+.36*v)],[tip-22,ty+bow*(.65+.67*v)], [tip,ty]])
  line(a,tuple(rgba[int(u),1023].tolist()),1.6)
 for v in (0,.09,.2,.27,.63,.83,.94,1):
  u=top+v*(bot-top)
  a=bez([[1023,u],[1118,u+bow*(.34+.36*v)],[tip-22,ty+bow*(.65+.67*v)],[tip,ty]])
  line(a if v in (0,1) else a[8+int(15*v):],ink if v in (0,1) else '#8c30bb',3 if v in (0,1) else 1.35)
z=canvas.resize((1330,1072),Image.Resampling.LANCZOS)
z.alpha_composite(Image.fromarray(rgba),(0,48))
z.save('side.png')
assert np.array_equal(np.array(z)[48+175:48+400,310:520,:3],src[175:400,310:520])
print(z.getbbox())



