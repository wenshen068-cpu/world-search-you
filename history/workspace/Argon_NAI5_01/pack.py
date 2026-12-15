from pathlib import Path
import json,zipfile,hashlib
out=Path('Argon_NAI5_Assets.zip')
records=[json.loads(f.read_text(encoding='utf8')) for f in sorted(Path('raw').glob('*.json'))]
assert len(records)==18 and sum(d['anlas_delta'] for d in records)==100
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for name in ['P1.jpg','Portraits.png','Turn.png','Figure.png','Expression.png','Select.jpg','README.md']:z.write(name)
 for d in records:
  f=Path(d['files'][0])
  z.write(f)
  for k in ['anlas_before','anlas_after']:d.pop(k)
  d['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
  data=json.dumps(d,indent=2,ensure_ascii=False)
  assert 'pst-' not in data
  z.writestr('raw/'+f.stem+'.json',data)
with zipfile.ZipFile(out) as z:assert not z.testzip();print(len(z.namelist()),out.stat().st_size)
