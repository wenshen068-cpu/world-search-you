from core23 import *
sys.path.insert(0,str(vii))
import register5 as r,press as p
m=r.cells
original=m.life91
def points(l):
 return list(zip(l[0::2],l[1::2])) if np.isscalar(l[0]) else l
def ln(z,l,c=m.N,w=1):
 pts=points(l)
 if c==m.pearl and w>=28:
  x,y=pts[-1];c=p.grad(x,y-13,x,y+16,'#fffcf4','#fbe3d5','#e6b2a0')
 p.ln(pts,c,w)
def oval(z,x,y,u,v,c=None,o=None,k=1):
 if c==m.pearl:c=p.grad(x-u,y-v,x+u,y+v,'#fffff3','#ffece3','#efbdac')
 if c==m.rose:c=p.grad(x,y-v,x,y+v,'#ffb6a3','#df747b')
 p.oval(x,y,u,v,c,o,k*.89)
def box(z,x,y,u,v,c=None,o=None,k=1):
 if c in ('#985868','#ae6560','#bf7960','#df9656'):c=p.grad(x,y,x+u*.7,y+v,'#813f56',c,'#f5bd71')
 if c==m.brass:c=p.grad(x,y,x,y+v,'#f6d478','#b76634')
 p.box(x,y,u,v,c,o,k)
def poly(z,pts,c,o=None,k=1):
 if c=='#d18a77':c=p.grad(pts[0][0],0,pts[1][0],0,'#854545','#f1b184','#bd7952')
 p.poly(pts,c,o,k)
m.oval=oval;m.dot=lambda z,x,y,u,*args:oval(z,x,y,u,u,*args)
m.poly=poly;m.box=box;m.ln=ln
@lru_cache(270)
def cel(g,row,t):
 surf=p.sk.Surface(1600,360);old=getattr(p,'b',None)
 try:
  p.b=surf.getCanvas();p.b.scale(5,5)
  p.box(0,0,320,72,p.grad(0,0,0,72,*(['#333957','#464e79','#323c65'] if g==0 else ['#653f5d','#85566c','#613952'])))
  for x in range(-72,320,9):p.line(x,0,x+72,72,p.a(p.H,.145),1)
  (m.paw if g==0 else m.window)(None,row,t)
  for x in (0,160):
   for i in (x+7,x+153):
    for j in (6,66):r.bolt(i,j,2.3)
   p.box(x+1,1,158,70,None,p.W,2)
 finally:p.b=old
 return I.fromarray(surf.makeImageSnapshot().toarray(colorType=p.sk.ColorType.kRGBA_8888_ColorType)[:,:,:3]).resize((320,72),I.Resampling.LANCZOS)
def newcells(g,row,col,side,f):
 if g in (1,3):return original(g,row,col,side,f)
 return cel(g,row,m.key(g,row,col,f)).crop((160*side,0,160*side+160,72))
m.life91=newcells
r.front.cache_clear()
def stream():
 for f in range(6675,6869):yield f,r.version5(f)
if __name__=='__main__':
 if 'bake' in sys.argv:renderpatch('VII_cells',6675,6868,stream(),[6675,6714,6805,6847,6868])
 else:
  for f in [6714,6847,6675]:checktile(r.version5(f),'t'+str(f))

