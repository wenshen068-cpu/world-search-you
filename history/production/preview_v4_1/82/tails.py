"""Reproducible mixed-track tail measurements. No isolated vocal is available."""
import subprocess as sp, numpy as np,csv
a=np.frombuffer(sp.check_output("ffmpeg -v error -i song.mp3 -ar 44100 -f f32le -"),'<f4').reshape(-1,2)
with open('tails.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['word','frame','mid_240_2100_relative_dB','mid_4800_11700_relative_dB','mid_minus_side_high_relative_dB'])
 for name,start in zip('flower ever occasionally me human hands unruly me searching'.split(),[3386,3489,3593,3697,3799,3900,4004,4108,4148]):
  for f in range(start,start+17):
   z=a[f*1470:(f+1)*1470]
   m,s=[abs(np.fft.rfft(q*np.hanning(1470))) for q in (z.mean(1),np.diff(z,axis=1).ravel()/2)]
   w.writerow([name,f,*[round(10*np.log10(np.mean(v**2)+1e-12),2) for v in (m[8:70],m[160:390],np.maximum(m-1.3*s,0)[160:390])]])
