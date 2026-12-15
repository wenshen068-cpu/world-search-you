from scene import *
import hashlib
sha=lambda a:hashlib.sha256(a).hexdigest()
def shot(f):return next((i,s['id']) for i,s in enumerate(shots) if s['start']<=f<=s['end'])
keys=[[8273,8284,8292,8303,8309,8319],[8324,8335,8346,8356,8358,8359],[8365,8377,8393,8396,8401,8416],[8430,8443,8456,8460,8462,8481],[8482,8498,8503,8530,8553,8566],[8567,8582,8590,8598,8605,8620],[8621,8627,8636,8652,8656,8688],[8711,8725,8731,8742,8752,8765],[8766,8784,8802,8820,8838,8856]]
events={8273:'edge',8293:'approach',8303:'hold',8309:'peek',8320:'grid',8324:'look down',8331:'pet',8337:'raise',8342:'gaze',8352:'break',8354:'three shards',8356:'original star',8358:'violet',8359:'paper',8360:'collar',8365:'A11',8377:'slide',8393:'2px',8397:'glance',8405:'turn',8417:'inhale',8430:'ruff1',8443:'ruff2',8456:'jump',8460:'tail / leg',8462:'E3',8475:'roll',8482:'chase',8498:'brake',8503:'turn',8530:'stem',8546:'catch',8567:'press',8583:'drag',8606:'standoff',8621:'drop',8627:'burst',8636:'glass',8637:'selection',8653:'release',8654:'4px',8661:'hold',8669:'rule',8672:'push',8683:'hold',8688:'cancel',8695:'withdraw',8711:'title',8725:'punctuation',8731:'structure',8742:'spectrum',8752:'emboss',8760:'clock',8765:'master',8766:'copy'}
def event(f):return events[max(i for i in events if i<=f)]
def jwrite(n,v):Path(n+'.json').write_text(json.dumps(v,indent=1,ensure_ascii=False),encoding='utf8')
def jread(n):return json.loads(Path(n+'.json').read_text(encoding='utf8'))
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
  self.prev=y;self.rows.append([f,shot(f)[1],gold(a),area])
  if area>=.25:self.events.append(f)
 def done(self,name):
  with open(name+'.csv','w',newline='') as file:
   w=csv.writer(file);w.writerow(['frame','shot','gold_pct','deltaY_ge_0.10_fraction']);w.writerows(self.rows)
  data={}
  for s in shots:
   g=[(k,f) for f,n,k,a in self.rows if n==s['id']]
   data[s['id']]=[round(sum(k for k,f in g)/len(g),4),round(max(g)[0],4),max(g)[1]]
  r=dict(black=self.black,red=self.red,events=self.events,max30=max(sum(i<=k<i+30 for k in self.events) for i in range(8273,8857)),gold=data,top=sorted(self.rows,key=lambda x:-x[3])[:6])
  jwrite(name,r);print(name,r,flush=True)
def join():
 up=np.asarray(I.open('../94/keys/VIII-j/F8272.png').convert('RGB'))
 assert np.array_equal(up,np.asarray(I.open('F8272.png'))) and sha(up.tobytes())==jread('../94/source94')['8272']
 assert np.array_equal(up[520:524],np.full_like(up[520:524],[25,30,48]))
 first=np.asarray(frame(8273));assert np.array_equal(first,up)
 print('match',sha(first.tobytes()),flush=True)
 return up
def run():
 stats=Stats(join());words();hashes={}
 cmd=['ffmpeg','-v','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={8273*1470}:end_sample={8857*1470},asetpts=PTS-STARTPTS,apad=whole_len={584*1470}','-c:v','libx264','-qp','10','-force_key_frames','expr:gte(n,492)','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart','95.mp4']
 with sp.Popen(cmd,stdin=sp.PIPE) as p,open('frames.csv','w',newline='',encoding='utf-8-sig') as o:
  w=csv.writer(o);w.writerow(['F','local','shot','sample_in','sample_out_exclusive','key','lyric','word','K','event','clock','LMB','seedXY','paper_dx','tilt','P12','source_F','RGB_SHA256'])
  for f in range(8273,8857):
   i,n=shot(f)
   if f<=8765:
    b=frame(f)
    if f==8765:master=b.copy()
   else:b=master.copy()
   raw=b.tobytes();hashes[f]=sha(raw);stats.record(np.asarray(b),f)
   if f%50==0:print(f,flush=True)
   path=''
   if f in keys[i]:
    path=f'keys/{n}/F{f}.png';Path(path).parent.mkdir(parents=True,exist_ok=True);b.save(path,compress_level=2)
   if 8352<=f<=8359 or f in (8459,8461,8626,8653,8660,8669,8675,8683,8694,8710,8759,8760):
    Path('detail').mkdir(exist_ok=True);b.save('detail/F%d.png'%f)
   ix,t=show(f)
   if ix==2 and f>=8433:t=t[1:]
   if 8471<=f<=8474:t=['ruff']*3
   w.writerow([f,f-8273,n,f*1470,(f+1)*1470,path,' '.join(t),t[-1] if t else '',pose(f) if 8320<=f<=8353 else '',event(f),'' if i==1 else '12.15 '+clock(min(f,8765)),int(8567<=f<=8652 or f==8688),str(stain) if 8636<=f<=8694 else '',sway(f),angle(f) if 8417<=f<8709 else '',int(8500<=f<=8565),min(f,8765),hashes[f]])
   p.stdin.write(raw)
 assert p.returncode==0
 assert len(set(hashes[f] for f in range(8765,8857)))==1
 jwrite('source95',hashes);stats.done('pre')
if __name__=='__main__':run()
