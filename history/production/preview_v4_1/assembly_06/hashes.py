from assemble import *
from collections import Counter
for i,folder in enumerate(['r2_57','r2b_58','r2_59'],6):
 p=parts[i][3]
 ref={x.name:x for x in (V/folder/'keys').rglob('F????.png')}
 fs=list((p.parent/'keys').rglob('F????.png'))
 diff=sorted(x.stem for x in fs if x.name not in ref or sha(x)!=sha(ref[x.name]))
 print(folder,len(fs),'changed keys',diff)
for n in [new,full]:
 j=json.loads((D/(n+'_sources.json')).read_text())
 assert all(sha(root/t['source'])==t['sha256'] for t in j['segments'])
 assert sha(D/(n+'.mp4'))==j['output']
 print(n,j['output'])
