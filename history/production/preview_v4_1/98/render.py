from stage import *
from garden import d
from meridian import f
from curl import h
from atmosphere import j
cv.setNumThreads(1)
funcs=dict(d=d,f=f,h=h,j=j)
picks=dict(d=[7318,7341,7350,7384,7412,7420],f=[7530,7559,7592,7601,7611,7626],h=[7727,7732,7734,7745,7759,7779],j=[7948,7960,8040,8090,8255,8272])
details=[7339,7350,7354,7412,7530,7601,7611,7614,7626,7727,7736,7741,7759,7779,7998,8090,8255]
exec(Path('metric.txt').read_text(encoding='utf-8-sig'))
def metric(arr,prev):
 y=luma(arr)
 a=cv.countNonZero(cv.compare(cv.absdiff(y,prev),.10,cv.CMP_GE))/y.size if prev is not None else 0.
 return y,[gold(arr),a,*[cv.countNonZero(cv.inRange(arr,c,c)) for c in [(0,0,0),(225,68,92)]]]
def digest(b):return hashlib.sha256(b).hexdigest()
def render(tag):
 a,e=ranges[tag]
 assert digest(song.read_bytes())=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
 folder=Path('keys/VIII-'+tag);folder.mkdir(exist_ok=True,parents=True)
 cmd=['ffmpeg','-v','error','-filter_threads','1','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={a*1470}:end_sample={(e+1)*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-qp','10','-threads','2','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-b:a','320k','-movflags','+faststart']
 if tag in 'hj':cmd+=['-force_key_frames','expr:gte(n,'+('38' if tag=='h' else '355')+')']
 with sp.Popen(cmd+[tag+'.mp4'],stdin=sp.PIPE) as p,open(tag+'.csv','w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file);w.writerow(['F','local','shot','sample_in','sample_out_exclusive','key','lyric','word','RGB_sha256','gold_pct','dY_fraction','black','red','paper_proxy_pct'])
  prev=None
  for n in range(a,e+1):
   if (n-a)%40==0:print(tag,n,flush=True)
   b=fx.clean(funcs[tag](n));arr=np.asarray(b);raw=b.tobytes()
   key=''
   if n in picks[tag]:
    key=(folder/f'F{n}.png').as_posix();b.save(key,compress_level=2)
   if n in details:b.save(str(n)+'.png',compress_level=2)
   prev,m=metric(arr,prev)
   blank=100*cv.countNonZero(cv.inRange(cv.absdiff(arr,np.asarray(field(n,True))),(0,0,0),(45,45,45)))/prev.size if tag=='j' else ''
   u=min(n,7419) if tag=='d' else n
   w.writerow([n,n-a,'VIII-'+tag,n*1470,(n+1)*1470,key,shown(u),word(u),digest(raw),*m,blank])
   p.stdin.write(raw)
 assert p.returncode==0
 print(tag,'complete',flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:] or funcs:render(tag)
