from pathlib import Path
import os,csv,json,subprocess,collections,struct
os.chdir(Path(__file__).resolve().parent)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json','74.mp4']))
v,a=info['streams']
print({k:v[k] for k in ['width','height','codec_name','pix_fmt','r_frame_rate','time_base','duration_ts','nb_read_frames']})
print({k:a[k] for k in ['codec_name','sample_rate','time_base','duration_ts','bit_rate']})
assert [v[k] for k in ['width','height','codec_name','pix_fmt','r_frame_rate','time_base','duration_ts','nb_read_frames']]==[1280,720,'h264','yuv420p','30/1','1/15360',818*512,'818']
assert a['codec_name']=='aac' and a['time_base']=='1/44100' and a['duration_ts']==818*1470
with open('74.mp4','rb') as m:
 data=m.read(1024)
 pos=data.index(b'mvhd')+4
 assert struct.unpack_from('>I',data,pos+(20 if data[pos] else 12))[0]==44100
rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
assert [int(r['frame']) for r in rows]==list(range(1227,2045))
paths={Path(r['key']) for r in rows if r['key']}
assert paths==set(Path('keys').glob('*/*.png')) and len(paths)==54
for p in paths:
 with p.open('rb') as file:
  header=file.read(24)
  assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',header[16:])==(1280,720)
for s in dict.fromkeys(r['shot'] for r in rows):
 rr=[r for r in rows if r['shot']==s]
 ks=[r['frame'] for r in rr if r['key']]
 assert len(ks)==6 and rr[0]['key'] and rr[-1]['key']
 print(s,len(rr),*ks)
print('movie 44100 / samples',818*1470,'/ keys',len(paths))
import cv2 as cv,numpy as np
from scan import Scan
cv.setNumThreads(1)
scan=Scan()
post=np.zeros(2,dtype=int)
with subprocess.Popen(['ffmpeg','-v','error','-i','74.mp4','-an','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE) as dec:
 for f in range(1227,2045):
  a=np.frombuffer(dec.stdout.read(720*1280*3),np.uint8).reshape(720,1280,3)
  scan.add(f,rows[f-1227]['shot'],a)
  post+=[cv.countNonZero(cv.inRange(a,col,col)) for col in [(0,0,0),(225,68,92)]]
 assert not dec.stdout.read() and dec.wait()==0
print('post black/red',post)
Path('post.json').write_text(json.dumps(post.tolist()))
assert not post.any()

scan.save('decoded')
