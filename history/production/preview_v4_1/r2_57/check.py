import csv,json,subprocess as sp
from pathlib import Path
import numpy as np
import cv2 as cv
from PIL import Image
D=Path(__file__).resolve().parent
movie=D/'57.mp4'
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))['streams']
for st in streams:
 print({k:st[k] for k in ('codec_name','width','height','pix_fmt','avg_frame_rate','sample_rate','time_base','start_pts','duration_ts','nb_frames','bit_rate') if k in st})
v,a=streams
assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['avg_frame_rate'],v['time_base'],v['duration_ts'])==('h264',1280,720,'yuv420p','30/1','1/15360',89600)
assert (a['codec_name'],a['sample_rate'],a['duration_ts'],a['start_pts'])==('aac','44100',257250,0)
rows=list(csv.DictReader((D/'frames.csv').open(encoding='utf-8-sig')))
assert len(rows)==175
keys=list((D/'keys'/'I-2d').glob('*.png'))
assert len(keys)==6 and all(Image.open(k).size==(1280,720) for k in keys)
source=[sum(int(r[k]) for r in rows) for k in ('black','red')]
decoded=[0,0]
with sp.Popen(['ffmpeg','-v','error','-i',str(movie),'-an','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE) as p:
 for r in rows:
  pixels=np.frombuffer(p.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3)
  for i,c in enumerate(((0,0,0),(225,68,92))):
   decoded[i]+=cv.countNonZero(cv.inRange(pixels,c,c))
 assert not p.stdout.read()
assert p.returncode==0
print('black, red | source',source,'decoded',decoded)
assert not any(source+decoded)
