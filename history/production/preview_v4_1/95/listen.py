import subprocess as sp, numpy as np,wave
from PIL import Image as I,ImageDraw as ID
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','song.mp3','-ar','15000','-ac','1','-f','s16le','-']),'<i2')
b=I.new('L',(1240,960))
for i,t in enumerate((8270,8380,8490,8600)):
 p=t*500;z=np.stack([np.abs(np.fft.rfft(a[j-280:j+280]*np.hanning(560)))[:211] for j in range(p,p+62000,50)])
 b.paste(I.fromarray(np.clip(80+31*np.log(z.T[::-1]/32768+.01),0,255).astype('uint8')),(0,i*240));d=ID.Draw(b)
 for x in range(0,1240,50):d.text((x,211+i*240),str(t+x//10),255);d.line((x,i*240,x,211+i*240),75)
b.save('voice.png')
def hear(c):
 with wave.open('words.wav','wb') as w:
  w.setparams((1,2,11025,0,'NONE',''))
  for i,h in enumerate(c):
   for f,g in zip(h,h[1:]):w.writeframes(a[f*500:g*500].tobytes()+bytes(5100))
   w.writeframes(bytes(5600))
