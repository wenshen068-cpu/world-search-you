from common import *
def bottom(b,f,name):
 b.paste(bar,(0,674));box(b,145,681,232,28,W);tx(b,261,695,'[ '+name+' ]',21)
 box(b,1039,682,207,28,N);tx(b,1143,696,'12.15 '+clock(f),24,W)
def edge(b,f):
 t=prog(f,8150,8270);y=round(360+160*t);th=round(1+3*t)
 for x in [210,1070]:
  h=round(105*prog(f,8200,8268))
  if h:
   for a in [x-7,x+7]:ln(b,[a,y,a,y+h],B,2)
   ln(b,[x-7,y+h,x+7,y+h],B,2)
   ln(b,[x+4,y,x+4,y+h-2],T)
   if h>32:
    ln(b,[x-6,y+25,x+6,y+25],B);fx.rivet(b,x,y+13,4)
 if th>=3:box(b,0,y+th,1280,2,T)
 box(b,0,y,1280,th,N)
def end(f):
 b=old.copy();bottom(b,f,'ORBIT');edge(b,f);return fx.clean(b)
if __name__=='__main__':
 Path('keys/VIII-j').mkdir(exist_ok=True,parents=True)
 end(8272).save('keys/VIII-j/F8272.png')
