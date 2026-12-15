from assemble import *
import re
src=V/'78'
lrc=song.with_suffix('.lrc').read_text(encoding='utf-8-sig')
expect=[s.strip() for t,s in re.findall(r'^\[(\d+:\d+\.\d+)\](.*)$',lrc,re.M) if '01:49.72'<=t<'02:31.84' and s.strip()]
cues=list(csv.reader((src/'lyrics.csv').open(encoding='utf-8-sig')))[1:]
assert list(dict.fromkeys(r[2] for r in cues))==expect,expect
for s in expect:
 words=[r for r in cues if r[2]==s]
 assert [r[3] for r in words]==s.split()
 print(s,words[0][4],words[-1][7])
print(len(cues))
if (src/'frames.csv').exists():
 rows=list(csv.DictReader((src/'frames.csv').open(encoding='utf-8-sig')))
 assert [int(x['F']) for x in rows]==list(range(3292,4555))
 for r in cues:
  f=int(r[4]);assert rows[f-3292]['word']==r[3],(r,rows[f-3292])
 for s in expect:
  seq=[r for r in rows if r['lyric']==s]
  assert seq and int(seq[-1]['F'])>=int(next(c[7] for c in cues if c[2]==s))
 for f in [4034,4049,4054,4088,4102]:
  print(f,rows[f-3292]['hair_deg'])
