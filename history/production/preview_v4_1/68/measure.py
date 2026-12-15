import numpy as np,subprocess as sp
from PIL import Image,ImageDraw
from pathlib import Path
song=next(Path('../../../v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3'))
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(song),'-ss','81','-t','30','-ar','16000','-f','f32le','-']),'<f').reshape(-1,2)
mid,side=a.mean(1),np.diff(a,axis=1).ravel()/2
im=Image.new('RGB',(1400,1320))
d=ImageDraw.Draw(im)
for j in range(6):
 start=2470+140*j
 for x in range(1400):
  t=round((start-2430+x/10)*1600/3)
  m,s=[abs(np.fft.rfft(q[t-600:t+600]*np.hanning(1200))) for q in (mid,side)]
  p=np.maximum(m-s*1.3,0)
  z=np.r_[p[:156],p[156:596].reshape(-1,10).mean(1)]
  im.paste(Image.fromarray(np.uint8(np.clip(58*np.log1p(z[::-1]*2.3),0,255)[:,None])),(x,j*220))
 for x in range(0,1400,100):
  d.line((x,j*220,x,j*220+200),'#424177');d.text((x,j*220+200),str(start+x//10))
im.save('signal.png')
