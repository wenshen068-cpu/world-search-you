import sys
sys.dont_write_bytecode=True
from sound import D,sp,np,audio
from scipy.signal import correlate
import cv2,json,hashlib
from PIL import Image
mp=D/'70.mp4'
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',mp]))['streams']
v,a=streams
buf=mp.read_bytes()
i=buf.index(b'mvhd')
scale=int.from_bytes(buf[i+16:i+20],'big')
assert scale==44100
assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['duration_ts'])==(1280,720,'h264','yuv420p','124','30/1','1/15360',63488)
assert (a['codec_name'],a['sample_rate'],a['duration_ts'],a['channels'])==('aac','44100',182280,2)
assert v['start_pts']==a['start_pts']==0
pcm=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',mp,'-map','0:a','-f','f32le','-']),'<f4').reshape(-1,2)[:182280].mean(1)
ref=audio().reshape(-1,2).mean(1)
lag=int(correlate(pcm,ref).argmax()-len(ref)+1)
assert lag==0
src=sorted((D/'source').glob('*.png'))
keys=sorted((D/'keys/I-2a').iterdir())
assert len(keys)==6 and all(sha(f)==sha(D/'source'/f.name) for f in keys)
assert [p.name for p in src]==[f'F{f:04}.png' for f in range(431,555)]
def decoded():
    proc=sp.Popen(['ffmpeg','-loglevel','error','-i',mp,'-map','0:v','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
    for _ in src:yield np.frombuffer(proc.stdout.read(720*1280*3),'uint8').reshape(720,1280,3)
    assert not proc.stdout.read() and proc.wait()==0
u=np.arange(256,dtype='f')/255
lut=np.where(u<=.04045,u/12.92,((u+.055)/1.055)**2.4)
def scan(frames):
    black=red=0
    gold=[];changes=[];locks=set()
    last=None
    for f,im in enumerate(frames,431):
        assert im.shape==(720,1280,3)
        black+=cv2.countNonZero(cv2.inRange(im,(0,0,0),(0,0,0)))
        red+=cv2.countNonZero(cv2.inRange(im,(225,68,92),(225,68,92)))
        gold.append(cv2.countNonZero(cv2.inRange(cv2.cvtColor(im,cv2.COLOR_RGB2HSV),(10,65,115),(35,255,255)))/9216)
        lum=cv2.transform(cv2.LUT(im,lut),np.array([[.2126,.7152,.0722]],'f'))
        if last is not None:changes.append(float((abs(lum-last)>=.1).mean()*100))
        last=lum
        if f>=540:locks.add(hashlib.sha256(im[385:433,59:759].tobytes()+im[331:393,835:1228].tobytes()).hexdigest())
    return dict(black=black,red=red,gold_mean_pct=np.mean(gold),gold_peak_pct=max(gold),max_change_pct=max(changes),change_at=432+int(np.argmax(changes)),events_in_30=int(max(np.convolve(np.array(changes)>=25,np.ones(30),'valid'))),lock_variants=len(locks))
res=dict(sha256=sha(mp),movie_timescale=scale,video={k:v[k] for k in ('width','height','codec_name','pix_fmt','nb_frames','avg_frame_rate','time_base','duration_ts')},audio_samples=a['duration_ts'],aac_bps=a['bit_rate'],lag_samples=lag,correlation=np.corrcoef(ref,pcm)[0,1],keys=[p.name for p in keys],source=scan(np.asarray(Image.open(p)) for p in src),encoded=scan(decoded()))
print(res)
(D/'technical.json').write_text(json.dumps(res,indent=2))
assert res['source']['lock_variants']==1
for stats in (res['source'],res['encoded']):
    assert stats['black']==stats['red']==0 and stats['gold_mean_pct']<=1.5 and stats['events_in_30']<=1
base=D.parent/'69'
assert (D/'frames.csv').read_bytes()==(base/'frames.csv').read_bytes()
changed=[i for i,file in enumerate(src,431) if sha(file)!=sha(base/'source'/file.name)]
assert changed==list(range(431,438)),changed
for file in src[5:7]:
    with Image.open(file) as new,Image.open(base/'source'/file.name) as old:
        edge=(43,208,255,252)
        assert np.abs(np.asarray(new.crop(edge),int)-np.asarray(old.crop(edge),int)).max()<20
        for box in [(34,80,790,200),(775,80,1230,610),(35,510,790,610)]:
            assert new.crop(box).tobytes()==old.crop(box).tobytes(),(file,box)
def aac(file):
    return sp.check_output(['ffmpeg','-loglevel','error','-i',file,'-map','0:a','-c','copy','-f','adts','-'])
assert aac(mp)==aac(base/'69.mp4')
res.update(changed_png=changed,identical_tail_png=117,identical_aac=True,identical_csv=True,compare_leading_edge_and_right_window=[436,437])
(D/'technical.json').write_text(json.dumps(res,indent=2))
print('Baseline checks OK')
