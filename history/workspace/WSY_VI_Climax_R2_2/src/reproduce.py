"""Rebuild the authorised patch only or verify full reproducibility without replacing a frame."""
from package import *
from render import render,scene,save
from multiprocessing import Pool
def verify(f):
 return f,hashlib.sha256(render(scene,f).tobytes()).hexdigest()
def load_ledger(p):
 with p.open('r',encoding='utf-8-sig') as fp:return {int(r[0]):r[-1] for r in list(csv.reader(fp))[1:]}
if __name__=='__main__':
 ids=range(5594,6112)
 if 'verify' in sys.argv:
  target=load_ledger(ROOT/'帧校验.csv')
  with Pool(3) as pool:
   bad=[k for k,h in pool.imap(verify,ids) if target[k]!=h]
  if bad:raise ValueError(bad)
  print('All 518 RGB hashes reproduced')
 else:
  pad()
  orig=ROOT.parent/'WSY_VI_Climax_R2_1/work/rgb'
  ledger=load_ledger(A/'R21_rgb.csv')
  new=[]
  for f in ids:
   frozen=not(5978<=f<=5981 or 6009<=f<=6093)
   if frozen and (orig/f'{f}.png').is_file():
    shutil.copyfile(orig/f'{f}.png',P/f'{f}.png')
   else:new.append(f)
  with Pool(3) as pool:pool.map(save,new)
  for f in ids:
   if not(5978<=f<=5981 or 6009<=f<=6093):
    assert hashlib.sha256(Image.open(P/f'{f}.png').convert('RGB').tobytes()).hexdigest()==ledger[f],f
  print('Frozen RGB ledger OK. Ready to package.')
