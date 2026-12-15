from pathlib import Path
import csv,hashlib,subprocess as sp,json
from PIL import Image
import numpy as np
d=Path(__file__).resolve().parent
v=d/'75.mp4'
probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(v)]))
for t in probe['streams']:
 print({k:t.get(k) for k in ['codec_name','width','height','pix_fmt','r_frame_rate','time_base','duration_ts','start_pts','nb_frames','sample_rate','channels','bit_rate']})
 assert t['start_pts']==0
a,b=probe['streams']
assert (a['nb_frames'],a['time_base'],a['r_frame_rate'],a['pix_fmt'],a['width'],a['height'])==('442','1/15360','30/1','yuv420p',1280,720)
assert b['duration_ts']==649740 and b['sample_rate']=='44100'
buf=v.read_bytes()
i=buf.index(b'mvhd')
assert int.from_bytes(buf[i+16:i+20],'big')==44100
def audio(file):
 return sp.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:a','-c','copy','-f','hash','-']).strip()
assert audio(v)==audio(d.parent/'ui_59/59.mp4')
print(audio(v),hashlib.sha256(buf).hexdigest())
rows=list(csv.DictReader((d/'frames.csv').open(encoding='utf-8-sig')))
assert len(rows)==442
for f,r in enumerate(rows,2045):
 assert [int(r[k]) for k in ('F','local','sample_in','sample_out_exclusive')]==[f,f-2045,f*1470,(f+1)*1470]
 assert r['shot']==('II-2a' if f<2127 else 'II-2b')
 if r['key']:
  im=Image.open(d/r['key'])
  assert im.size==(1280,720) and im.mode=='RGB'
  im.verify()
for shot in ('II-2a','II-2b'):
 assert len(list((d/'keys'/shot).glob('*.png')))==6
def pair(f):
 key=f'keys/II-2b/F{f}.png'
 return [np.array(Image.open(p/key)) for p in [d,d.parent/'ui_59']]
x,y=pair(2317)
assert np.array_equal(x[207:514,487:794],y[207:514,487:794])
x,y=pair(2486)
for col in [500,780]:
 assert (x[259,col]==y[259,col]).all()
for z in [x,y]:
 for region in (z[286:288,280:1000],z[604:606,280:1000],z[286:606,280:282],z[286:606,998:1000]):
  assert np.all(region==[244,240,233])
print('frame map, keys, iris sample, border, ear tips OK')
