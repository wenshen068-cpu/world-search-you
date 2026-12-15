import importlib.util,os,hashlib,json
from pathlib import Path
import render
spec=importlib.util.spec_from_file_location('original','../82/render.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
assert Path.cwd()==render.D
def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
out={f:digest(r.frame(f)) for f in range(3292,4555) if not 3907<=f<=4112 and (f<4247 or f>=4429)}
Path('baseline.json').write_text(json.dumps(out))
