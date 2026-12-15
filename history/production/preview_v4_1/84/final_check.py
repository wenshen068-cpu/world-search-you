from pathlib import Path
import json,hashlib,csv
def read(p):return json.loads(Path(p+'.json').read_text())
def rows(p):return list(csv.DictReader(open(p+'.csv',encoding='utf-8-sig')))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha('../82/82.mp4')=='c1798b91c4dfbe6fd8f5193b9af38d6bf543be6457538f306b74fa756614d25f'
for p in ['base.py','finish_v4_1.py','ink_i1.py','side.png','lyrics.csv','song.mp3','v27.lrc','keys/IV-j/F4554.png',*(str(p) for p in Path('cache').glob('*.png'))]:
 assert sha(p)==sha('../82/'+p)
s=read('compare');a=read('audit');c=read('checks')
assert sha('84.mp4')==a['video']==read('probe')['sha256']
assert len(a['keys'])==66 and len(rows('sync'))==44
assert all(int(t['lag'])==0 for t in rows('sync'))
assert c['freeze_source_unique']==c['freeze_decoded_unique']==1
assert not any(v[1] for v in read('comb_check').values())
assert all(int(t['me_gap'])>=16 and all(int(t[k] or 1)>0 for k in ['ruler_gap','match_gap','vertical_gap']) for t in rows('type'))
assert len(rows('type'))==70 and min(int(t['clearance'] or 999) for t in rows('crown'))>=1
assert len(rows('frames'))==len(rows('../82/frames'))==1263
for t,u in zip(rows('frames'),rows('../82/frames')):
 if 3994<=int(t['F'])<=4020:t.pop('hair_deg');u.pop('hair_deg')
 assert t==u
for k in ['pre','post']:
 d=read(k);assert d['black']==d['red']==0 and d['max30']==1 and d['hold_peak']==0
 print(k,max(float(r['wide_pct']) for r in rows(k)),max(v[1] for v in d['gold'].values()),d['events'])
print('min correlation',min(float(t['corr']) for t in rows('sync')))
print(a['video'],a['decoder_samples'])
print('OK')

