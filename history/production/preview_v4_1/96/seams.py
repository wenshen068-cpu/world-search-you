from technical import *
from scipy.signal import correlate,correlation_lags
def decode(path,opt,kind):
 return sp.check_output(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i',path]+opt+['-f',kind,'-'])
def image_at(path,secs):
 raw=decode(path,['-ss',str(secs),'-frames:v','1','-pix_fmt','rgb24'],'rawvideo')
 return np.frombuffer(raw,'uint8').reshape(720,1280,3)
def pcm(p):
 return np.frombuffer(decode(p,['-map','0:a','-ar','44100','-ac','2'],'f32le'),'<f4').reshape(-1,2)
def delta(a,b):
 d=np.abs(a.astype('f')-b);return [float(d.mean()),float(np.mean(d.max(2)>10))]
paths=['../91/91.mp4','96.mp4','../95/95.mp4']
sources=[('../91/keys/VII-d/F7012.png','keys/VIII-a/F7013.png'),('keys/VIII-j/F8272.png','../95/keys/IX-1a/F8273.png')]
master=pcm(str(song));results=[]
for j,(start,cut) in enumerate([(6221,7013),(7013,8273)]):
 a,b=paths[j:j+2]
 n=cut-start
 e=image_at(a,(n-1.25)/30);s=image_at(b,0)
 z=delta(e,s)
 p,q=[np.asarray(I.open(x)) for x in sources[j]]
 src=delta(p,q)
 assert src[0]<.1 and z[0]<3
 u=pcm(a)[:n*1470];v=pcm(b);h=1470*15
 mix=np.vstack([u[-h:],v[:h]]);ref=master[cut*1470-h:cut*1470+h]
 stats=[]
 for i in (0,1):
  y,x=mix[:,i].astype(float),ref[:,i].astype(float)
  c=correlate(y,x,method='fft')/np.linalg.norm(y)/np.linalg.norm(x)
  lag=int(correlation_lags(len(y),len(x))[c.argmax()])
  stats.append([lag,float(c.max())]);assert lag==0 and c.max()>.98
 results.append(dict(F=cut,src_MAE_frac_gt10=src,decoded_MAE_frac_gt10=z,table_diff=int(np.any(p[520:626]!=q[520:626],2).sum()) if j else None,sample=cut*1470,channel_lag_and_corr=stats))
print(results);Path('seams.json').write_text(json.dumps(results,indent=2))
