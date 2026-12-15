from base import *
import wave
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(song),'-ar','15000','-ac','1','-f','s16le','-']),'<i2')
for f,g in [(7013,7421),(7421,7730),(7727,7915),(8270,8319)]:
 with wave.open(f'sample{f}.wav','wb') as w:
  w.setparams((1,2,12000,0,'NONE',''));w.writeframes(a[f*500:g*500].tobytes())
b=I.new('L',(1100,9*135))
for i,t in enumerate((7010,7110,7210,7315,7420,7520,7625,7725,7830)):
 p=t*500;z=np.stack([np.abs(np.fft.rfft(a[j-420:j+420]*np.hanning(840)))[:220] for j in range(p,p+55000,50)])
 b.paste(I.fromarray(np.clip(70+38*np.log(z.T[::-1]/32768+.01),0,255).astype('uint8')).resize((1100,120)),(0,i*135));d=ID.Draw(b)
 for x in range(0,1100,50):d.text((x,120+i*135),str(t+x//10),255);d.line((x,i*135,x,119+i*135),95)
b.save('voice.png')
