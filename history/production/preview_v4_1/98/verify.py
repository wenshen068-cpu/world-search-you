from render import *
from scipy.signal import correlate
def pcm(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-threads','1','-filter_threads','1','-i',str(p),'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
def report(rows):
 ev=[int(r['F']) for r in rows if float(r['dY_fraction'])>=.25]
 return dict(black=sum(int(r['black']) for r in rows),red=sum(int(r['red']) for r in rows),
  gold_peak=max((float(r['gold_pct']),int(r['F'])) for r in rows),peak_delta_area=max((float(r['dY_fraction']),int(r['F'])) for r in rows),
  events=ev,max30=max([sum(i<=t<i+30 for t in ev) for i in ev] or [0]),
  still14_unique=len(set(r['RGB_sha256'] for r in rows if 7766<=int(r['F'])<=7779)),
  distinct=len(set(r['RGB_sha256'] for r in rows)))
def sync(a,e,name,ref):
 x=ref[a*1470:(e+1)*1470].astype('float64');y=pcm(name)[:len(x)].astype('float64')
 assert y.shape==x.shape
 ans={}
 for i in range(2):
  for k,s in [('first10',slice(0,14700)),('full',slice(None)),('last10',slice(-14700,None))]:
   u=x[s,i];v=y[s,i];c=correlate(v,u,'full',method='fft')/(np.linalg.norm(u)*np.linalg.norm(v))
   ans[k+'_'+str(i)]=[int(c.argmax())-len(v)+1,float(c.max())]
 return ans
def verify(tag,ref,frames,decoded):
 name=tag+'.mp4';a,e=ranges[tag];count=e-a+1
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',name]))
 v,aud=meta['streams']
 assert (v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['width'],v['height'],v['codec_name'],v['pix_fmt'])==(str(count),'30/1','1/15360',1280,720,'h264','yuv420p')
 assert aud['time_base']=='1/44100' and aud['duration_ts']==count*1470 and aud['codec_name']=='aac' and aud['channels']==2
 assert v['start_pts']==aud['start_pts']==0 and v['duration_ts']==512*count
 raw=Path(name).read_bytes();k=raw.index(b'mvhd');assert int.from_bytes(raw[k+16:k+20],'big')==44100
 rows=list(csv.DictReader(open(tag+'.csv',encoding='utf-8-sig')))
 assert len(rows)==count and len(list(Path('keys/VIII-'+tag).glob('*.png')))==6
 post=[];prev=None
 with sp.Popen(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i',name,'-map','0:v','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE) as p:
  for n,r in enumerate(rows,a):
   assert [int(r[t]) for t in ['F','local','sample_in','sample_out_exclusive']]==[n,n-a,n*1470,(n+1)*1470]
   assert bool(r['key'])==(n in picks[tag])
   if r['key']:assert digest(I.open(r['key']).convert('RGB').tobytes())==r['RGB_sha256']
   if n in details:assert digest(I.open(str(n)+'.png').convert('RGB').tobytes())==r['RGB_sha256']
   buf=p.stdout.read(1280*720*3);arr=np.frombuffer(buf,'uint8').reshape(720,1280,3)
   prev,m=metric(arr,prev)
   post.append(dict(zip(['F','shot','RGB_sha256','gold_pct','dY_fraction','black','red'],[n,tag,digest(buf),*m])))
  assert not p.stdout.read()
 assert p.returncode==0
 frames.extend(rows);decoded.extend(post)
 info=dict(sha256=digest(raw),frames=count,samples=aud['duration_ts'],mvhd=44100,sync=sync(a,e,name,ref),pre=report(rows),post=report(post))
 if tag=='j':
  info['paper_proxy_min']=min((float(r['paper_proxy_pct']),int(r['F'])) for r in rows)
  info['end_match96']=digest(I.open('../96/keys/VIII-j/F8272.png').convert('RGB').tobytes())==rows[-1]['RGB_sha256']
 print(tag,info,flush=True)
 return info,meta
def write_table(fn,rows):
 with open(fn,'w',encoding='utf-8-sig',newline='') as o:
  w=csv.DictWriter(o,list(rows[0]));w.writeheader();w.writerows(rows)
def lyric():
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as o:
  w=csv.writer(o);w.writerow(['段','LRC','原句','词','96估唱入F','96下词前或估收F','本样画内首F','本样画内末F','载体'])
  for r in list(csv.reader(open('../96/lyrics.csv',encoding='utf-8-sig')))[1:]:
   tag=r[0][5];u=int(r[4])
   if tag not in 'dfgh' or u>7779:continue
   w.writerow(['h' if tag=='g' else tag,*r[1:6],7727 if tag=='g' else u,dict(d=7420,f=7626,g=7727,h=7764)[tag],dict(d='W4字框',f='表头',g='上句续留',h='表头 F7763–65退')[tag]])
if __name__=='__main__':
 ref=pcm(song);frames=[];decoded=[];notes={};probes={}
 for tag in funcs:notes[tag],probes[tag]=verify(tag,ref,frames,decoded)
 write_table('frames.csv',frames);write_table('decoded.csv',decoded);lyric()
 for name,obj in [('technical',notes),('probe',probes)]:Path(name+'.json').write_text(json.dumps(obj,indent=2))
 assert len(frames)==len(decoded)==618
 assert notes['j']['end_match96'] and notes['j']['paper_proxy_min'][0]>=60
 for tag,res in notes.items():
  assert all(lag==0 and cor>.98 for lag,cor in res['sync'].values())
  for part in ['pre','post']:
   m=res[part];assert m['gold_peak'][0]<=2 and m['black']==m['red']==0 and m['max30']<=1,(tag,part,m)
   if tag=='h':assert m['still14_unique']==1
 print('verified')
