from pathlib import Path
import subprocess as sp,csv,json,sys,os,hashlib,importlib,shutil
import numpy as np,cv2 as cv
from PIL import Image
D=Path(__file__).resolve().parent
A=next((D.parent/'assembly_19').glob('*A19.mp4'))
OUT=D/'A20_I-IX_F0000-8856.mp4'
S=list(csv.reader((D.parents[1]/'prep_v4_1/编码任务.csv').open(encoding='utf-8-sig')))[1:87]
shots=[(r[2],int(r[3]),int(r[4])) for r in S]
def call(*a):
 return sp.check_output(['ffmpeg','-nostdin','-v','error','-y',*map(str,a)])
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def render(track):
 sys.dont_write_bytecode=True
 cv.setNumThreads(1)
 sys.path.insert(0,str(D/track))
 m=importlib.import_module(track+'.scene' if track!='opening' else 'opening')
 ranges=m.ranges if track!='vi' else [(5321,6220)]
 os.chdir(D)
 files=[]
 for l,h in ranges:
  print(track,l,h,flush=True)
  dst=D/f'{track}_{l}_{h}.mkv'
  v=cv.VideoCapture(str(A));v.set(1,l)
  proc=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-','-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','3',dst],stdin=sp.PIPE)
  try:
   for f in range(l,h+1):
    im=m.render(f,Image.fromarray(cv.cvtColor(v.read()[1],cv.COLOR_BGR2RGB)))
    assert im.size==(1280,720),f
    proc.stdin.write(im.convert('RGB').tobytes())
    if f%90==0:print(f,flush=True)
  finally:
   proc.stdin.close();v.release()
  assert proc.wait()==0
  files.append((l,h,dst.name))
 (D/(track+'.json')).write_text(json.dumps(files))
def assemble(tracks):
 assert sha(A)=='3b97e206e763bb232fae6fc8d8bdf4bb76a69985bd652e8da58ec95916c421bf'
 runs=sorted(sum([json.loads((D/(t+'.json')).read_text()) for t in tracks],[]))
 for a,b in zip(runs,runs[1:]):assert a[1]<b[0],(a,b)
 pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,flags','-of','json',A]))['packets']
 keys=[i['pts']//512 for i in pts if 'K' in i['flags']]+[8857]
 groups=[]
 for l,e in zip(keys,keys[1:]):
  touch=any(a<e and b>=l for a,b,_ in runs)
  if groups and groups[-1][2]==touch:groups[-1][1]=e
  else:groups.append([l,e,touch])
 listing='ffconcat version 1.0\n'
 for l,e,touch in groups:
  print(l,e,touch,flush=True)
  dst=D/f'g{l}_{e}.mp4'
  if not touch:
   call('-ss',l/30,'-i',A,'-an','-c:v','copy','-frames:v',e-l,dst)
  else:
   args=[];filters=[];idx=0
   def add(file,offset,n):
    nonlocal idx
    if n<=0:return
    args.extend(['-ss',offset/30,'-i',file])
    filters.append(f'[{idx}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[s{idx}]')
    idx+=1
   pos=l
   for a,b,name in runs:
    if a>=e or b<l:continue
    add(A,pos,a-pos);add(D/name,0,b-a+1);pos=b+1
   add(A,pos,e-pos)
   fc=';'.join(filters)+';'+''.join(f'[s{i}]' for i in range(idx))+f'concat=n={idx}:v=1:a=0[out]'
   call(*args,'-filter_complex_threads',3,'-filter_complex',fc,'-map','[out]','-c:v','libx264','-preset','veryfast','-qp',9,'-threads',5,'-r',30,'-video_track_timescale',15360,dst)
  assert int(probe(dst)[0]['nb_frames'])==e-l,(dst,probe(dst)[0]['nb_frames'])
  listing+=f"file '{dst.name}'\nduration {(e-l)/30:.9f}\n"
 ll=D/'pieces.ffconcat';ll.write_text(listing)
 call('-f','concat','-safe','0','-i',ll,'-i',A,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','-movie_timescale',44100,OUT)
 (D/'sources.json').write_text(json.dumps(dict(runs=runs,groups=groups,sha=sha(OUT)),indent=2))
 shutil.copyfile(next(A.parent.glob('*A19_timeline.csv')),D/'A20_timeline.csv')
if __name__=='__main__':
 if sys.argv[1]=='all':assemble(sys.argv[2:])
 else:render(sys.argv[1])
