from pathlib import Path
import subprocess as sp
import numpy as np
from scipy.signal import butter,sosfiltfilt
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
SONG=ROOT/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
TRIM='atrim=start_sample=815850:end_sample=933450,asetpts=PTS-STARTPTS'
def audio():
    buf=sp.check_output(['ffmpeg','-loglevel','error','-i',SONG,'-map','0:a:0','-af',TRIM,'-f','f32le','-'])
    return np.frombuffer(buf,'<f4').reshape(80,1470,2)
def measure():
    x=audio().mean(axis=2)
    y=sosfiltfilt(butter(4,[350,3200],fs=44100,btype='bandpass',output='sos'),x.ravel()).reshape(x.shape)
    db=10*np.log10((y*y).mean(1))
    bins=abs(np.fft.rfft(x*np.hanning(1470)))
    eq=np.array([np.linalg.norm(bins[:,a:b],axis=1) for a,b in zip([1,5,12,25,55,108],[5,12,25,55,108,330])]).T
    return db,np.sqrt(eq/eq.max(0))
