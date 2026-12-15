from engine import *
from concurrent.futures import ProcessPoolExecutor
import time
part=D/'parts';part.mkdir(exist_ok=True)
opt=['ffmpeg','-nostdin','-v','error','-xerror','-threads','2','-filter_threads','1','-y']
raw=['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0']
def encoder(path):
 return sp.Popen(opt+raw+['-c:v','libx264rgb','-crf','0','-preset','ultrafast','-g','30','-threads','2',str(path)],stdin=sp.PIPE)
def render(n):
 a,e,b,c,d=ranges[n]
 now=time.time()
 s=Session(n)
 label='05_worn' if n==5 else f'{n:02}'
 # At seven the selected R5 changes the outer telescope only, before the actress leaves.
 p=encoder(part/(label+'.mkv'))
 try:
  for f,z in readseg(clip(n),a,d):
   if n==7 and f<=6545:
    if f==a:ext=dict(readseg(context(n),a,6545))
    z=ext[f]
    if f>=6515:
     new=s.draw(f);z[:650,175:540]=new[:650,175:540]
   elif n!=8 or f>=7754:
    z=s.draw(f)
   p.stdin.write(z.tobytes())
   if f in [b-early[n],b,b+4,c-2,c,d-5,d-1,d]:I.fromarray(z).save(part/(label+'_'+str(f)+'.png'))
  print(n,a,d,round(time.time()-now,2),len(s.field.g),flush=True)
 finally:
  p.stdin.close()
  assert p.wait()==0
 record={'pose':s.state,'cells':len(s.field.g),'first':s.field.first,'clean':c,'travel':s.field.pick.tolist()}
 (part/(label+'.json')).write_text(json.dumps(record,indent=1),'utf-8')
if __name__=='__main__':
 args=list(map(int,sys.argv[1:]))
 if len(args)==1:render(args[0])
 else:
  from concurrent.futures import ThreadPoolExecutor
  def one(n):sp.run([sys.executable,'-B',__file__,str(n)],check=True)
  with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(one,args))
