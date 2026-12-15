from r4 import *
from verify import full_audio
from PIL import ImageDraw
def check():
 stats={}
 song=full_audio(S91/'song.mp3')
 for name,lo,hi in targets4:
  src=R4/(name+'.mp4')
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(src)]))['streams']
  v,aud=info;n=hi-lo+1
  assert (v['width'],v['height'],v['r_frame_rate'],v['pix_fmt'],int(v['nb_frames']))==(1280,720,'30/1','yuv420p',n)
  yr=full_audio(src);a0=lo*1470;a1=(hi+1)*1470
  assert aud['sample_rate']=='44100' and aud['channels']==2 and int(aud['duration_ts'])==a1-a0 and len(yr)>=a1-a0
  cor=[float(np.corrcoef(yr[:a1-a0,i],song[a0:a1,i])[0,1]) for i in (0,1)]
  assert min(cor)>.98
  last=None;motion={};jumps=[];luma=[];std=[];count=0
  if lo==6221:prevstream=iter(decode(ROOT/'Gesture_R3/VII_R3_F6221-7012.mp4',0,792))
  for f,z in enumerate(decode(src,0,n),lo):
   count+=1
   if lo==6221:
    was=next(prevstream)
    if f<6845 or f>=7010:motion[f]=float(cv.absdiff(was,z).mean())
   mini=cv.cvtColor(cv.resize(z,(320,180),interpolation=cv.INTER_AREA),cv.COLOR_RGB2GRAY)
   luma.append(float(mini.mean()));std.append(float(mini.std()))
   if last is not None:jumps.append((float(cv.absdiff(last,mini).mean()),f))
   last=mini
   if lo==6818 and f in (6869,6927,6980,7012):
    I.fromarray(z).save(R4/f'decode{f}.png')
  if lo==6221:assert next(prevstream,None)==None
  assert count==n and min(std)>12
  stats[name]=dict(frames=count,samples=a1-a0,padding=len(yr)-(a1-a0),audio_range=[a0,a1],correlation=cor,jumps=sorted(jumps,reverse=True)[:8],luma=[min(luma),max(luma)],min_std=min(std),max_R3_preserved_mad=max(motion.values(),default=None),hash=digest(src.read_bytes()))
  print(name,count,cor,flush=True)
 mid=I.open(R4/'F6869.png').crop((431,113,849,591))
 for f in (6878,6894,6927,6950):
  assert I.open(R4/f'F{f}.png').crop((431,113,849,591)).tobytes()==mid.tobytes()
 (R4/'check.json').write_text(json.dumps(stats,indent=2))
def inspect4():
 groups={'locking':list(range(6854,6870)),'window':[6960,6963,6966,6969,6972,6975,6978,6981,6984,6987,6990,6993,6996,6999,7002,7005,7009,7012,7013,7017],'scene':[6824,6842,6845,6851,6869,6879,6895,6905,6918,6937,6960,7000]}
 ims={key:I.new('RGB',(1280,len(fs)//4*180),N) for key,fs in groups.items()}
 for f,z in enumerate(decode(R4/'Merge_R4_F6818-7050.mp4',0,233),6818):
  for key,fs in groups.items():
   if f not in fs:continue
   im=I.fromarray(cv.resize(z,(320,180),interpolation=cv.INTER_AREA));d=ImageDraw.Draw(im);d.rectangle((0,0,30,14),N);d.text((2,1),str(f),W)
   i=fs.index(f);ims[key].paste(im,(i%4*320,i//4*180))
 for key,im in ims.items():im.save(R4/(key+'.jpg'),quality=96)
if __name__=='__main__':inspect4();check()
