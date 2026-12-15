from pack import *
files=[OUT,OUT.with_suffix('.csv'),D/'HANDOFF.md',D/'ARCHIVE_09_F8273-8426.zip']
for n in RUN:
 if n!=7:files.extend([part(n),PARTS/f'{n:02}.jsonl'])
for sub in ('','card','dish','sill','late','check'):
 for p in (D/sub).iterdir():
  if p.is_file() and (p.suffix=='.py' or sub and p.suffix in ('.md','.csv','.jpg','.json','.png') and not p.stem.startswith('trial')):files.append(p)
files.extend([D/'card/check/V8_warm_alpha_1to1.png',D/'card/check/press.png',D/'dish/check/contact2.png',D/'dish/check/contact3.png'])
(D/'SHA256.txt').write_text(''.join(sha(p)+'  '+p.relative_to(D).as_posix()+'\n' for p in files))
print(len(files))
