from scene import *
from scipy.io.wavfile import write
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','song.mp3','-ac','1','-ar','12000','-f','s16le','-']),'<i2')
for j,rg in enumerate([(0,7),(7,13)]):
 z=[]
 for c,e in zip(cues[slice(*rg)],ends[slice(*rg)]):
  for f,h in zip(c,c[1:]+[e+1]):
   if f<=6220:z.extend([a[f*400:h*400],np.zeros(1600,dtype='i2')])
  z.append(np.zeros(4000,dtype='i2'))
 write(f'cut{j}.wav',10000,np.concatenate(z))
