from build import *
from PIL import ImageDraw
def inputs():
 items=[vi_src,AS/'board.png',AS/'mono.ttf',AS.parent/'work/rgb/6220.png',AS.parent/'src/press.py',AS.parent/'src/old_self.py',memory,viii,VROOT/'96/cache/window.png',VROOT.parent/'runtime_v41/playback/__init__.py']
 items.extend(S91/i for i in ['song.mp3','lyrics.csv','bar.png','scene.py','base.py','common.py','finish_v4_1.py','pairs.py','knock.py','NotoSansMono-Bold.ttf','w4.json','dialmap.json','shots_manifest_prod.json','cache/portrait.png','cache/d6869.png','cache/window.png'])
 items.extend(Path('./inputs/Windows/Fonts')/n for n in ['impact.ttf','georgiab.ttf','bahnschrift.ttf','consolab.ttf','ariblk.ttf','rockeb.ttf'])
 with open('inputs.csv','w',newline='',encoding='utf-8-sig') as fp:
  w=csv.writer(fp);w.writerow(['path','bytes','sha256'])
  for p in items:
   if not p.is_file():print('check path',p);continue
   with p.open('rb') as stream:w.writerow([p,p.stat().st_size,hashlib.file_digest(stream,'sha256').hexdigest()])
 (ROOT/'lyrics.csv').write_bytes((S91/'lyrics.csv').read_bytes())
def sheet():
 frames=[6318,6371,6465,6669,6719,6878]
 atlas=I.new('RGB',(3840,1440),N)
 for i,f in enumerate(frames):
  z=I.open(str(f)+'.png')
  atlas.paste(z,(1280*(i%3),720*(i//3)))
 atlas.save('VII_Miniature_R1_Selection.png')
 atlas.resize((1152,432),I.Resampling.LANCZOS).save('selection.jpg',quality=92)
def starproof():
 atlas=I.new('RGB',(1200,330),N);d=ImageDraw.Draw(atlas)
 for i,z in enumerate(decode(memory,122,13)):
  if i==1:continue
  j=i-(i>1);x=j%6*200;y=j//6*165
  im=I.fromarray(z).crop((352,352,452,422)).resize((200,140),I.Resampling.NEAREST)
  atlas.paste(im,(x,y));d.text((x+6,y+142),str(6622+i),W)
 atlas.save('wear.png')
if __name__=='__main__':
 inputs();starproof();sheet()


