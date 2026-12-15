from pathlib import Path
import tempfile,hashlib,csv,subprocess as sp,json,zipfile,os
D=Path(__file__).resolve().parent
V=D.parent
root=D.parents[2]
song=next((root/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3'))
parts=[('I-III',0,3291,V/'assembly_09/I-III_R3_F0000-3291.mp4')]
for act,i,a,b in [('IV',92,3292,4554),('V',83,4555,5320),('VI',93,5321,6220),('VII',91,6221,7012),('VIII',96,7013,8272),('IX',95,8273,8856)]:
 parts.append((act,a,b,V/str(i)/f'{i}.mp4'))
assert song.read_bytes()==(V/'95/song.mp3').read_bytes()
with (root/'production/prep_v4_1/编码任务.csv').open(encoding='utf-8-sig',newline='') as f:
 shots=[(r[2],int(r[3]),int(r[4])) for r in list(csv.reader(f))[1:87]]
assert [x for _,a,b in shots for x in range(a,b+1)]==list(range(8857))
def ff(*args):
 return sp.check_output(['ffmpeg','-v','error','-nostdin','-y',*map(str,args)])
def meta(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def assemble(parts,title):
 out=D/(title+'.mp4')
 start=parts[0][1];end=parts[-1][2]+1;count=end-start
 with tempfile.TemporaryDirectory(dir=D) as folder:
  base=Path(folder); listing='ffconcat version 1.0\n';info=[]
  for i,(name,a,b,p) in enumerate(parts):
   n=b-a+1;tmp=base/f'{i}.mp4'
   ff('-i',p,'-map','0:v:0','-c:v','copy','-frames:v',n,'-video_track_timescale','15360',tmp)
   v=meta(tmp)[0]
   assert int(v['nb_frames'])==n and v['r_frame_rate']=='30/1',(name,v['nb_frames'])
   listing+=f"file '{tmp.name}'\nduration {n/30:.9f}\n"
   info.append(dict(shot=name,start=a,end=b,source=str(p.relative_to(root)),sha256=sha(p)))
  ll=base/'list.ffconcat';ll.write_text(listing,encoding='utf8')
  file=base/'assembly.mp4'
  ff('-f','concat','-safe','0','-i',ll,'-i',song,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-af',f'apad=pad_len=1470,atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS','-movie_timescale',44100,'-movflags','+faststart',file)
  vs,au=meta(file)
  assert int(vs['nb_frames'])==count and vs['avg_frame_rate']=='30/1' and all(abs(float(s['duration'])-count/30)<.001 and float(s['start_time'])==0 for s in (vs,au))
  pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','json',file]))['packets']
  assert sorted(int(t['pts']) for t in pts)==[i*512 for i in range(count)]

  os.replace(file,out)
 with (D/(title+'_timeline.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['F','shot','source_frame','song_first_sample','song_end_exclusive'])
  for name,a,b in shots:
   if a<start or b>=end:continue
   for i in range(a,b+1):w.writerow([i,name,i-a,1470*i,1470*(i+1)])
 (D/(title+'_sources.json')).write_text(json.dumps(dict(segments=info,audio=sha(song),output=sha(out)),indent=2))
 print(out.name,vs['duration'],vs['nb_frames'],out.stat().st_size)
full='world_search_you_I-IX_review_F0000-8856_A19'
if __name__=='__main__':
 assemble(parts,full)
