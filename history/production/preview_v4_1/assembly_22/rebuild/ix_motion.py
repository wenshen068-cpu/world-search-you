"""Check IX motion on the actual A22 export using the source pose indices."""
from pathlib import Path
import subprocess as sp,json,csv,numpy as np
from PIL import Image,ImageDraw,ImageFont
d=Path(__file__).resolve().parents[1]
q=d/'qa'
path=q/'IX_pose_map.json'
if not path.exists():
 ref=Path(json.loads((d/'sources/import.json').read_bytes())['source']).parent/'Revision_R4/notes/ix_poses.json'
 path.write_bytes(ref.read_bytes())
m={int(f):int(p) for f,p in json.loads(path.read_bytes()).items()}
assert list(m)==list(range(8482,8710))
assert all(m[f]==8336 for f in range(8520,8528))
assert all(m[f]==f-295 for f in range(8560,8710))
cmd=['ffmpeg','-v','error','-nostdin','-threads','2','-filter_threads','1','-ss','%.9f'%(8273/30),'-i', str(d/'WSY_A22_I-IX_R5_F0000-8856.mp4'),'-an','-frames:v',str(8710-8273),'-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-']
proc=sp.Popen(cmd,stdout=sp.PIPE)
rois={}; full={}
key=[8490,8500,8510,8520,8540,8545]
wanted=set(key+[m[k] for k in key]+[m[k]+295 for k in key])
for f in range(8273,8710):
 im=np.frombuffer(proc.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3)
 rois[f]=im[292:618,48:397].copy()
 if f in wanted:full[f]=Image.fromarray(im).resize((416,234),Image.Resampling.LANCZOS)
assert proc.wait()==0
def error(f,p):
 dog=rois[p]
 mask=(dog[:,:,0].astype('i')-dog[:,:,2]>63)&(dog[:,:,0]>88)
 n=int(mask.sum())
 if n<250:return (n,None)
 return n,round(float(np.abs(rois[f][mask].astype('i')-dog[mask]).mean()),4)
rows=[]
for f,p in m.items():
 n,e=error(f,p) if p in rois else (0,None)
 rows.append([f,'reverse' if f<8560 else 'play',p,n,e])
with (q/'IX_motion.csv').open('w',encoding='utf-8-sig',newline='') as out:
 c=csv.writer(out);c.writerow(['A22_F','action','reference_F','orange_pixels','RGB_MAE_255']);c.writerows(rows)
for side in ['reverse','play']:
 col=[(r[4],r[0]) for r in rows if r[1]==side and r[4]!=None]
 print(side,len(col),np.mean([r[0] for r in col]),sorted(col)[-6:])
w,h=416,234
board=Image.new('RGB',(3*(w+14)+14,len(key)*(h+46)+14),'#201d30');draw=ImageDraw.Draw(board)
ft=ImageFont.truetype('./inputs/Windows/Fonts/msyh.ttc',18)
for i,k in enumerate(key):
 for j,(f,tag) in enumerate(zip([m[k],k,m[k]+295],['初次播放','回拖','松开后重播'])):
  x=14+j*(w+14);y=14+i*(h+46)
  draw.text((x,y),f'{tag}    ·    F{f:04d}',font=ft,fill='#ffd78f' if j==1 else '#ede9de')
  board.paste(full[f],(x,y+33))
board.save(q/'IX_motion.jpg',quality=96,subsampling=0)

