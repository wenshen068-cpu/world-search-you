"""Recompute the original RGB stream from 87 without importing its working directory."""
from pathlib import Path
import csv,hashlib,sys
sys.dont_write_bytecode=True
# Identical UI and materials have already been copied to 90.
for item in ['base.py','ui.py','ink_i1.py','finish_v4_1.py','F5320.png','pad.png','v27.lrc','bar.png','w4.json','NotoSansMono-Bold.ttf']+[f'dial{i}.png' for i in range(8)]:
 assert Path(item).read_bytes()==(Path('../87')/item).read_bytes()
d={}
exec(compile(Path('../87/scene.py').read_text('utf-8-sig'),'../87/scene.py','exec'),d)
with open('baseline.csv','w',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','sourceRGB_sha256'])
 for f in range(5321,6221):
  b=d['frame'](f)
  if f in sum(d['keys'],[]):
   z=next(Path('../87/keys').glob(f'*/F{f}.png'))
   assert b.tobytes()==d['I'].open(z).tobytes()
  w.writerow([f,hashlib.sha256(b.tobytes()).hexdigest()])

