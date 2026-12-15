"""A22 • editable, frame-accurate review conform. Run from the production tree with Python 3.11 / ffmpeg."""
from pathlib import Path
import json,hashlib,subprocess as sp,csv,sys
d=Path(__file__).resolve().parent
S=d/'sources'
src=d.parent/'A21_memory'/'A21_I-IX_F0000-8856.mp4'
target=d/'WSY_A22_I-IX_R5_F0000-8856.mp4'
opts=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-xerror','-threads','3','-filter_threads','2']
def hash_file(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def ahash(p):
 return sp.check_output(opts+['-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-'],text=True).strip().split('=')[-1]
def source_index():
 im=json.loads((S/'import.json').read_text(encoding='utf-8'))
 db={'A21':(src,0,'bt601'),'OS_R3':(S/'IV_V_OS_R3_F3292-5381.mp4',3292,'bt601'),'VI_3.1':(S/'VI_R3_1_F5321-6220.mkv',5321,'rgb')}
 for n,(a,b,file) in im['R5'].items():db['R5_%02d'%int(n)]=(S/file,a,'rgb')
 return db
def load_edits():
 items=[]
 for rec in csv.DictReader((d/'edit.csv').open(encoding='utf-8-sig')):
  a,b=int(rec['in_F']),int(rec['out_F'])
  assert b>=a and a==(items[-1][1]+1 if items else 0)
  items.append((a,b,rec['source']))
 assert items[-1][1]==8856
 return items
def table(db,items):
 prev=list(csv.DictReader((src.parent/'A21_timeline.csv').open(encoding='utf-8-sig')))
 assert len(prev)==8857
 with (d/'A22_timeline.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['F','shot','shot_frame','source','source_frame','song_first_sample','song_end_exclusive'])
  for a,b,k in items:
   for f in range(a,b+1):
    row=prev[f];assert int(row['F'])==f
    w.writerow([f,row['shot'],row['source_frame'],k,f-db[k][1],f*1470,(f+1)*1470])
def decode(item,db):
 a,b,k=item
 path,start,csp=db[k];offset=a-start
 assert offset>=0
 # Older untagged clips and the IV/V OS master are SD-matrix YUV.
 # R5 matches the review renderer, where those originals are decoded as BT.601.
 vf='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
 seek=[]
 if csp=='bt601':
  seek=['-ss','%.10f'%(offset/30)]
  vf='scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p'
 elif offset:vf='trim=start_frame=%d,'%offset+vf
 return opts+seek+['-i',str(path),'-map','0:v:0','-an','-frames:v',str(b+1-a),'-vf',vf,'-fps_mode','passthrough','-threads','2','-f','rawvideo','pipe:1']
def blocks(cmd,size=1382400):
 p=sp.Popen(cmd,stdout=sp.PIPE)
 try:
  while True:
   b=p.stdout.read(size)
   if not b:break
   assert len(b)==size,len(b)
   yield b
 finally:p.stdout.close();assert p.wait()==0
def assemble():
 if target.exists():raise FileExistsError('Versioned output already exists. Choose a new target for another cut.')
 db=source_index();items=load_edits()
 im=json.loads((S/'import.json').read_text(encoding='utf-8'))
 assert hash_file(src)=='644a9d7614c4e81623b32e78402eaeff522cabb213abea9e87c207b0b7388573'
 for f,h in im['video_files'].items():assert hash_file(S/f)==h,f
 table(db,items)
 name=target.with_suffix('.building.mp4')
 anchors=sorted({a for a,b,k in items}|{5483,5484,6094,7754,8482,8560})
 force='expr:'+'+'.join('eq(n,%d)'%a for a in anchors)+'+gte(n,8766)'
 args=opts+['-n','-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r','30','-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-i','pipe:0','-i',str(src),'-map','0:v:0','-map','1:a:0','-c:a','copy','-c:v','libx264','-preset','veryfast','-qp','10','-threads','6','-force_key_frames',force,'-x264-params','keyint=90:min-keyint=1:scenecut=0:aq-mode=0:mbtree=0','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','44100','-movie_timescale','44100','-movflags','+faststart',str(name)]
 p=sp.Popen(args,stdin=sp.PIPE)
 manifest={'fps':30,'end_inclusive':8856,'sources':{k:str(q.relative_to(d.parent)) for k,(q,_,_) in db.items()},'audio':src.name,'edits':[]}
 try:
  f=0
  for a,b,k in items:
   h=hashlib.sha256()
   assert a==f
   for data in blocks(decode((a,b,k),db)):
    h.update(data);p.stdin.write(data);f+=1
   assert f==b+1,(k,f,b)
   manifest['edits'].append({'first':a,'last':b,'source':k,'offset':a-db[k][1],'yuv_sha256':h.hexdigest()})
   print(k,a,b,flush=True)
 finally:p.stdin.close();assert p.wait()==0
 assert f==8857 and ahash(name)==ahash(src)
 name.rename(target)
 manifest.update(file=target.name,sha256=hash_file(target),audio_sha256=ahash(src))
 (d/'A22_sources.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':assemble()

