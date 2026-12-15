from pathlib import Path
from PIL import Image
import json
total=0
for f in sorted(Path('raw').glob('*.json')):
 d=json.loads(f.read_text('utf8'))
 total+=d['anlas_delta']
 i=Image.open(d['files'][0])
 i.load()
 assert i.size==(832,1216)
 a=i.getchannel('A') if 'A' in i.mode else None
 print(d['tag'],i.mode, a.getbbox() if a else '', round(a.histogram()[0]/(832*1216),3) if a else '')
print('Anlas',total)
