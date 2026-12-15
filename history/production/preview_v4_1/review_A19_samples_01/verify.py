from review import *
from scipy.signal import correlate
def verify():
 out=Path('VI_VIII_samples.mp4');ab=Path('A19_compare.mp4')
 report={'base':sha(old),'master':sha(song),'clips':[]}
 A=md5(old)
 N=md5(out)
 assert len(A)==8857 and len(N)==921
 master=pcm(song)
 c=0
 for i,(id,title,a,b,p) in enumerate(parts):
  n=b-a+1
  ref=md5(f'ref{i}.mp4')
  assert ref==A[a:b+1],(id,len(ref))
  source=V/p
  assert md5(source)==N[c:c+n],(id,'new')
  if id=='VIII-h': assert len(set(N[c+n-14:c+n]))==1
  report['clips'].append(dict(name=id,title=title,start_frame=c,frames=n,source_frame=a,end_frame=b,path=p,sha256=sha(source)))
  c+=n
 for file in (out,ab):
  stamps=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','json',file]))['packets']
  assert sorted(int(t['pts']) for t in stamps)==list(range(0,c*512,512))
  snd=pcm(file)
  with open('mix.f32','rb') as f:target=np.fromfile(f,'<f4').reshape(-1,2)
  dur=len(target)
  assert dur==921*1470
  offset=[]
  for r in report['clips']:
   x=r['start_frame']*1470;y=x+r['frames']*1470
   for k in range(2):
    i=max(x,(x+y)//2-22050)
    j=min(y,i+44100)
    lag=int(np.argmax(correlate(snd[i:j,k],master[r['source_frame']*1470+i-x:r['source_frame']*1470+j-x,k],method='fft'))-(j-i-1))
    offset.append(lag)
  print(file,offset)
  assert not any(offset)
  report[file.stem]=dict(sha256=sha(file),frames=c,audio_offset_samples=offset,seconds=c/30)
 Path('verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
 print('passed')
if __name__=='__main__':verify()
