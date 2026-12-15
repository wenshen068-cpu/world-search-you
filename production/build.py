"""Render 1920x1080 from all approved 720p layers plus a direct 1080p VI insert.
Run python -u build.py test, then python -u build.py. Do not edit any source reel.
"""
from layers import *
from clean import restore
from datetime import datetime
import hashlib
MEDIA=ROOT/'media'
OUT=MEDIA/'WSY_1080P.mp4'
NATIVE=ROOT/'native/vi_5509_5809.yuv'
def check_all(test=False):
 files=table(WORK)
 base=original()
 expected={'blueprint':[(1231,1323),(1405,1633)],'aubergine':[(1638,1855),(1940,2038)],
 'horn':[(2685,2774)],'kitchen':[(2903,3218)],'gardenpass':[(3292,3708),(7015,7451)],
 'horology':[(4972,5095),(5314,5374)],'shared_grid':[(5505,5508)],'vi':[(5509,5809)],
 'clockwork':[(6242,6370),(6371,6498),(6636,6691)],'keycaps':[(7754,7854),(7960,8020)]}
 assert len(base)==487
 for name,ranges in expected.items():
  for a,b in ranges:
   if not test:assert (WORK/f'{name}_{a}_{b}.yuv').exists(),(name,a,b)
 assert all(i not in files for i in range(5382,5505))
 assert NATIVE.stat().st_size==3110400*301
 if not test:
  assert not list(WORK.glob('*.part'))
  log=(ROOT/'qa/vi_repair.log').read_bytes().replace(b'\x00',b'')
  assert all(line in log for line in (b'patch native 5509 5534',b'patch native 5594 5681'))
  assert len(files)==sum(b-a+1 for ranges in expected.values() for a,b in ranges)
 print('prior',len(base),'R5',len(files),'total artwork frames',len({**base,**files}),'native',301,flush=True)
 return {**base,**files}
def keys(a,b):
 ticks=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,flags','-of','csv=p=0',str(BASE)]).decode().splitlines()
 points=set(int(t.split(',')[0])//1470 for t in ticks if 'K' in t)
 points.update([a,5483,5484,5509,5535,5594,5682,5810])
 points.update(range(8766,8857))
 return sorted(p for p in points if a<=p<=b)
def encode(a,b,out,test=False):
 frames=check_all(test)
 n=b-a+1
 partial=out.with_suffix('.partial.mp4')
 assert a<=5483 and b>=5810
 lo,hi=5509-a,5809-a
 # Both sources have a 1/30 timebase. Overlay is disabled outside the native run.
 filt=(f'[0:v]zscale=w=1920:h=1080:filter=spline36:dither=ordered:matrixin=709:matrix=709:primariesin=709:primaries=709:transferin=709:transfer=709:rangein=limited:range=limited,setsar=1[base];'
       f'[1:v]setpts=PTS-STARTPTS+{lo},setsar=1[direct];'
       f"[base][direct]overlay=x=0:y=0:repeatlast=0:eof_action=pass:enable='between(n,{lo},{hi})'[v]")
 raw=lambda size,src:['-f','rawvideo','-pix_fmt','yuv420p','-s',size,'-colorspace','bt709','-color_range','tv','-framerate','30','-threads','1','-i',src]
 audio=[] if test else ['-i',BASE]
 target=['-an'] if test else ['-map','2:a:0','-c:a','copy']
 force=','.join(f'{(frame-a)/30:.8f}' for frame in keys(a,b))
 params='keyint=90:min-keyint=1:scenecut=0:open-gop=0:aq-mode=0:mbtree=0'
 cmd=ff(raw('1280x720','pipe:0')+raw('1920x1080',NATIVE)+audio+['-filter_complex_threads',3,'-filter_complex',filt,'-map','[v]']+target+
 ['-force_key_frames',force,'-fps_mode','passthrough','-c:v','libx264','-profile:v','high','-preset','medium','-threads',8,
 '-qp',14,'-x264-params',params,'-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
 '-color_range','tv','-movflags','+faststart','-video_track_timescale',44100,'-movie_timescale',44100,
 '-metadata','title=world. search (you);',partial])
 print('start',datetime.now().isoformat(),a,b,flush=True)
 enc=sp.Popen(cmd,stdin=sp.PIPE)
 st=time.time()
 flags=[]; count=0
 try:
  for f,raw_frame in feed(a,b,frames):
   payload=restore(f,raw_frame)
   if f in (5483,5484) or f>=8766:flags.append(hashlib.sha256(payload).digest())
   assert len(payload)==B
   enc.stdin.write(payload)
   count+=1
   if count%240==0 or f in (a+29,5508,5809,b):
    dt=time.time()-st
    print(datetime.now().strftime('%H:%M:%S'),f,'frames',count,'speed',round(count/dt,1),'ETA sec',round((n-count)*dt/count),flush=True)
 finally:enc.stdin.close()
 assert enc.wait()==0 and count==n
 assert flags[0]==flags[1] and len(set(flags[2:]))<=1
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',partial]))
 video=data['streams'][0]
 assert (int(video['nb_frames']),video['width'],video['height'],video['r_frame_rate'])==(n,1920,1080,'30/1')
 if not test:
  assert video['duration_ts']==data['streams'][1]['duration_ts']==8857*1470
 partial.replace(out)
 print('finished',datetime.now().isoformat(),out,round(out.stat().st_size/1e6,1),'MB',flush=True)
if __name__=='__main__':
 if 'test' in sys.argv:encode(5440,5840,ROOT/'qa/encode_test.mp4',True)
 else:encode(0,N-1,OUT)


