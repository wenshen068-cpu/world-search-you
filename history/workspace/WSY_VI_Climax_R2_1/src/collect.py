"""Optional collection of pre-existing film separations. Run with python -B. Never writes to the source project."""
from pathlib import Path
import sys,shutil,hashlib,subprocess as sp
sys.dont_write_bytecode=True
A=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1'
D=Path(__file__).resolve().parents[1]/'assets'
sys.path[:0]=[str(A/'A20_R1/vi'),str(A/'A20_R1')]
import scene as v
def out(z,n):z.save(D/(n+'.png'))
out(v.board(True),'board')
out(v.bar,'bar')
out(v.deck(0),'bed')
for i in range(4):
 for j in range(4):out(v.cabin(i,j),f'm{i}{j}')
 if i!=3:out(v.panels(i).crop((4,33,474,216)),f'obj{i}')
for u in ('claw','dial0'):
 shutil.copyfile(A/f'97/{u}.png',D/f'{u}.png')
z=v.I.open(v.root/'repair_R1_3_43/0006_K1_RGBA.png').convert('RGBA')
v.clear_satellite(z,1)
m=v.I.open(v.P/'art_batch01_v4_1/NAI_0006_K4_run01/v001/K1_star.png').convert('RGBA').getchannel('A')
z.paste(v.N,(522,237,522+m.width,237+m.height),m.filter(v.ImageFilter.MaxFilter(5)))
v.star(z,609,311,49)
print('Actor',z.size)
out(z,'argon')
shutil.copyfile(A/'93/NotoSansMono-Bold.ttf',D/'mono.ttf')
out(v.render(6111,None),'join')
song=A/'93/song.mp3'
assert hashlib.sha256(song.read_bytes()).hexdigest()=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
sp.check_call(['ffmpeg','-y','-v','error','-i',song,'-af',f'atrim=start_sample={5559*1470}:end_sample={6137*1470},asetpts=PTS-STARTPTS','-ar','44100','-ac','2','-c:a','pcm_f32le',D/'song_5559-6136.wav'])

