"""I1B-P0-01 only. Reuse the frozen r03 Carbon renderer read-only."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import csv, shutil, subprocess as sp
import numpy as np
from PIL import Image

D = Path(__file__).resolve().parent
P = D.parents[1]
BASE = D.parent/'r03'
sys.path[:0] = [str(BASE), str(P)]
import shot_i1b as m
import finish_v4_1 as fx

keys = D/'keys/I-1b'
source = D/'source'
for folder in (keys, source):
    folder.mkdir(parents=True, exist_ok=True)
song, = (P.parent/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3')
start, end = 209, 431
picks = (265,284,289,294,298,321)
cmd = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720',
       '-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',
       f'atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS',
       '-ar','44100','-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast',
       '-threads','5','-crf','10','-pix_fmt','yuv420p','-video_track_timescale','15360',
       '-movie_timescale','44100','-movflags','+faststart',str(D/'71.mp4')]
with sp.Popen(cmd, stdin=sp.PIPE) as proc, (D/'frames.csv').open('w',newline='',encoding='utf-8-sig') as h:
    w = csv.writer(h)
    w.writerow(['frame','card','avatar_offset_y','sample_in','sample_out'])
    for f in range(start,end):
        raw = m.render(f)
        im = fx.clean(raw)  # Includes channel-wise RGB floor and alarm-red guard.
        a = np.asarray(raw.convert('RGB')).copy()
        np.maximum(a, np.array([20,25,40],dtype=np.uint8),out=a)
        r,g,b = a.transpose(2,0,1)
        r[(r==225)&(g==68)&(b==92)] = 224
        if not np.array_equal(a,np.asarray(im)):
            raise ValueError(f'Unexpected change at F{f:04}')
        path = source/f'F{f:04}.png'
        im.save(path,compress_level=2)
        if f in picks:
            shutil.copyfile(path,keys/path.name)
        proc.stdin.write(im.tobytes())
        w.writerow([f,m.pose(f) if 265<=f<=363 else '',0,f*1470,(f+1)*1470])
        if f%30==0:
            print(f,flush=True)
if proc.returncode:
    raise RuntimeError('ffmpeg failed')
sp.run([sys.executable,'-B',str(D/'check.py')],check=True)
