import json,zipfile
from pathlib import Path
d=Path('EFK_03')
rs=[json.loads(f.read_text('utf8')) for f in sorted(d.glob('*.json'))]
assert len(rs)==2 and sum(x['anlas_delta'] for x in rs)==30
with zipfile.ZipFile(d/'Etching.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(d/'Fusion.png')
 for path in sorted({a['path'] for r in rs for a in r['refs']}):z.write(path)
 for r in rs:
  for k in ('anlas_before','anlas_after'):r.pop(k,None)
  f=Path(r['files'][0])
  z.write(f)
  z.writestr(f.with_suffix('.json').as_posix(),json.dumps(r,indent=2))
with zipfile.ZipFile(d/'Etching.zip') as z:assert z.testzip()==None;print(z.namelist())


