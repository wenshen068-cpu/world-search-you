import sys,json,subprocess as sp
from pathlib import Path
sys.path.insert(0,'../../..')
from production.runtime_v41.dial import at,vectors
from PIL import Image
poses=[(at(f,center=(808,322),radius=251),dict(arcClip="arc")) for f in range(5210,5259)]
Path('dial.json').write_text(json.dumps(dict(enumerate(vectors(poses),5210))))
Path('registration.json').write_text(json.dumps([a for a,_ in poses],indent=2))
sp.run(['node','extract.cjs'],check=True)
for f in range(5210,5259):
 p='cache/d%d.png'%f
 im=Image.open(p).resize((1280,720),Image.Resampling.LANCZOS)
 print(f,im.getbbox())
 im.save(p)
