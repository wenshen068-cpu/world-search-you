from wbase import *
import time,importlib,ctypes,hashlib,concurrent.futures
from fractions import Fraction
def local_av():
 path=OLD/'work/avpkg'
 if os.name=='nt':
  p=ctypes.create_unicode_buffer(1024)
  if ctypes.windll.kernel32.GetShortPathNameW(str(path),p,1024):path=p.value
 sys.path.insert(0,str(path))
 import av
 return av
av=local_av()
sys.path[:0]=[str(ROOT/x) for x in ['act4','act5','act67']]
N=8857;BYTES=1382400
OUT=ROOT/'media/WSY_W1W7_R4_I-IX.mp4'
TEMP=ROOT/'work'
def bake(mod):
 if mod=='key':
  p=TEMP/'key_4693_4848.yuv'
  with p.open('wb') as stream:
   for dat in decode(49,204,KEY,False):stream.write(dat)
  assert p.stat().st_size==156*BYTES
  return
 eff=importlib.import_module(mod)
 for a,b in eff.RANGES:
  t=time.time()
  name=TEMP/f'{mod}_{a}_{b}.yuv'
  pipe=sp.Popen(ff(['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',30,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd','-threads',1,'-pix_fmt','yuv420p','-f','rawvideo',name]),stdin=sp.PIPE)
  masks=[]
  try:
   for f,img in enumerate(decode(a,b),a):
    take=img.copy()
    result=eff.apply(f,take)
    if result is None:result=take
    assert result.dtype==np.uint8 and result.shape==(H,W,3)
    mask=cv.cvtColor(cv.absdiff(result,img),cv.COLOR_RGB2GRAY)
    masks.append(np.packbits(cv.dilate(mask,np.ones((3,3),'uint8'))>0))
    pipe.stdin.write(np.ascontiguousarray(result))
  finally:pipe.stdin.close()
  assert pipe.wait()==0 and name.stat().st_size==BYTES*(b-a+1)
  with name.open('r+b') as s:
   for i,raw in enumerate(decode(a,b,BASE,False)):
    if mod=='effect67' and a<6200:continue
    mask=np.unpackbits(masks[i]).reshape((H,W))
    m2=cv.resize(mask.astype(np.float32),(W//2,H//2),interpolation=cv.INTER_AREA)>0
    m=np.concatenate((mask.ravel(),m2.ravel(),m2.ravel()))
    s.seek(i*BYTES);enc=np.frombuffer(s.read(BYTES),dtype='uint8')
    buf=np.where(m,enc,np.frombuffer(raw,dtype='uint8'))
    s.seek(i*BYTES);s.write(buf)
  print(name.stem,'sec',round(time.time()-t,1),flush=True)
def keyframes():
 with av.open(str(BASE)) as c:
  k=[p.pts//1470 for p in c.demux(video=0) if p.size and p.is_keyframe]
 k.append(N);return k
def blocks():
 k=keyframes();ranges=[];files={}
 for p in sorted(TEMP.glob('*_*_*.yuv')):
  _,a,b=p.stem.rsplit('_',2);a=int(a);b=int(b)
  assert p.stat().st_size==(b-a+1)*BYTES,p
  for j in range(a,b+1):
   assert j not in files,(j,files.get(j),p)
   files[j]=(p,j-a)
 for a,b in zip(k,k[1:]):
  if not any(j in files for j in range(a,b)):continue
  if ranges and ranges[-1][1]==a:ranges[-1][1]=b
  else:ranges.append([a,b])
 return k,files,ranges
def groupfile(a,b):return TEMP/f'g{a:04}_{b:04}.mp4'
def patch(a,b,k,files):
 out=groupfile(a,b)
 sources={files[j][0] for j in range(a,b) if j in files}
 if out.exists() and out.stat().st_mtime>max(p.stat().st_mtime for p in sources):
  try:
   with av.open(str(out)) as c:
    if c.streams.video[0].frames==b-a:return
  except Exception:pass
 t=time.time()
 cuts=','.join(f'{(n-a)/30:.8f}' for n in k if a<=n<b)
 cmd=ff(['-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r',30,'-i','-','-an','-c:v','libx264','-preset','veryfast','-qp','10','-threads',4,'-force_key_frames',cuts,'-x264-params','keyint=90:min-keyint=1:scenecut=0:aq-mode=0:mbtree=0','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale',44100,'-movie_timescale',44100,out])
 d={s:s.open('rb') for s in sources};proc=sp.Popen(cmd,stdin=sp.PIPE)
 try:
  for f,orig in enumerate(decode(a,b-1,BASE,False),a):
   if f in files:
    path,idx=files[f];d[path].seek(idx*BYTES);raw=d[path].read(BYTES)
   else:raw=orig
   assert len(raw)==BYTES
   proc.stdin.write(raw)
 finally:
  for fp in d.values():fp.close()
  proc.stdin.close()
 assert not proc.wait()
 print('group',a,b,round(time.time()-t,1),flush=True)
def packets(file,extradata):
 with av.open(str(file)) as c:
  st=c.streams.video[0]
  assert st.time_base==Fraction(1,44100)
  assert st.codec_context.extradata==extradata,(str(file),st.codec_context.extradata.hex(),extradata.hex())
  for pkt in c.demux(st):
   if pkt.size:yield pkt
def assemble(final=True):
 k,files,groups=blocks()
 print('total',len(files),'GOPs',groups,flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
  list(ex.map(lambda pair:patch(*pair,k,files),groups))
 with av.open(str(BASE)) as src:
  v=src.streams.video[0];extra=v.codec_context.extradata
  for a,b in groups:
   parts=list(packets(groupfile(a,b),extra))
   assert len(parts)==b-a and parts[0].is_keyframe
   assert sorted(pkt.pts for pkt in parts)==[i*1470 for i in range(b-a)]
   assert all(p.dts==(i-2)*1470 for i,p in enumerate(parts))
   del parts
  if not final:return
  video=TEMP/'assembled.mp4'
  with av.open(str(video),mode='w',options={'video_track_timescale':'44100','movie_timescale':'44100'}) as sink:
   stream=sink.add_stream_from_template(v)
   changes={a:b for a,b in groups}
   end=0
   for idx,pkt in enumerate(src.demux(v)):
    if not pkt.size:continue
    assert pkt.dts==(idx-2)*1470
    if idx in changes:
     assert pkt.is_keyframe
     start=idx;end=changes[start]
     gen=packets(groupfile(start,end),extra)
    if idx<end:
     assert start<=pkt.pts//1470<end
     pkt=next(gen);pkt.dts+=start*1470;pkt.pts+=start*1470
    pkt.stream=stream;sink.mux(pkt)
 sp.run(ff(['-i',video,'-i',BASE,'-map','0:v','-map','1:a:0','-c','copy','-metadata','title=world. search (you); | W1-W7 R4','-video_track_timescale',44100,'-movie_timescale',44100,'-movflags','+faststart',OUT]),check=True)
 with av.open(str(OUT)) as out, av.open(str(BASE)) as base:
  def ah(c):
   h=hashlib.sha256()
   for p in c.demux(audio=0):
    if p.size:h.update(bytes(p))
   return h.hexdigest()
  audio=ah(out);assert audio==ah(base)
 with av.open(str(OUT)) as out, av.open(str(BASE)) as base:
  v=out.streams.video[0];assert v.frames==N and v.time_base==Fraction(1,44100)
  same=0;pts=[];touched=set(j for a,b in groups for j in range(a,b))
  for i,(orig,new) in enumerate(zip(base.demux(video=0),out.demux(video=0))):
   if not orig.size:continue
   assert new.dts==(i-2)*1470
   pts.append(new.pts)
   if i not in touched:
    assert bytes(orig)==bytes(new) and orig.pts==new.pts
    same+=1
  assert sorted(pts)==list(range(0,N*1470,1470))
  results={'frames':len(pts),'music_aac_sha256':audio,'passthrough_frames':same,'affected_gops_end_exclusive':groups,'target_frames':len(files),'layers':[p.stem for p in sorted(TEMP.glob('*_*_*.yuv'))]}
  (ROOT/'qa/manifest.json').write_text(json.dumps(results,indent=2))
  print(results,flush=True)
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg in ['patch','final']:assemble(arg=='final')
  else:bake(arg)



