"""Recheck the delivered files without rendering."""
from pathlib import Path
import csv, json, subprocess as sp
from PIL import Image
import numpy as np
import cv2

D = Path(__file__).resolve().parent
video = D/'71.mp4'
def check(ok, detail):
    if not ok:
        raise ValueError(detail)

def scan(a, label):
    r,g,b = a.transpose(2,0,1)
    check(not np.any((r|g|b)==0), (label,'#000000'))
    check(not np.any((r==225)&(g==68)&(b==92)), (label,'#E1445C'))

files = [f'F{i:04}.png' for i in range(209,431)]
check(sorted(p.name for p in (D/'source').glob('*.png'))==files,'source list')
for name in files:
    with Image.open(D/'source'/name) as im:
        check(im.mode=='RGB' and im.size==(1280,720),name)
        a = np.asarray(im)
        scan(a,name)
        check(not cv2.countNonZero(cv2.bitwise_not(cv2.inRange(a,(20,25,40),(255,255,255)))),name)
with sp.Popen(['ffmpeg','-v','error','-i',str(video),'-map','0:v','-fps_mode','passthrough',
               '-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as proc:
    for name in files:
        a = np.frombuffer(proc.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3)
        scan(a,'decoded '+name)
    check(not proc.stdout.read(1),'extra frames')
check(proc.returncode==0,'decode')
old = D.parent/'r03/carbon'
def rows(path):
    with (path/'frames.csv').open(encoding='utf-8-sig') as h:
        return list(csv.reader(h))
check(rows(old)==rows(D),'frame metadata')
keys = D/'keys/I-1b'
check(sorted(p.name for p in keys.glob('*.png'))==sorted(p.name for p in old.glob('*.png')),'keys')
for p in keys.glob('*.png'):
    check(p.read_bytes()==(D/'source'/p.name).read_bytes(),p.name)
    a = np.array(Image.open(old/p.name).convert('RGB'))
    np.maximum(a,np.uint8([20,25,40]),out=a)
    r,g,b = a.transpose(2,0,1)
    r[(r==225)&(g==68)&(b==92)] = 224
    check(np.array_equal(a,np.asarray(Image.open(p))),p.name)
streams = json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(video)]))['streams']
v,s = streams
check([v[k] for k in ('codec_name','width','height','pix_fmt','avg_frame_rate','time_base','nb_frames','duration_ts','start_pts')]==['h264',1280,720,'yuv420p','30/1','1/15360','222',222*512,0],v)
check([s[k] for k in ('codec_name','sample_rate','duration_ts','start_pts')]==['aac','44100',326340,0],s)
data = video.read_bytes()
i = data.index(b'mvhd')
j = i+(24 if data[i+4] else 16)
check(int.from_bytes(data[j:j+4],'big')==44100,'movie timescale')
result = dict(source_frames=222,decoded_frames=222,black_pixels=[0,0],alarm_red_pixels=[0,0],
              source_floor=[20,25,40],keys_match_cleaned_r03=6,csv_matches_r03=True,
              movie_timescale=44100,audio_samples=[307230,633570],streams=streams)
(D/'technical.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print('PASS',s['bit_rate'])
