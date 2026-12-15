"""Per-frame maxima of short-time positive spectral flux and RMS in the supplied mix."""
from package import *
from scipy.io import wavfile
def measure():
 sr,data=wavfile.read(SONG);assert sr==44100
 x=data.mean(1).astype('f')
 frames=np.arange(6009,6095)
 # 10 equally spaced analyses per frame. Flux is referenced to the preceding 10 ms.
 center=(frames[0]-5559)*1470+np.arange(-3,10*len(frames))*147+73
 out={}
 for k,lo,hi,n in [('bass',36,148,2048),('mid',250,3200,1024),('high',3900,13500,768)]:
  freq=np.fft.rfftfreq(n,1/sr); idx=(freq>=lo)&(freq<hi)
  y=x[center[:,None]+np.arange(-n//2,n//2)]*np.hanning(n)
  val=np.abs(np.fft.rfft(y,axis=1)[:,idx])
  flux=np.maximum(0,val[3:]-val[:-3]).sum(1).reshape(-1,10)
  out[k]=flux.max(1)/flux.max()
  out[k+'_ms']=(flux.argmax(1)*147+73)/44.1
  eng=np.linalg.norm(val[3:],axis=1).reshape(-1,10).max(1)
  out[k+'_rms']=eng/eng.max()
 return {int(f):{k:round(float(col[ii]),4) for k,col in out.items()} for ii,f in enumerate(frames)}
if __name__=='__main__':
 for f,c in measure().items():
  print(f,*['%2d'%int(c[k]*99+.5) for k in ['bass','mid','high','bass_rms','mid_rms','high_rms']])

