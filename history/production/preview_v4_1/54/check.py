from build import *
from scipy.signal import correlate
ff=['ffmpeg','-v','error','-xerror']
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_frames','-show_entries','frame=media_type,pts_time:stream=codec_name,duration,start_time,nb_frames,sample_rate,channels,r_frame_rate,width,height','-of','json','54.mp4']))
v,a=info['streams']
assert (v['width'],v['height'],v['r_frame_rate'],a['sample_rate'],a['channels'])==(1280,720,'30/1','44100',2)
assert all(float(s['duration'])==7 and float(s['start_time'])==0 for s in [v,a])
pts=[float(r['pts_time']) for r in info.pop('frames') if r['media_type']=='video']
assert len(pts)==210 and max(abs(i/30-t) for i,t in enumerate(pts))<1e-6
rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
assert len(rows)==210
sel=[842,847,860,862,887,928,945,946,957,963,964,981,982,985,987,990,992,997,999,1014,1015,1027,1040,1051]
sheet=Image.new('RGB',(4*400,6*253),N)
seam=Image.new('RGB',(1050,310),N)
ref=paper.copy();A=Image.open(art/'A_hover.png').resize((640,512),Image.Resampling.LANCZOS)
assert np.where(np.asarray(A)[51,:,3]>=128)[0][-1]+285==887
prep(ref);line(636,267,900,267,N,3);line(900,267,900,447,N,3);ref.paste(A,(285,216),A);arrow(900,267)
seam.paste(ref.crop((515,184,1040,464)),(0,30))
prep(seam);label(9,5,'F0841 / A  (layout proxy)',18,P);label(534,5,'F0842 / B  (decoded)',18,P)
errors=[];hold=[];fixed=[];decoded_hold=[]
with sp.Popen(ff+['-i','54.mp4','-an','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as pipe:
 for i,r in enumerate(rows):
  f=842+i;src,row=frame(f)
  assert {k:str(v) for k,v in row.items()}==r
  assert (row['grip']==6)==(946<=f<=998)
  if row['grip']==6:assert (row['arrow_x'],row['arrow_y'])==(row['card6_x']+264,row['card6_y'])
  dec=Image.frombytes('RGB',(1280,720),pipe.stdout.read(1280*720*3))
  errors.append(float(np.abs(np.asarray(src,dtype='int16')[::3,::3]-np.asarray(dec)[::3,::3]).mean()))
  if f in [842,1051]:assert src.tobytes()==Image.open(f'F{f:04}.png').tobytes()
  if f==842:seam.paste(dec.crop((515,184,1040,464)),(525,30))
  if 963<=f<=982:hold.append(src.tobytes())
  if 964<=f<=981:decoded_hold.append(np.array(dec.crop((540,220,890,430)),dtype='int16'))
  if f>=999:fixed.append(hashlib.sha256(src.crop((676,295,941,398)).tobytes()).hexdigest())
  if f in sel:
   j=sel.index(f);u=j%4*400;w=j//4*253
   sheet.paste(dec.resize((400,225),Image.Resampling.LANCZOS),(u,w+28));prep(sheet);label(u+9,w+4,f'F{f:04}   '+r['phase'],17,P)
 assert not pipe.stdout.read() and pipe.wait()==0
assert hold[0]!=hold[1] and len(set(hold[1:-1]))==1 and hold[-1]!=hold[-2]
assert len(set(fixed))==1 and max(errors)<4
assert [int(r['F']) for r in rows if r['A02']=='1']==list(range(860,1041))
assert [int(r['F']) for r in rows if r['pin_x']]==list(range(1015,1052))
assert [next(int(r['F']) for r in rows if int(r['archived'])==i) for i in range(1,6)]==[862,882,902,922,942]
assert all(rows[f-842]['card6_x']=='556' for f in range(982,992))
cap=[frame(f)[0].crop((760,192,864,285)).tobytes() for f in range(1026,1052)]
assert cap[0]!=cap[1] and len(set(cap[1:]))==1
sheet.save('look.png');seam.save('seam.png')
def pcm(fn):
 return np.frombuffer(sp.check_output(ff+['-i',str(fn),'-vn','-f','f32le','-']),'float32').reshape(-1,2)
original=pcm(song)[842*1470:1052*1470].astype(float)
raw=pcm('54.mp4');out=raw[:len(original)].astype(float)
assert len(out)==308700
lags=[int(correlate(x,y,method='fft').argmax()+1-len(y)) for x,y in zip(out.T,original.T)]
corr=[float(np.corrcoef(x,y)[0,1]) for x,y in zip(out.T,original.T)]
assert lags==[0,0] and min(corr)>.99
info.update(samples=[842*1470,1052*1470],decoded_pcm_frames=len(raw),lag=lags,corr=corr,max_sampled_rgb_mae=max(errors),hold_roi_max_mae=max(float(abs(x-decoded_hold[0]).mean()) for x in decoded_hold),movie_sha256=hashlib.sha256(Path('54.mp4').read_bytes()).hexdigest())
Path('check.json').write_text(json.dumps(info,indent=2))
print(info)

sp.check_call(ff+['-y','-i','54.mp4','-vf',"select='eq(n,103)+eq(n,163)+eq(n,184)+eq(n,185)',crop=560:240:672:132,tile=2x2",'-frames:v','1','detail.png'])
