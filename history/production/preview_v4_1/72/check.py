import sys
sys.dont_write_bytecode=True
from sound import D,sp,np,audio
from scipy.signal import correlate
import cv2,json,hashlib
from PIL import Image
mp=D/'72.mp4'
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',mp]))['streams']
v,a=streams
buf=mp.read_bytes()
i=buf.index(b'mvhd')
scale=int.from_bytes(buf[i+16:i+20],'big')
assert scale==44100
assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['nb_frames'],v['avg_frame_rate'],v['time_base'],v['duration_ts'])==(1280,720,'h264','yuv420p','80','30/1','1/15360',40960)
assert (a['codec_name'],a['sample_rate'],a['duration_ts'],a['channels'])==('aac','44100',117600,2)
assert v['start_pts']==a['start_pts']==0
pcm=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',mp,'-map','0:a','-f','f32le','-']),'<f4').reshape(-1,2)[:117600].mean(1)
ref=audio().reshape(-1,2).mean(1)
lag=int(correlate(pcm,ref).argmax()-len(ref)+1)
assert lag==0
src=sorted((D/'source').glob('*.png'))
keys=sorted((D/'keys/I-P1').iterdir())
assert len(keys)==6 and all(sha(f)==sha(D/'source'/f.name) for f in keys)
assert [p.name for p in src]==[f'F{f:04}.png' for f in range(555,635)]
def decoded():
    proc=sp.Popen(['ffmpeg','-loglevel','error','-i',mp,'-map','0:v','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
    for _ in src:yield np.frombuffer(proc.stdout.read(720*1280*3),'uint8').reshape(720,1280,3)
    assert not proc.stdout.read() and proc.wait()==0
u=np.arange(256,dtype='f')/255
lut=np.where(u<=.04045,u/12.92,((u+.055)/1.055)**2.4)
def scan(frames):
    black=red=0
    gold=[];changes=[]
    last=None
    for f,im in enumerate(frames,555):
        assert im.shape==(720,1280,3)
        black+=cv2.countNonZero(cv2.inRange(im,(0,0,0),(0,0,0)))
        red+=cv2.countNonZero(cv2.inRange(im,(225,68,92),(225,68,92)))
        gold.append(cv2.countNonZero(cv2.inRange(cv2.cvtColor(im,cv2.COLOR_RGB2HSV),(10,65,115),(35,255,255)))/9216)
        lum=cv2.transform(cv2.LUT(im,lut),np.array([[.2126,.7152,.0722]],'f'))
        if last is not None:changes.append(float((abs(lum-last)>=.1).mean()*100))
        last=lum
    return dict(black=black,red=red,gold_mean_pct=np.mean(gold),gold_peak_pct=max(gold),max_change_pct=max(changes),change_at=556+int(np.argmax(changes)),events_in_30=int(max(np.convolve(np.array(changes)>=25,np.ones(30),'valid'))))
res=dict(sha256=sha(mp),movie_timescale=scale,video={k:v[k] for k in ('width','height','codec_name','pix_fmt','nb_frames','avg_frame_rate','time_base','duration_ts')},audio_samples=a['duration_ts'],aac_bps=a['bit_rate'],lag_samples=lag,correlation=np.corrcoef(ref,pcm)[0,1],keys=[p.name for p in keys],source=scan(np.asarray(Image.open(p)) for p in src),encoded=scan(decoded()))
print(res)
(D/'technical.json').write_text(json.dumps(res,indent=2))
import csv
rows=list(csv.DictReader((D/'frames.csv').open(encoding='utf-8-sig')))
assert len(rows)==80
for f,row in enumerate(rows,555):
    assert (int(row['F']),int(row['sample_in']),int(row['sample_out']),row['changed_protected'])==(f,1470*f,1470*(f+1),'0')
for p in src[-4:]:
    assert Image.open(p).tobytes()==Image.open(D.parent/'r02/52'/p.name).tobytes()
def boundary(file,index):
    data=sp.check_output(['ffmpeg','-v','error','-i',file,'-vf',f'select=eq(n\\,{index})','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-'])
    im=np.frombuffer(data,'uint8').reshape(720,1280,3)
    return cv2.transform(cv2.LUT(im,lut),np.array([[.2126,.7152,.0722]],'f'))
res['seams_decoded_pct']={str(f):float((abs(boundary(p,i)-boundary(q,j))>=.1).mean()*100) for f,p,i,q,j in [(555,D.parent/'70/70.mp4',123,mp,0),(635,mp,79,D.parent/'r04/53/53.mp4',0)]}
res.update(clear_identical=[631,632,633,634],protected_changes=0)
(D/'technical.json').write_text(json.dumps(res,indent=2))
for stats in (res['source'],res['encoded']):
    assert stats['black']==stats['red']==0 and stats['gold_mean_pct']<=1.5 and stats['max_change_pct']<25
print(res['seams_decoded_pct'])
