from star_signal import *
from emit_release import frames, common
from hashlib import sha256
prev=root/'09_Prism_RGB.mkv'
audio_ref=root/'09_Prism.mp4'
rgb=dest/'09_Star_RGB.mkv'
movie=dest/'09_Star.mp4'
slow=dest/'09_Star_detail_4x.mp4'
pair=dest/'09_Star_compare.mp4'
opts=['-c:v','libx264','-preset','fast','-crf','9','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-r','30','-threads','4','-movflags','+faststart','-movie_timescale','44100','-video_track_timescale','44100']
filt='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
pix=['-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','pipe:0']
def real(f):
 return render(f)
def closeup(z):return cv.resize(z[252:432,812:1132],(1280,720),interpolation=cv.INTER_NEAREST)
def joined(a,z):return cv.resize(np.hstack([a[157:517,812:1132],z[157:517,812:1132]]),(1280,720),interpolation=cv.INTER_LANCZOS4)
def encode():
 p=sp.Popen(common+pix+['-c:v','libx264rgb','-preset','ultrafast','-crf','0','-threads','3',str(rgb)],stdin=sp.PIPE)
 # Change only the small area occupied by the brooch, and leave the existing lock in the original plate.
 try:
  for f,z in enumerate(frames(prev,154),first):
   if 8380<=f<8414:
    u=real(f)
    z=z.copy()
    z[241:433,862:989]=u[241:433,862:989]
   p.stdin.write(z.tobytes())
 finally:p.stdin.close();assert p.wait()==0
 print('lossless written',flush=True)
 sp.run(common+['-i',str(rgb),'-i',str(audio_ref),'-map','0:v:0','-map','1:a:0','-c:a','copy','-vf','setpts=N/(30*TB),'+filt]+opts+[str(movie)],check=True)
 print('movie written',flush=True)
 p=sp.Popen(common+pix+['-vf',filt+',settb=1/30,setpts=N*4,tpad=stop_mode=clone:stop=3,fps=30','-frames:v','220','-an']+opts+[str(slow)],stdin=sp.PIPE)
 j=sp.Popen(common+pix+['-i',str(audio_ref),'-map','0:v:0','-map','1:a:0','-c:a','copy','-vf',filt]+opts+[str(pair)],stdin=sp.PIPE)
 try:
  for f,(a,z) in enumerate(zip(frames(prev,154),frames(rgb,154),strict=True),first):
   j.stdin.write(joined(a,z).tobytes())
   if f>=8372:p.stdin.write(closeup(z).tobytes())
 finally:
  p.stdin.close();j.stdin.close();assert p.wait()==0 and j.wait()==0
 print('all written',flush=True)
def streams(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration,nb_frames,start_time,r_frame_rate','-of','json',str(f)]))['streams']
def pcm(f):
 return sha256(sp.check_output(common+['-i',str(f),'-map','0:a','-f','f32le','-'])).hexdigest()
def check():
 n=streams(movie);sl=streams(slow)
 assert n==streams(pair) and n==streams(audio_ref)
 assert sl[0]['nb_frames']=='220' and len(sl)==1
 assert pcm(movie)==pcm(pair)==pcm(audio_ref)
 assert all(np.array_equal(full,alpha_pin(f)) for f in range(8380,8391))
 assert all(np.all(alpha_pin(f+1)<=alpha_pin(f)) for f in range(8390,8414))
 keys=[8379,8382,8384,8386,8388,8390,8393,8397,8401,8405,8409,8412]
 board=I.new('RGB',(6*208,2*188))
 ab=I.new('RGB',(5*240,2*218))
 sub=[8384,8388,8397,8404,8409]
 m1=[];m2=[];m3=[];changed=[];intensity={};lastfew={}
 g=iter(frames(slow,220))
 for f,(a,z,m,j) in enumerate(zip(frames(prev,154),frames(rgb,154),frames(movie,154),frames(pair,154),strict=True),first):
  delta=cv.absdiff(a,z)
  if delta.any():changed.append(f)
  delta[241:433,862:989]=0
  assert not delta.any()
  if f<8380 or f>=8414:assert np.array_equal(a,z)
  m1.append(float(cv.absdiff(z,m).mean()))
  m2.append(float(cv.absdiff(joined(a,z),j).mean()))
  if f>=8372:
   roi=closeup(z)
   for _ in range(4):m3.append(float(cv.absdiff(roi,next(g)).mean()))
  if f in keys:
   i=keys.index(f);board.paste(I.fromarray(m[293:387,912:1016]).resize((208,188),I.Resampling.NEAREST),(208*(i%6),188*(i//6)))
  if f in sub:
   i=sub.index(f)
   for r,xx in enumerate((a,m)):
    ab.paste(I.fromarray(xx[286:395,903:1023]).resize((240,218),I.Resampling.NEAREST),(240*i,218*r))
  if 8379<=f<=8391:intensity[f]=round(float(m[332:343,953:964].mean()),2)
  if 8409<=f<=8414:lastfew[f]=round(float(m[336:339,957:960,1].mean()),1)
  if f in [8384,8388,8397,8414]:save(dest/f'frame_{f}.png',m)
 assert next(g,None) is None
 assert intensity[8384]<intensity[8379]-40 and intensity[8388]>intensity[8384]+50
 assert all(lastfew[f+1]>lastfew[f] for f in range(8409,8414))
 assert max(m1)<4 and max(m2)<5.5 and max(m3)<5.5
 print(n,sl,changed,flush=True)
 print(intensity,lastfew,max(m1),max(m2),max(m3),flush=True)
 board.save(dest/'Timing.png');ab.save(dest/'Star_AB.png')
 (dest/'checks.json').write_text(json.dumps(dict(main=n,slow=sl,identical_audio_sha256=pcm(movie),changed=changed,core_rgb_mean=intensity,final_green=lastfew,first_loss_frame=8391,peak_decode_mae=[max(m1),max(m2),max(m3)]),indent=2),'utf-8')
if __name__=='__main__':
 encode()
 check()

