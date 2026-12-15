from pathlib import Path
import subprocess as sp,json
d=Path(__file__).resolve().parent
p=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1'
base=p/'A21_memory/A21_I-IX_F0000-8856.mp4'
vi=d.parent/'WSY_VI_OldSelf_Join_R3_1/media/VI_R3_1_F5321-6220_RGB_PCM.mkv'
out=d/'WSY_I-IX_A21_Star_VI-R3.1.mp4'
jobs=[(555,634),(1856,1939),(3021,3112),(3599,3702),(5198,5275),(5321,6220),(6500,6634),(7727,7831),(8273,8426)]
args=['ffmpeg','-nostdin','-v','error','-xerror','-i',base]
filters=[]
def add(src,start,n):
 i=len(filters)+1
 args.extend(['-threads','2','-ss',str(start/30),'-i',src])
 filters.append(f'[{i}:v]trim=end_frame={n},settb=1/30,setpts=N,setsar=1,format=yuv420p[v{i}]')
pos=0
for i,(a,b) in enumerate(jobs,1):
 add(base,pos,a-pos)
 add(vi if i==6 else p/f'A21_star_wear/parts/{i:02}.mkv',0,b-a+1)
 pos=b+1
add(base,pos,8857-pos)
fc=';'.join(filters)+';'+''.join(f'[v{i+1}]' for i in range(len(filters)))+f'concat=n={len(filters)}:v=1:a=0[out]'
sp.run(args+['-filter_complex_threads','4','-filter_complex',fc,'-map','[out]','-map','0:a:0','-c:a','copy','-c:v','libx264','-preset','veryfast','-crf','12','-threads','8','-r','30','-movie_timescale','44100','-movflags','+faststart','-n',out],check=True)
def audio(f):return sp.check_output(['ffmpeg','-v','error','-i',f,'-map','0:a','-c','copy','-f','hash','-'])
s=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,start_time,avg_frame_rate,nb_frames,width,height','-of','json',out]))['streams']
print(s,flush=True)
assert s[0]['nb_frames']=='8857' and s[0]['avg_frame_rate']=='30/1' and all(abs(float(t['duration'])-8857/30)<.002 and float(t['start_time'])==0 for t in s)
assert audio(out)==audio(base)
sp.run(['ffmpeg','-v','error','-xerror','-i',out,'-f','null','-'],check=True)
print('decode ok, audio identical')
