from pathlib import Path
import subprocess as sp
import numpy as np
D=Path(__file__).resolve().parent
def pcm(path,trim):
 a=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-af','aresample=44100,'+trim,'-ac','1','-f','f32le','-'])
 return np.frombuffer(a,'<f').astype(float)
x=pcm(D.parents[2]/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3','atrim=start_sample=1237740:end_sample=1803690')
y=pcm(D/'73.mp4','atrim=end_sample=565950')
assert len(x)==len(y)==565950
for a,b in ((0,210*1470),(210*1470,len(x))):
 n=2**((b-a)*2).bit_length()
 r=np.fft.irfft(np.fft.rfft(x[a:b],n)*np.fft.rfft(y[a:b],n).conj(),n)
 print('lag',np.argmax(r),'corr',np.corrcoef(x[a:b],y[a:b])[0,1])
 assert np.argmax(r)==0
for f in (842,854,862,868,882,906,916,920,926,932,940,952,956,960,974,1053,1068,1070,1076,1082,1086,1096,1112,1116,1122,1128,1136,1140,1148,1160,1162,1166):
 z=(f-842)*1470
 s=np.abs(np.fft.rfft(x[z:z+4410]*np.hanning(4410)))
 print(f,*[round(20*np.log10(np.linalg.norm(s[i:j]))) for i,j in ((25,100),(100,350),(450,1100))])
