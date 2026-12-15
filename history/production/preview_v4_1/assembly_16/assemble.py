from pathlib import Path
import tempfile,hashlib,csv,subprocess as sp,json,zipfile,os
D=Path(__file__).resolve().parent
V=D.parent
root=D.parents[2]
song=next((root/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.mp3'))
old=V/'assembly_03'
parts=[('I-1a',0,208,V/'r02/source_0.video.mp4'),('I-1b',209,430,V/'71/71.mp4'),('I-2a',431,554,V/'70/70.mp4'),('I-P1',555,634,V/'72/72.mp4'),('I-2b',635,841,V/'r04/53/53.mp4'),('I-2c+d',842,1226,V/'73/73.mp4'),('II-1',1227,2044,V/'74/74.mp4'),('II-2',2045,2486,V/'75/75.mp4')]
parts.append(('III',2487,3291,V/'76/76.mp4'))
parts.append(('IV',3292,4554,V/'84/84.mp4'))
parts.append(('V',4555,5320,V/'83/83.mp4'))
with (root/'production/prep_v4_1/编码任务.csv').open(encoding='utf-8-sig',newline='') as f:
 shots=[(r[2],int(r[3]),int(r[4])) for r in list(csv.reader(f))[1:53]]
assert [x for _,a,b in shots for x in range(a,b+1)]==list(range(5321))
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
  ff('-f','concat','-safe','0','-i',ll,'-i',song,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-af',f'atrim=start_sample={start*1470}:end_sample={end*1470},asetpts=PTS-STARTPTS','-movie_timescale',44100,'-movflags','+faststart',file)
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
full='world_search_you_I-V_review_F0000-5320_R4'
if __name__=='__main__':
 assemble(parts,full)
