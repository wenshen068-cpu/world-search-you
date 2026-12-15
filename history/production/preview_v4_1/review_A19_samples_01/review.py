from pathlib import Path
import subprocess as sp,hashlib,json,sys,wave,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
os.chdir(D)
V=D.parent
old=next((V/'assembly_19').glob('*.mp4'))
song=V/'95/song.mp3'
parts=[('VI-S6 / S7 / S8','追逐与三次退景',5799,6101,'97/97.mp4'),('VIII-d','推开金规',7318,7420,'98/d.mp4'),('VIII-f','指尖触碰',7523,7626,'98/f.mp4'),('VIII-h','挑起短发',7727,7779,'98/h.mp4'),('VIII-j','星历长卷',7915,8272,'98/j.mp4')]
def ff(*args):
 return sp.check_output(['ffmpeg','-nostdin','-y','-v','error',*map(str,args)])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def info(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
def pcm(p):
 return np.frombuffer(ff('-i',p,'-vn','-f','f32le','-ar',44100,'-ac',2,'-'),np.float32).reshape(-1,2)
def md5(p,pre=[]):
 return [x.split(',')[-1].strip() for x in ff(*pre,'-i',p,'-an','-fps_mode','passthrough','-f','framemd5','-').decode().splitlines() if not x.startswith('#')]
def label(i):
 id,title,a,b,path=parts[i]
 paper='#F1EBDD';ink='#192039';accent='#603DB8';rule='#B5AEAB'
 im=Image.new('RGB',(2656,976),paper)
 g=ImageDraw.Draw(im)
 def txt(x,y,t,size,col=ink,font='consolab.ttf',anchor='lm'):
  f=ImageFont.truetype('./inputs/Windows/Fonts/'+font,size)
  g.text((x,y),t,font=f,anchor=anchor,fill=col)
 g.rectangle((0,0,2655,87),fill=ink)
 txt(32,42,'world. search (you);',48,paper)
 txt(1328,42,title,43,paper,'msyhbd.ttc','mm')
 txt(2624,42,f'{id}    /    F{a} – {b}',36,paper,anchor='rm')
 for x,c,t in [(32,ink,'A19    /    当前合集'),(1344,accent,'新方案    /    动态短样')]:
  g.rectangle((x,111,x+10,149),fill=c)
  txt(x+30,128,t,32,c,'msyhbd.ttc')
  g.rectangle((x-1,167,x+1280,888),outline=rule)
 for k,(code,cn,*_) in enumerate(parts):
  x=32+524*k
  g.rectangle((x,910,x+495,914),fill=accent if i==k else rule)
  txt(x,942,f'0{k+1}   {cn}',29,accent if i==k else '#555564','msyhbd.ttc' if i==k else 'msyh.ttc')
 im.save(f'slate{i}.png')
def prepare():
 assert sha(old)=='3b97e206e763bb232fae6fc8d8bdf4bb76a69985bd652e8da58ec95916c421bf'
 assert sha(song)=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
 m=pcm(song)
 clips=[]
 c=0;chap=';FFMETADATA1\n'
 for i,(id,title,a,b,p) in enumerate(parts):
  label(i)
  n=b-a+1
  # Audio edits only at jumps between noncontiguous excerpts
  y=m[a*1470:(b+1)*1470].copy()
  fade=np.linspace(0,1,160,dtype=np.float32)[:,None]
  y[:160]*=fade
  y[-160:]*=fade[::-1]
  clips.append(y)
  chap+=f'[CHAPTER]\nTIMEBASE=1/30\nSTART={c}\nEND={c+n}\ntitle={id} {title}\n'
  c+=n
  ff('-ss',f'{a/30:.9f}','-i',old,'-an','-frames:v',n,'-c:v','libx264','-threads',3,'-preset','ultrafast','-qp',0,f'ref{i}.mp4')
  print(id,n,flush=True)
 np.concatenate(clips).astype('<f4').tofile('mix.f32')
 Path('chapters.txt').write_text(chap,encoding='utf8')
def compare(i):
 id,title,a,b,p=parts[i];n=b-a+1
 f=V/p
 assert int(info(f)[0]['nb_frames'])==n
 ff('-framerate',30,'-loop',1,'-i',f'slate{i}.png','-i',f'ref{i}.mp4','-i',f,'-filter_complex','[0:v]format=yuv420p[bg];[bg][1:v]overlay=32:168:shortest=1[tmp];[tmp][2:v]overlay=1344:168:shortest=1[ab]','-map','[ab]','-frames:v',n,'-c:v','libx264','-threads',4,'-crf',13,'-preset','veryfast','-video_track_timescale',15360,f'ab{i}.mp4')
 assert int(info(f'ab{i}.mp4')[0]['nb_frames'])==n
 Path(f'ab{i}.sha').write_text(sha(f))
 print('compare',i,flush=True)
def join(ab):
 s='ffconcat version 1.0\n'
 for i,(_,_,a,b,p) in enumerate(parts):
  if ab:
   if not Path(f'ab{i}.sha').exists() or Path(f'ab{i}.sha').read_text()!=sha(V/p):compare(i)
   tmp=f'ab{i}.mp4'
  else:
   tmp=f'clip{i}.mp4'
   ff('-i',V/p,'-map','0:v:0','-c:v','copy','-video_track_timescale',15360,tmp)
  s+=f"file '{tmp}'\nduration {(b-a+1)/30:.9f}\n"
 Path('join.txt').write_text(s,encoding='utf8')
 name='A19_compare.mp4' if ab else 'VI_VIII_samples.mp4'
 ff('-f','concat','-safe',0,'-i','join.txt','-f','f32le','-ar',44100,'-ac',2,'-i','mix.f32','-f','ffmetadata','-i','chapters.txt','-map','0:v','-map','1:a','-map_chapters',2,'-c:v','copy','-c:a','aac','-b:a','320k','-movie_timescale',44100,'-movflags','+faststart',name)
 v,au=info(name)[:2]
 n=sum(b-a+1 for _,_,a,b,p in parts)
 print(name,v['nb_frames'],au['duration'],flush=True)
 assert int(v['nb_frames'])==n and v['avg_frame_rate']=='30/1' and abs(float(au['duration'])-n/30)<0.0001
 return Path(name)
if __name__=='__main__':
 for cmd in sys.argv[1:]:
  if cmd=='prep':prepare()
  elif cmd=='new':join(False)
  elif cmd=='ab':join(True)
  else:compare(int(cmd))
