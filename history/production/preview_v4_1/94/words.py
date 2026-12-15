from base import *
lyrics=[l for l in M['lyrics'] if l['shot'].startswith('VIII')]
cues=[
([7018,7025,7031,7038,7080,7085],7111),
([7122,7129,7136,7142,7149,7174,7193],7212),
([7220,7235,7241,7248,7267,7274],7311),
([7323,7330,7337,7350,7376,7396,7408],7419),
([7426,7432,7438,7445,7483,7489],7520),
([7525,7532,7538,7545,7551,7577,7590,7596,7603],7626),
([7631,7642,7655,7675,7681,7688,7692,7695],7727),
([7735,7742,7749,7759,7786,7808,7819],7829),
([7835,7845],7877)]
def lineat(f):
 if 7765<=f<=7779:return None
 return next((j for j,(a,z) in enumerate(cues) if a[0]<=f<=z),None)
def shown(f):
 i=lineat(f)
 if i is None:return ''
 w=lyrics[i]['text'].split()
 return ' '.join(w[:sum(f>=v for v in cues[i][0])])
def word(f):return (shown(f).split() or [''])[-1]
if __name__=='__main__':
 import wave
 a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(song),'-ar','15000','-ac','1','-f','s16le','-']),'<i2')
 for k,index in enumerate([range(4),range(4,7),range(7,9)]):
  with wave.open(f'sample{k}.wav','wb') as w:
   w.setparams((1,2,12000,0,'NONE',''))
   for i in index:
    c,e=cues[i]
    for f,g in zip(c,c[1:]+[e+1]):w.writeframes(a[f*500:g*500].tobytes()+bytes(5000))
    w.writeframes(bytes(5500))

