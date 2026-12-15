from emit_release import *
def streams(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,duration,nb_frames,start_time,r_frame_rate','-of','json',str(f)]))['streams']
def pcm(f):
 return sha256(sp.check_output(common+['-i',str(f),'-map','0:a','-f','f32le','-'])).hexdigest()
normal=streams(movie);sl=streams(slow)
assert len(sl)==1 and len(normal)==2
assert normal[0]['nb_frames']=='154' and sl[0]['nb_frames']=='292'
assert pcm(movie)==pcm(audio_ref)
ab=I.new('RGB',(3*448,2*362))
stills=(8365,8372,8395)
trail=I.new('RGB',(5*236,2*222))
g=iter(frames(slow,292))
ch={}
touched=[]
for f,(a,b,z) in enumerate(zip(frames(plain,154),frames(rgb,154),frames(movie,154),strict=True),first):
 if f>=8354:
  m=detail(f,b)
  for step in range(4):
   frame=next(g)
   if step==0:
    e=np.mean(cv.absdiff(frame,m))
    assert e<6,(f,e)
    ch[f]=round(e,2)
 if 8360<=f<8414:
  assert np.array_equal(a[:140],b[:140])
  assert np.array_equal(a[:,:512],b[:,:512])
  if f>=8379:
   ink=hair(f)[:,:,3]==255
   assert np.array_equal(a[294:390,985:1017][ink],b[294:390,985:1017][ink])
  if not np.array_equal(a,b):touched.append(f)
 else:assert np.array_equal(a,b)
 if f>=8405:
  x=float(z[336:339,957:960,1].mean())
  print(f,round(x,1))
  assert (x<189 if f<8414 else x>190)
 if f in stills:
  for i,j in enumerate((a,z)):
   tile=I.fromarray(j[207:569,646:1094]) if f<8379 else I.fromarray(j[252:433,860:1084]).resize((448,362),I.Resampling.NEAREST)
   ab.paste(tile,(stills.index(f)*448,362*i))
 if f in [8365,8372,8379,8395,8414]:I.fromarray(z).save(dst/f'Still_{f}.png')
 keys=(8380,8386,8389,8392,8395,8398,8402,8405,8413,8414)
 if f in keys:
  ix=keys.index(f)
  trail.paste(I.fromarray(z[282:393,920:1038]).resize((236,222),I.Resampling.NEAREST),(236*(ix%5),222*(ix//5)))
assert next(g,None) is None
ab.save(dst/'AB.png')
trail.save(dst/'Pin_decoded.png')
report=dict(normal=normal,slow=sl,audio=pcm(movie),emitting_frames=touched,detail_max_mae=max(ch.values()),hair_core_unchanged=True)
print(normal,sl,touched[0],touched[-1],max(ch.values()))
(dst/'verified.json').write_text(json.dumps(report,indent=2),encoding='utf-8')

