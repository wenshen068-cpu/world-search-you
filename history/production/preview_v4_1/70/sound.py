from pathlib import Path
import subprocess as sp
import numpy as np
from scipy.signal import butter,sosfiltfilt
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
SONG=ROOT/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
TRIM='atrim=start_sample=633570:end_sample=815850,asetpts=PTS-STARTPTS'
def audio():
    buf=sp.check_output(['ffmpeg','-loglevel','error','-i',SONG,'-map','0:a:0','-af',TRIM,'-f','f32le','-'])
    return np.frombuffer(buf,'<f4').reshape(124,1470,2)
def measure():
    x=audio().mean(axis=2)
    y=sosfiltfilt(butter(4,[350,3200],fs=44100,btype='bandpass',output='sos'),x.ravel()).reshape(x.shape)
    db=10*np.log10((y*y).mean(1))
    bins=abs(np.fft.rfft(x*np.hanning(1470)))
    eq=np.array([np.linalg.norm(bins[:,a:b],axis=1) for a,b in zip([1,5,12,25,55,108],[5,12,25,55,108,330])]).T
    return db,np.sqrt(eq/eq.max(0))
if __name__=='__main__':
    db,_=measure()
    for a,b in [(431,437),(438,474),(480,486),(492,534),(540,554)]:
        v=db[a-431:b-430]
        print(a,b,'peak',a+v.argmax(),v.max(),'mean dB',v.mean())
    print([(431+i,round(v,1)) for i,v in enumerate(db) if i%3==1])
