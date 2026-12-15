from wbase import *
import hashlib,wave
FULL=ROOT/'media/WSY_W1W7_R1_I-IX.mp4'
AB=ROOT/'media/WSY_A23_vs_W1W7_R1.mp4'
SEGS=[(1439,1528,'WOBBLY'),(1557,1633,'PERFECT   /   TABLE'),(1970,2110,'REVERSE   /   SEARCHING'),(2654,2676,'BLUEPOINT'),(3217,3283,'MEDIUM RARE INSIDE'),(3630,3676,'PERFECT   /   FLOWER'),(3839,3881,'WARMTH'),(4041,4099,'PERFECT   /   HUMAN'),(4150,4221,'SEARCHING   /   PAPER'),(4278,4446,'AGENTS   /   PAPER JAM'),(4692,4849,'SWITCH MODEL'),(4914,4967,'DOPE'),(5006,5117,'STAY'),(5311,5365,'LOVE'),(6094,6126,'MY OLD SELF'),(6310,6339,'A BUCKET OF LOVE'),(6461,6541,'EMPTY   /   FILLED UP'),(6671,6945,'PIECES   /   LOVE   /   EVOLVED'),(7347,7396,'PERFECT   /   FLOWER'),(7553,7605,'WARMTH'),(7758,7981,'HUMAN   /   SEARCH   /   Ar')]
def header(idx,a,b,name):
 im=I.new('RGB',(1920,60),'#141832')
 d=ID.Draw(im)
 for x,s,t,c in [(0,'A23','ORIGINAL','#b6a4e2'),(960,'R1','W1 - W7','#ffc667')]:
  d.rectangle((x+16,10,x+86,48),c)
  d.text((x+51,27),s,'#151a32',font('NotoSansMono-Bold.ttf',26),anchor='mm')
  d.text((x+107,28),t,'#f7f3ed',font('NotoSansMono-Bold.ttf',24),anchor='lm')
  d.text((x+936,29),name if x else f'F{a:04} - F{b:04}',c,font('NotoSansMono-Bold.ttf',22),anchor='rm')
  d.line((x,58,x+959,58),c,3)
 return sp.check_output(ff(['-f','rawvideo','-pix_fmt','rgb24','-s','1920x60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-f','rawvideo','-']),input=im.tobytes())
def compare():
 snd=np.frombuffer(sp.check_output(ff(['-i',BASE,'-map','0:a','-f','s16le','-'])),dtype='<i2').reshape((-1,2))
 dest=ROOT/'work/selects.wav';notes=['start,first_frame,last_frame,subject']
 total=0
 with wave.open(str(dest),'wb') as out:
  out.setnchannels(2);out.setsampwidth(2);out.setframerate(44100)
  for a,b,name in SEGS:
   block=snd[a*1470:(b+1)*1470].copy()
   ramp=np.linspace(0,1,220)[:,None]
   block[:220]=(block[:220]*ramp).astype('int16')
   block[-220:]=(block[-220:]*ramp[::-1]).astype('int16')
   out.writeframes(block.tobytes())
   notes.append(f'{total/30:.3f},{a},{b},{name}')
   total+=b-a+1
 (ROOT/'qa/comparison.csv').write_text('\n'.join(notes))
 enc=sp.Popen(ff(['-f','rawvideo','-pix_fmt','yuv420p','-s','1920x600','-r',30,'-i','-','-i',dest,'-map','0:v','-map','1:a','-c:v','libx264','-crf','13','-preset','veryfast','-threads',5,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','288k','-movflags','+faststart','-video_track_timescale','44100','-movie_timescale','44100',AB]),stdin=sp.PIPE)
 try:
  for i,(a,b,name) in enumerate(SEGS):
   h=header(i,a,b,name);ht=1920*60;pix=1920*540
   seek=['-ss',f'{a/30:.8f}','-threads','2','-i']
   with sp.Popen(ff([*seek,BASE,*seek,FULL,'-filter_complex_threads',2,'-filter_complex','[0:v][1:v]hstack=inputs=2,scale=1920:540:flags=lanczos[v]','-map','[v]','-frames:v',b-a+1,'-threads',1,'-pix_fmt','yuv420p','-f','rawvideo','-']),stdout=sp.PIPE) as proc:
    for j in range(a,b+1):
     data=proc.stdout.read(pix*3//2)
     assert len(data)==pix*3//2
     enc.stdin.write(b''.join([h[:ht],data[:pix],h[ht:ht*5//4],data[pix:pix*5//4],h[ht*5//4:],data[pix*5//4:]]))
    assert proc.wait()==0
   print(a,b,name,flush=True)
 finally:enc.stdin.close()
 assert enc.wait()==0
 print('A/B',total,'frames')
def board():
 shots=[(2067,'SEARCHING'),(3267,'INSIDE'),(4316,'PAPER FEED'),(5031,'STAY'),(5093,'LAYERS'),(6116,'OLD SELF'),(6835,'LOVE'),(6891,'EVOLVED'),(7897,'Ar')]
 cap=cv.VideoCapture(str(FULL))
 im=I.new('RGB',(1968,1254),'#141832');d=ID.Draw(im)
 for i,(f,title) in enumerate(shots):
  cap.set(1,f);z=cap.read()[1]
  x=12+(i%3)*652;y=10+(i//3)*416
  d.text((x+8,y+18),f'{i+1:02}   /   {title}','#ffcb72',font('NotoSansMono-Bold.ttf',23),anchor='lm')
  d.text((x+633,y+18),f'{f//1800:02d}:{f//30%60:02d}.{int((f%30)/.3):02d}   F{f:04d}','#e8dcfa',font('NotoSansMono-Bold.ttf',20),anchor='rm')
  im.paste(I.fromarray(cv.resize(z[:,:,::-1],(640,360),interpolation=cv.INTER_AREA)),(x,y+40))
 im.save(ROOT/'qa/Selected_frames.jpg',quality=94,subsampling=0)
 im.resize((1152,734),I.Resampling.LANCZOS).save(ROOT/'qa/contact.jpg',quality=92)
if __name__=='__main__':
 board()
 compare()

