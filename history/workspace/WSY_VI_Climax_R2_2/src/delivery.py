"""Local delivery receipts. Does not write outside R2.2."""
from package import *
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
def receipts():
 data=json.loads((ROOT/'delta_R2_1_to_R2_2.json').read_text(encoding='utf8'))
 assert data['RGB_R22_ledger_sha256']==sha(ROOT/'帧校验.csv')
 assert all(sha(M/name)==s['sha256'] for name,s in data['audio_and_video'].items() if name.endswith(('.mkv','.mp4')))
 assert len(list(P.glob('*.png')))==578 and len(list(D.glob('*/*.png')))==96
 song=OLD.parent.parent/'93/song.mp3'
 proof={'rgb_ledger':sha(ROOT/'帧校验.csv'),'size':[1280,720],'contact_labels_outside':True}
 if song.exists():
  assert sha(song)=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
  def pcm(*cmd):
   return sp.check_output(['ffmpeg','-v','error',*map(str,cmd),'-ac','2','-ar','44100','-f','f32le','-'])
  master=pcm('-i',song,'-af',f'atrim=start_sample={5559*1470}:end_sample={6137*1470}')
  assert master==pcm('-i',SONG)
  proof.update(song_sha256=sha(song),wav_matches_song_float32=True,samples_per_channel=len(master)//8)
 with (ROOT/'impacts_beat_sync.csv').open(encoding='utf-8-sig') as fp:
  rows=list(csv.reader(fp))
  assert [int(r[0]) for r in rows[1:]]==list(range(6009,6095))
  assert all(len(r)==len(rows[0]) for r in rows)
  proof.update(beat_rows=len(rows)-1)
 sh=Image.open(ROOT/'review/impacts_F6009-6095_all.png').convert('RGB')
 assert sh.size==(2978,4873)
 for i,k in enumerate(range(6009,6096)):
  x=14+i%6*494;y=104+i//6*319
  expected=Image.open(P/f'{k}.png').convert('RGB').resize((480,270),Image.Resampling.LANCZOS)
  assert sh.crop((x,y,x+480,y+270)).tobytes()==expected.tobytes(),k
 proof.update(contact_87_tiles_RGB_match=True)
 (ROOT/'receipts.json').write_text(json.dumps(proof,indent=2),encoding='utf8')
 print(proof)
 zpath=ROOT/'VI_R2_2_SOURCE.zip'
 with ZipFile(zpath,'w',ZIP_DEFLATED,compresslevel=4) as z:
  for p in sorted([*ROOT.glob('src/*.py'),*A.rglob('*'),*ROOT.glob('*.md'),*ROOT.glob('*.csv'),*ROOT.glob('*.json'),ROOT/'requirements.txt']):
   if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
 with ZipFile(zpath) as z:assert z.testzip() is None
 paths=sorted([p for p in ROOT.rglob('*') if p.is_file() and 'work' not in p.relative_to(ROOT).parts and p.name!='SHA256SUMS.txt'])
 with (ROOT/'SHA256SUMS.txt').open('w',encoding='utf-8') as out:
  for p in paths:out.write(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n')
 print('Receipt count',len(paths),'source archive',zpath.stat().st_size)
if __name__=='__main__':receipts()

