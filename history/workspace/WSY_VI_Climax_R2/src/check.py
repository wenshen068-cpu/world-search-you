"""Technical checks for the local preview and RGB master. No editorial scoring."""
from package import *
from scipy.signal import correlate,correlation_lags
from fractions import Fraction
def call(*args):return sp.check_output(['ffmpeg','-nostdin','-v','error',*map(str,args)])
def audio(p):
 return np.frombuffer(call('-i',p,'-map','0:a:0','-ar',44100,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2)
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
def sync(x,y):
 from math import sqrt
 corr=correlate(y,x,method='fft')/sqrt(float(x@x)*float(y@y))
 i=int(np.argmax(corr));lag=int(correlation_lags(len(y),len(x))[i])
 return lag,float(corr[i])
def check():
 out=dict();track=audio(SONG)
 assert len(track)==578*1470
 if OLD.exists():
  au=audio(OLD)[(5559-5198)*1470:(6137-5198)*1470]
  out['reference_A20_SHA256']=sha(OLD)
  out['reference_A20_audio_vs_original']=[sync(track[:,c],au[:,c]) for c in [0,1]]
  print('A20',out['reference_A20_audio_vs_original'],flush=True)
  assert all(z[0]==0 for z in out['reference_A20_audio_vs_original'])
 else:out['reference_A20_SHA256']='offline, independent comparison skipped'
 for name,l,h in names:
  p=M/(name+'.mp4');v,s=probe(p)[:2]
  n=h-l+1
  assert int(v['nb_frames'])==n and int(v['width'])==1280 and int(v['height'])==720 and v['r_frame_rate']=='30/1'
  assert int(s['sample_rate'])==44100 and int(s['duration_ts'])==n*1470 and s['channels']==2
  stamps=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts','-of','json',p]))['frames']
  assert len(stamps)==n and all(int(st['pts'])*Fraction(v['time_base'])==Fraction(k,30) for k,st in enumerate(stamps))
  data=audio(p)
  assert len(data)>=1470*n
  test=[]
  for k in sorted(set([l,h-8]+[k for i,desc,x,y,fr in shots if l<=x<=y<=h for k in [x,y-8]])):
   for ch in [0,1]:
    compare=sync(track[(k-5559)*1470:(k-5559+9)*1470,ch],data[(k-l)*1470:(k-l+9)*1470,ch])
    test.append((k,ch,*compare))
  res=dict(sha256=sha(p),frames=n,samples_per_channel=int(s['duration_ts']),pts='i/30',windows=len(test),max_lag_samples=max(abs(t[2]) for t in test),min_normalized_correlation=min(t[3] for t in test))
  print(name,res,flush=True);out[p.name]=res
  assert res['max_lag_samples']==0 and res['min_normalized_correlation']>.98
 mat=M/(names[0][0]+'_RGB_PCM.mkv')
 assert np.array_equal(track[(5594-5559)*1470:(6112-5559)*1470],audio(mat))
 print('PCM exact',flush=True)
 pr=sp.Popen(['ffmpeg','-nostdin','-v','error','-threads','3','-i',str(mat),'-map','0:v','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 y=[];held=[];stats=[]
 for f in range(5594,6112):
  buf=pr.stdout.read(1280*720*3);assert len(buf)==1280*720*3
  ar=np.frombuffer(buf,'uint8').reshape(720,1280,3)
  src=cv.imdecode(np.fromfile(P/f'{f}.png',dtype=np.uint8),cv.IMREAD_COLOR)
  assert np.array_equal(ar,cv.cvtColor(src,cv.COLOR_BGR2RGB)),f
  means=cv.meanStdDev(cv.cvtColor(src,cv.COLOR_BGR2GRAY))
  assert means[1][0,0]>10
  y.append(float(means[0][0,0]))
  if 5987<=f<=6001:held.append(hashlib.sha256(buf).hexdigest())
  stats.append((f,f-5594,round(y[-1],4),round(y[-1]-y[-2],4) if f>5594 else 0,hashlib.sha256(buf).hexdigest()))
  if f%125==0:print('RGB',f,flush=True)
 assert not pr.stdout.read(1) and pr.wait()==0
 assert len(set(held))==1
 out[mat.name]=dict(sha256=sha(mat),frames_verified_against_source=518,channels_pcm_float32_exact=True,static_5987_6001=True)
 out['largest_mean_luma_changes']=[(k,dy) for k,_,_,dy,_ in sorted(stats,key=lambda t:abs(t[3]),reverse=True)[:8]]
 with (ROOT/'帧校验.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['全局帧','样片帧','平均灰度','灰度均值变化','RGB24 SHA256']);w.writerows(stats)
 for i,t,l,h,fs in shots:
  assert len(fs)==6 and len(list((D/f'{i}_F{l}-{h}').glob('*.png')))==6
  for k in fs:
   assert sha(D/f'{i}_F{l}-{h}'/f'F{k}.png')==sha(P/f'{k}.png')
 out['png_count']=len(list(D.glob('*/*.png')))
 assert out['png_count']==96
 (ROOT/'technical.json').write_text(json.dumps(out,indent=2),encoding='utf8')
 print('Technical checks OK',flush=True)
if __name__=='__main__':check()
