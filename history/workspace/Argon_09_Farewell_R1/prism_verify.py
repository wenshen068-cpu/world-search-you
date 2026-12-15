from prism_export import *
from hashlib import sha256
def streams(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration,nb_frames,start_time,r_frame_rate','-of','json',str(f)]))['streams']
def pcm(f):
 return sha256(sp.check_output(common+['-i',str(f),'-map','0:a','-f','f32le','-'])).hexdigest()
normal=streams(movie);sl=streams(slow);ab=streams(pair)
assert normal==ab
assert len(sl)==1 and len(normal)==2
assert normal[0]['nb_frames']=='154' and sl[0]['nb_frames']=='332'
assert pcm(movie)==pcm(audio_ref)==pcm(pair)
summary=I.new('RGB',(4*336,4*288))
sheet=I.new('RGB',(3*362,2*280))
keys=(8349,8351,8354,8357,8360,8363,8365,8366,8367,8368,8369,8371,8373,8375,8377,8379)
g=iter(frames(slow,332))
mae=[];pair_err=[];diff=[];aberr=[];detail=[];trace=[]
for f,(a,z,m,j) in enumerate(zip(frames(prior,154),frames(rgb,154),frames(movie,154),frames(pair,154),strict=True),first):
 if f<8349 or f>=8407:assert np.array_equal(z,a)
 else:
  assert np.array_equal(z[:T],a[:T]) and np.array_equal(z[:,:L],a[:,:L])
  if f>=8379:
   solid=hair(f)[:,:,3]==255
   assert np.array_equal(z[294:390,985:1017][solid],a[294:390,985:1017][solid])
  if np.any(z!=a):diff.append(f)
 if f>=8405:
  x=float(m[336:339,957:960,1].mean())
  assert x<(190 if f<8414 else 256)
  if f>=8414:assert x>190
  trace.append(round(x,2))
 if f>=8344:
  roi=closer(f,z)
  for i in range(4):
   d=next(g)
   if i==0:detail.append(float(cv.absdiff(d,roi).mean()))
 mae.append(float(cv.absdiff(z,m).mean()))
 pair_err.append(float(cv.absdiff(a[:,544:1176],j[:,:632]).mean()))
 aberr.append(float(cv.absdiff(z[:,552:1184],j[:,648:]).mean()))
 if f in (8349,8358,8365,8367,8373,8414):
  save(P/f'Still_{f}.png',m)
 if f in keys:
  idx=keys.index(f)
  summary.paste(I.fromarray(m[144:,532:1204]).resize((336,288),I.Resampling.LANCZOS),(336*(idx%4),288*(idx//4)))
 if f in (8358,8365,8370):
  idx=(8358,8365,8370).index(f)
  for row,x in enumerate((a,m)):
   sheet.paste(I.fromarray(x[159:719,504:1228]).resize((362,280),I.Resampling.LANCZOS),(362*idx,280*row))
assert next(g,None) is None
assert max(mae)<4.1 and max(detail)<6.2 and max(pair_err)<4.9 and max(aberr)<4.9
summary.save(P/'Motion.png');sheet.save(P/'Versions.png')
report=dict(normal=normal,slow=sl,comparison=ab,audio_sha256=pcm(movie),changed=diff,unchanged_left_and_clock=True,tail_core_greens=trace,peak_decode_mae=list(map(max,(mae,pair_err,aberr,detail))))
print(normal,sl,report['peak_decode_mae'],diff,trace)
(P/'checked.json').write_text(json.dumps(report,indent=2),encoding='utf8')

