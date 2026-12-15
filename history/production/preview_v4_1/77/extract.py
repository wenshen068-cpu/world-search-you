import sys,json,subprocess as sp
from pathlib import Path
sys.path.insert(0,'../../..')
from production.runtime_v41.dial import at,vectors
from PIL import Image
poses=[(at(f,center=(751,317),radius=256,shoulder=(309,0)),dict(vacancy="vac",arcClip="arc")) for f in range(3650,3699)]
Path('dial.json').write_text(json.dumps(dict(enumerate(vectors(poses),3650))))
Path('registration.json').write_text(json.dumps([a for a,_ in poses],indent=2))
sp.run(['node','extract.cjs'],check=True)
for f in range(3650,3699):
 p='cache/d%d.png'%f
 im=Image.open(p).resize((1280,720),Image.Resampling.LANCZOS)
 print(f,im.getbbox())
 im.save(p)
