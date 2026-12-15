from pathlib import Path
import sys,importlib.util as il,hashlib,shutil
D=Path(__file__).resolve().parent
cache=D/'local'; cache.mkdir(exist_ok=True)
sys.path[:0]=[str(D.parent/'A21_memory'),str(D.parents[2]/'review_I1_art_v4_1'),str(D.parents[1])]
from PIL import Image
r=D.parent/'A21_memory_R2'/'late'/'scene.py'
src=r.read_bytes()
spec=il.spec_from_file_location('forever9',r); module=il.module_from_spec(spec);spec.loader.exec_module(module)
for f in range(8273,8360):
 a=Image.new('RGBA',(1280,720));module.foreground(a,f);a=a.crop((0,230,536,677));a.save(cache/f'p{f}.png')
(cache/'pup_sha.txt').write_text(hashlib.sha256(src).hexdigest())
print('pup',flush=True)
import test_open as op,art
for j in range(35,74):
 q=art.planet(j)
 q.save(cache/f'g{j}.png')
 op.title_layer(j).save(cache/f't{j}.png')
print('done')