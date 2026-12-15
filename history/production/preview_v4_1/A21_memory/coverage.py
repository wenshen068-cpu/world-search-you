from make import *
from disperse import TIME
def test():
 for name,nums in [('early',[1,2,3,4,5]),('late',[7,8,9])]:
  m=importlib.import_module(name+'.scene')
  original=m.memory
  def headcheck(b,z,f,n,star,bun,height,*args,**kw):
   x,y=map(round,bun)
   h={1:70,2:64,3:56,4:50,5:64,7:48,8:56,9:88}[n]
   a=np.array(z.getchannel('A'))
   center=a[y-h//2:y+h//2,x-2:x+3]
   run=[]
   for i in range(x-14,x+15):
    col=np.min(a[y-50:y+50,i-2:i+3],axis=1)> (140 if n==7 else 249)
    for d in range(1,51):
     if not col[50-d:50+d].all():break
    run.append((2*(d-1),i))
   print('head coverage',f,n,(x,y),h,np.min(center),np.mean(center).round(1),'best',max(run))
   return original(b,z,f,n,star,bun,height,*args,**kw)
  m.memory=headcheck
  for n in nums:
   f=TIME[n][2]-1
   m.render(f,Image.new('RGBA',(1280,720)))
  m.memory=original
if __name__=='__main__':test()
