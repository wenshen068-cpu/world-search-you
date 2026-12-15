from scene import *
def shot(f):return next((i,s['id']) for i,s in enumerate(shots) if s['start']<=f<=s['end'])
v=np.arange(256,dtype='f')/255;v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
luts=[v*w for w in (.2126,.7152,.0722)]
def luma(a):return sum(cv.LUT(c,l) for c,l in zip(cv.split(a),luts))
def gold(a):
 hsv=cv.cvtColor(a,cv.COLOR_RGB2HSV)
 return cv.countNonZero(cv.inRange(hsv,(16,112,147),(32,255,255)))*100/(720*1280)
class Stats:
 def __init__(self,up):
  self.prev=luma(up);self.rows=[];self.events=[];self.red=self.black=0
 def record(self,a,f):
  self.red+=cv.countNonZero(cv.inRange(a,(225,68,92),(225,68,92)))
  self.black+=cv.countNonZero(cv.inRange(a,(0,0,0),(0,0,0)))
  y=luma(a);area=cv.countNonZero(cv.compare(cv.absdiff(y,self.prev),.10,cv.CMP_GE))/y.size
  self.prev=y;self.rows.append([f,shot(f)[1],gold(a),area,cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255)))*100/y.size])
  if 7766<=f<=7779:
   a=a[112:592,430:850]
   if f==7766:self.hold=a.copy();self.peak=0;self.diff=0
   da=cv.absdiff(self.hold,a);self.peak=max(self.peak,int(da.max()));self.diff=max(self.diff,float(da.mean()))
  if area>=.25:self.events.append(f)
 def done(self,name):
  with open(name+'.csv','w',newline='') as file:
   w=csv.writer(file);w.writerow(['frame','shot','gold_pct','deltaY_ge_0.10_fraction','wide_pct']);w.writerows(self.rows)
  data={}
  for s in shots:
   g=[(k,f) for f,n,k,a,wide in self.rows if n==s['id']]
   data[s['id']]=[round(sum(k for k,f in g)/len(g),4),round(max(g)[0],4),max(g)[1]]
  r=dict(hold_peak=self.peak,hold_mean_max=self.diff,black=self.black,red=self.red,events=self.events,max30=max(sum(i<=k<i+30 for k in self.events) for i in range(7013,8273)),gold=data,top=sorted(self.rows,key=lambda x:-x[3])[:10])
  Path(name+'.json').write_text(json.dumps(r,indent=2));print(name,r,flush=True)
  return r
out='96.mp4'
def run():
 loglyrics()
 import hashlib
 delta={};baseline=json.loads(Path('../94/source94.json').read_text())

 prev=np.asarray(I.open('../91/keys/VII-d/F7012.png').convert('RGB'))
 stats=Stats(prev)
 cmd=['ffmpeg','-v','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i','../94/94.mp4','-map','0:v','-map','1:a','-c:v','libx264','-qp','10','-force_key_frames','expr:between(n,753,818)','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','copy','-movflags','+faststart',out]
 with sp.Popen(cmd,stdin=sp.PIPE) as p,open('frames.csv','w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['F','local','shot','sample_in','sample_out_exclusive','key','lyric','word','K','event'])
  for f in range(7013,8273):
   i,n=shot(f);b=frame(f);a=np.asarray(b);stats.record(a,f)
   if not 7627<=f<=7779:assert hashlib.sha256(a.tobytes()).hexdigest()==baseline[str(f)], f
   delta[f]=hashlib.sha256(a.tobytes()).hexdigest()
   if f%40==0:print(f,flush=True)
   path=''
   if f in keys[i]:
    path=f'keys/{n}/F{f}.png';Path(path).parent.mkdir(parents=True,exist_ok=True);b.save(path,compress_level=6 if f==8272 else 2)
   j=lineat(f);ly=shown(f)
   k=pose(f) if 7780<=f<=7831 else ""
   w.writerow([f,f-7013,n,f*1470,(f+1)*1470,path,ly,word(f),k,event(f)])
   p.stdin.write(b.tobytes())
 assert p.returncode==0
 Path('source96.json').write_text(json.dumps(delta,indent=1))
 stats.done('pre')
def verify():
 import hashlib
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))
 v,a=meta['streams']
 assert (v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['width'],v['height'],v['codec_name'],v['pix_fmt'])==('1260','30/1','1/15360',1280,720,'h264','yuv420p')
 assert a['time_base']=='1/44100' and a['duration_ts']==1260*1470 and a['codec_name']=='aac' and a['channels']==2
 assert v['start_pts']==a['start_pts']==0
 raw=Path(out).read_bytes();k=raw.index(b'mvhd');assert int.from_bytes(raw[k+16:k+20],'big')==44100
 meta['sha256']=hashlib.sha256(raw).hexdigest()
 Path('probe.json').write_text(json.dumps(meta,indent=2))
 rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
 assert len(rows)==1260 and len(list(Path('keys').glob('*/*.png')))==66
 for f,row in enumerate(rows,7013):
  assert [int(row[t]) for t in ['F','local','sample_in','sample_out_exclusive']]==[f,f-7013,f*1470,(f+1)*1470]
  i,n=shot(f);assert bool(row['key'])==(f in keys[i])
  if row['key']:
   with I.open(row['key']) as z:
    assert z.size==(1280,720) and z.mode=='RGB';z.verify()
 prev=np.asarray(I.open('decoded91.png').convert('RGB'))
 stats=Stats(prev)
 with sp.Popen(['ffmpeg','-v','error','-threads','2','-filter_threads','1','-i',out,'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
  for f in range(7013,8273):stats.record(np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3),f)
  assert not p.stdout.read()
 assert p.returncode==0
 stats.done('post')
 print('AAC',a['duration_ts'],a['bit_rate'],meta['sha256'])
 for name in ['pre','post']:
  r=json.loads(Path(name+'.json').read_text());assert not (r['red'] or r['black']) and r['max30']<=1 and max(g[1] for n,g in r['gold'].items() if n!='VIII-P1')<=2.0
if __name__=='__main__':
 if '--verify' not in sys.argv:run()
 verify()





