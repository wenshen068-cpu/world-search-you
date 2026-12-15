from pack import *
files=[OUT,OUT.with_suffix('.csv'),D/'HANDOFF.md']
for n in RUN:
 if n!=7:files.extend([part(n),PARTS/f'{n:02}.jsonl'])
for sub in ('','sill','dish','late','check'):
 for p in (D/sub).rglob('*') if sub else D.iterdir():
  if p.is_file() and p not in files and p.suffix.lower() in ('.py','.png','.jpg','.json','.csv','.mp4','.md') and not p.stem.startswith(('test','trial','look','temp','tmp','rendering')):files.append(p)
(D/'SHA256.txt').write_text(''.join(sha(p)+'  '+p.relative_to(D).as_posix()+'\n' for p in files))
for line in (D/'SHA256.txt').read_text().splitlines():
 digest,rel=line.split('  ',1)
 assert digest==sha(D/rel)
print(len(files),sha(OUT))
