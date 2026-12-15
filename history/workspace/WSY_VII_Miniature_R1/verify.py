from build import *
from PIL import ImageDraw
def full_audio(src):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(src),'-map','0:a:0','-ac','2','-ar','44100','-f','f32le','-']),np.float32).reshape(-1,2)
def stats(a):return [round(float(v),4) for v in (min(a),max(a))]
def compare():
 hashes={int(r['frame']):r['sha256'] for r in csv.DictReader(open('RGB.csv'))}
 assert len(hashes)==979
 for start,src,offset,count in [(6094,vi_src,773,127),(7013,viii,7013,60)]:
  for f,z in enumerate(decode(src,offset,count),start):assert hashes[f]==digest(z)
  print('source',start,count,flush=True)
 assert hashes[6220]==hashes[6221] and hashes[6634]==hashes[6635]
 memsrc=iter(decode(memory,0,135))
 with open('protect.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['F','n_changed','outside_permitted','clock_changed','same_RGB'])
  for f,z in enumerate(decode(master,0,979),6094):
   assert hashes[f]==digest(z),f
   if 6500<=f<=6634:
    ref=next(memsrc)
    delta=(z!=ref).any(2);n=int(delta.sum());clock=int(delta[610:700,488:790].sum())
    if f<=6545:delta[658:703,37:461]=False
    if f<=6514:
     t=q(f,6500,6523);cx=round(55+330*t);r=round(10+1580*t)
     m=I.new('L',(1280,720));d=ImageDraw.Draw(m);d.ellipse((cx-r,350-r,cx+r,350+r),255)
     if f>=6504:d.rectangle((0,45,1279,98),255)
     delta &= np.asarray(m)>0
    w.writerow([f,n,int(delta.sum()),clock if f>=6511 else '',int(n==0)])
    assert not delta.any() and (f<6511 or not clock),f
 assert next(memsrc,None)==None
 print('protected',flush=True)
def audit():
 song=full_audio(S91/'song.mp3')
 report={}
 for ix,(name,lo,hi) in enumerate(targets):
  src=name+'.mp4';n=hi-lo+1
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))['streams']
  v,aud=info;assert int(v['nb_frames'])==n and v['r_frame_rate']=='30/1'
  assert (v['width'],v['height'],v['pix_fmt'],v['codec_name'])==(1280,720,'yuv420p','h264')
  assert aud['channels']==2 and aud['sample_rate']=='44100' and aud['codec_name']=='aac'
  assert int(aud['duration_ts'])==1470*n,(src,aud['duration_ts'])
  y=full_audio(src);ref=song[lo*1470:(hi+1)*1470]
  assert len(y)>=len(ref)
  corr=[round(float(np.corrcoef(y[:len(ref),ch],ref[:,ch])[0,1]),6) for ch in (0,1)]
  assert min(corr)>.97
  means=[];diff=[];bright=[];std=[];edges={};last=None;count=0
  ff=sp.Popen(['ffmpeg','-v','error','-xerror','-threads','4','-i',src,'-map','0:v:0','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
  with open(name+'.csv','w',newline='') as fp:
   w=csv.writer(fp);w.writerow(['F','mean','std','bright_fraction','mad'])
   while True:
    data=ff.stdout.read(2764800)
    if not data:break
    z=np.frombuffer(data,np.uint8).reshape(720,1280,3);f=count+lo
    sm=cv.cvtColor(cv.resize(z,(320,180),interpolation=cv.INTER_AREA),cv.COLOR_RGB2GRAY)
    means.append(sm.mean());std.append(sm.std());bright.append((sm>249).mean())
    dif=0 if last is None else cv.absdiff(last,sm).mean();diff.append((float(dif),f));last=sm
    if f in (lo,hi):
     orig=np.array(I.open(str(f)+'.png')) if Path(str(f)+'.png').exists() else list(decode(master,f-6094,1))[0]
     edges[f]=round(float(cv.absdiff(z,orig).mean()),3)
    w.writerow([f,means[-1],std[-1],bright[-1],dif]);count+=1
  assert ff.wait()==0 and count==n and max(edges.values())<10
  report[src]=dict(count=count,seconds=n/30,audio_start=aud['start_time'],samples=int(aud['duration_ts']),padding=len(y)-len(ref),corr=corr,luma=stats(means),std=stats(std),peak_white=max(bright),edges=edges,jumps=sorted(diff,reverse=True)[:12],sha256=digest(Path(src).read_bytes()))
  print(name,report[src],flush=True)
 Path('audit.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':
 if 'video' not in sys.argv:compare()
 if 'protect' not in sys.argv:audit()
