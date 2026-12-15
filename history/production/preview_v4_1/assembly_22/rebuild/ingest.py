"""One-time import from the approved R5 editing directory. The assembly can then run from the project alone."""
from pathlib import Path
import sys,os,json,subprocess as sp,hashlib,shutil
here=Path(__file__).resolve().parents[1]
src=here/'sources'
hub=Path(sys.argv[1]).resolve()
os.environ['PYTHONDONTWRITEBYTECODE']='1'
sys.path.insert(0,str(hub))
import release as r
r.save=lambda *a,**kw:None
opts=['ffmpeg','-v','error','-nostdin','-n','-xerror','-threads','2','-filter_threads','2']
def sha(p):
 with open(p,'rb') as fp:
  return hashlib.file_digest(fp,'sha256').hexdigest()
def take(p,dest):
 dst=src/dest
 if not dst.exists():shutil.copyfile(p,dst)
 assert sha(dst)==sha(p)
 print('source',dest,flush=True)
def segment(n,a,b):
 fn=f'R5_{n:02}_F{a:04}-{b:04}.mkv'
 dst=src/fn
 if not dst.exists():
  tmp=dst.with_suffix('.partial.mkv')
  p=sp.Popen(opts+['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-an','-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','4','-g','30',str(tmp)],stdin=sp.PIPE)
  try:
   for j,(f,z) in enumerate(r.modified(n,a,b)):
    if not a+j==f or z.shape!=(720,1280,3):raise ValueError((j,f))
    p.stdin.write(z.tobytes())
    if j%400==399:print('at',f,flush=True)
   assert j==b-a
  finally:p.stdin.close();assert p.wait()==0
  tmp.rename(dst)
 print('ingest',n,fn,dst.stat().st_size,flush=True)
 return fn
def main():
 take(r.iv,'IV_V_OS_R3_F3292-5381.mp4')
 take(r.vi,'VI_R3_1_F5321-6220.mkv')
 versions={n:(r.ranges[n][0],r.ranges[n][4]) for n in range(1,6)}
 versions.update({6:(5382,5534),7:(6221,7012),8:(7013,8272),9:(8273,8856)})
 items={n:[a,b,segment(n,a,b)] for n,(a,b) in versions.items()}
 print(items,flush=True)
 rec={'source':str(hub),'review_sha256':sha(hub/'Showcase_R5.mp4'),'R5':items,'video_files':{p.name:sha(p) for p in src.iterdir() if p.suffix in ['.mkv','.mp4']}}
 (src/'import.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':main()

