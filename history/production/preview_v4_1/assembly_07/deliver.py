from localqa import *
P=parts[2][3]
assert sha(V/'r02/source_1.video.mp4')=='c9feb1479686997708135b500b8711fa4fa494552eac549dbaf07d7f1b0d3ce1'
src=sorted((P.parent/'source').glob('*.png'))
print(len(src),'source')
assert len(src)==124
a=np.array([color(cv.imdecode(np.frombuffer(s.read_bytes(),np.uint8),1)) for s in src])
print('source black red',a.sum(0))
def mono(p,a,b):
 return np.frombuffer(ff('-i',p,'-af',f'atrim=start_sample={a}:end_sample={b},asetpts=PTS-STARTPTS','-ac',1,'-ar',44100,'-f','f32le','-'),np.float32)
def sync(a,b):
 assert len(a)==len(b)
 z=cv.matchTemplate(a.reshape(1,-1),b[1470:-1470].reshape(1,-1),cv.TM_CCORR_NORMED).flatten()
 return int(np.argmax(z))-1470,float(z.max())
ref=mono(song,431*1470,555*1470)
print('samples',len(ref),'offset,corr',sync(ref,mono(P,0,124*1470)))
vs,au=meta(P)
print(vs['nb_frames'],vs['avg_frame_rate'],vs['duration'],au['duration_ts'])
assert vs['nb_frames']=='124' and vs['avg_frame_rate']=='30/1' and au['duration_ts']==182280
assert not a.any()
assemble(parts,full)
out=D/(full+'.mp4')
print('joined offset,corr',sync(ref,mono(out,431*1470,555*1470)))
assert all(np.array_equal(a,b) for a,b in zip(readcap(out,124,431),readcap(P,124)))
ff('-ss',str(401/30),'-i',out,'-t',str(184/30),'-c:v','libx264','-crf',12,'-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','context_F0401-0584.mp4')
keys=sorted((P.parent/'keys').rglob('F????.png'))
assert len(keys)==6
with zipfile.ZipFile('I2a_70_6PNG.zip','w') as z:
 for key in keys:
  assert cv.imdecode(np.frombuffer(key.read_bytes(),np.uint8),1).shape[:2]==(720,1280)
  z.write(key,key.name)
 z.write(P.parent/'frames.csv','frames.csv')
print([x.name for x in keys])


