from atelier import *
import time
def single(f):
 if 7013<=f<=7420:
  from garden import garden
  if f==7013:return cv.cvtColor(cv.imread(str(SRC/'7013.png')),cv.COLOR_BGR2RGB)
  return printFrame(f,garden,1.5)
 if 7421<=f<=7726:
  from hand import hand
  return printFrame(f,hand,1.5)
 if 7832<=f<=8271:
  from air import air
  return printFrame(f,air,1.5)
 return cv.cvtColor(cv.imread(str(SRC/f'{f}.png')),cv.COLOR_BGR2RGB)
def go(l,h):
 target=out/f'part_{l}_{h}.mkv'
 start=time.time()
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-an','-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','2','-y',str(target)],stdin=sp.PIPE)
 try:
  for f in range(l,h+1):
   ar=single(f)
   p.stdin.write(ar.tobytes())
   if f%50==0:print(l,f,round(time.time()-start,2),flush=True)
 finally:
  p.stdin.close();assert p.wait()==0
 print('DONE',target,round(time.time()-start,2),flush=True)
if __name__=='__main__':
 if sys.argv[1]=='frames':
  for f in map(int,sys.argv[2:]):Image.fromarray(single(f)).save(out/f'F{f}.png')
 else:go(*map(int,sys.argv[1:]))

