from pathlib import Path
import hashlib,json,subprocess as sp,csv,re,os
from PIL import Image
import numpy as np
os.chdir(Path(__file__).resolve().parent)
ref=Path('../ui_58')
def sound(p):
 return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-c:a','copy','-f','hash','-']).decode().strip()
audio=sound('74.mp4')
assert audio==sound(ref/'58.mp4')
for p in (ref/'cache').glob('*.png'):
 assert p.read_bytes()==Path('cache',p.name).read_bytes(),p
table=list(csv.DictReader(Path('frames.csv').open(encoding='utf-8-sig')))
assert len(table)==818 and table==list(csv.DictReader((ref/'frames.csv').open(encoding='utf-8-sig')))
for row in table:
 f=int(row['frame'])
 assert int(row['sample_start'])==1470*f and int(row['sample_end_exclusive'])==1470*(f+1)
 if row['key']:
  with Image.open(row['key']) as im:
   assert im.mode=='RGB' and im.size==(1280,720)
   im.load()
lrc=Path('../../../review_director_brief03/refs/v27.lrc').read_text(encoding='utf-8-sig')
cues=json.loads(Path('cues.json').read_text())
lines=[(int(m)*60+float(t),s) for m,t,s in re.findall(r'^\[(\d+):([\d.]+)\](.*)$',lrc,re.M) if 40<int(m)*60+float(t)<68]
assert len(lines)==len(cues)==8
for (start,line),(phrase,frames) in zip(lines,cues):
 assert phrase==line.strip() and len(phrase.split())==len(frames)
 assert abs(start*30-frames[0])<.51 and sorted(set(frames))==frames
for p in ['pre','post']:
 assert json.loads(Path(p+'.json').read_text())==[0,0]
for p in ['source','decoded']:
 data=json.loads(Path(p+'.json').read_text())
 assert data['max30']<=1 and sum(v['frames'] for v in data['gold_percent'].values())==818
# Run-length of static ticket measured below using canvas geometry and decoded frames.
ranges=[]
with sp.Popen(['ffmpeg','-v','error','-i','74.mp4','-vf','select=between(n\\,582\\,605),crop=492:42:686:592','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE) as dec:
 for f in range(1809,1833):
  a=np.frombuffer(dec.stdout.read(492*42*3),np.uint8).reshape(42,492,3)
  if f==1809:first=a.astype('f')
  ranges.append(float(np.mean(abs(first-a))))
 assert not dec.stdout.read() and dec.wait()==0
assert max(ranges)<6
out=dict(video_sha256=hashlib.sha256(Path('74.mp4').read_bytes()).hexdigest(),audio_identical_to_ui58=audio,identical_cache_png=len(list((ref/'cache').glob('*.png'))),lrc_words=sum(len(t) for _,t in cues),lrc_lines=len(cues),ticket_1809_1832_decoded_max_mae=max(ranges))
print(out)
Path('technical.json').write_text(json.dumps(out,indent=2))
