from memory import *
from table import *
def frame(f):
 assert 8273<=f<=8856
 f=min(f,8765)
 if 8320<=f<=8359:return fx.clean(memory(f))
 b=old.copy()
 if f<8320:dog_a(b,f)
 elif f<=8416:dog_b(b,f)
 elif f<=8710:chase(b,f)
 else:seal(b,f)
 strip(b,f);caption(b,f)
 return fx.clean(b)
if __name__=='__main__':
 a=list(map(int,sys.argv[1:]))
 z=I.new('RGB',(1280,360*ceil(len(a)/2)),W)
 for i,f in enumerate(a):
  q=frame(f);put(z,q.resize((640,360),L),i%2*640,i//2*360)
 z.save('test.png')
