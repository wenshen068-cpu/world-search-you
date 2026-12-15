from pathlib import Path
import sys,subprocess as sp,csv
D=Path(__file__).resolve().parent
P=D.parents[1]
sys.path.append(str(P))
sys.dont_write_bytecode=True
n=sys.argv[1]
start,end,picks={'53':(635,842,[642,681,730,738,840,841]),'54':(842,1052,[842,845,964,987,1015,1051])}[n]
dest=D/n
dest.mkdir(exist_ok=True)
song=P.parent/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
import finish_v4_1 as fx
if n=='53': from shot53 import render as frame
else: from shot54 import frame
proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast','-threads','3','-video_track_timescale','15360','-crf','10','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart',str(dest/f'{n}.mp4')],stdin=sp.PIPE)
try:
 with (dest/'frames.csv').open('w',newline='',encoding='utf-8-sig') as h:
  for f in range(start,end):
   im,row=frame(f)
   im=fx.clean(im)
   proc.stdin.write(im.convert('RGB').tobytes())
   if f in picks:im.save(dest/f'F{f:04}.png')
   row.update(sample_in=f*1470,sample_out=(f+1)*1470)
   if f==start:w=csv.DictWriter(h,row.keys());w.writeheader()
   w.writerow(row)
   if f%40==0:print(f,flush=True)
finally:
 proc.stdin.close()
 if proc.wait():raise RuntimeError('ffmpeg')
print('done',n)
