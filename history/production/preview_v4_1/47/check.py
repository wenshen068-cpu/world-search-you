from build import *
import cv2
cv2.setNumThreads(1)
canvas=Image.new('RGB',(1280,6*240))
for name,a,b,draw,events in shots:
 out=name+'.mp4'
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_frames','-show_entries','frame=media_type,pts,nb_samples:stream=codec_name,width,height,avg_frame_rate,time_base,start_pts,duration_ts,sample_rate,channels','-of','json',out]))
 v,s=meta['streams'];print(v,s)
 frames=[e['pts'] for e in meta['frames'] if e['media_type']=='video']
 af=[e for e in meta['frames'] if e['media_type']=='audio']
 print(af[-1])
 count=b-a+1
 assert len(frames)==count and all(t*30==i*int(v['time_base'].split('/')[1]) for i,t in enumerate(frames))
 assert (v['width'],v['height'],v['avg_frame_rate'])==(1280,720,'30/1')
 assert s['duration_ts']==count*1470 and s['start_pts']==0 and s['channels']==2 and s['sample_rate']=='44100'
 assert af[0]['pts']==0 and all(x['pts']+x['nb_samples']==y['pts'] for x,y in zip(af,af[1:]))
 def pcm(file,args):
  return np.frombuffer(sp.check_output(ff+['-i',str(file),'-vn']+args+['-f','f32le','-']),'<f').reshape(-1,2)
 ref=pcm(song,['-af',f'atrim=start_sample={a*1470}:end_sample={(b+1)*1470}'])
 dec=pcm(out,[]);print(len(ref),len(dec))
 stats=[]
 for r,y in zip(ref.T,dec[:len(ref)].T):
  lag=int(correlate(y,r,method='fft').argmax()-len(r)+1)
  corr=float(np.corrcoef(y,r)[0,1])
  stats.append([lag,corr]);assert lag==0 and corr>.98
 print(stats)
 picks=[635,655,675,709,729,730,734,738,759,841,8417,8430,8443,8457,8459,8460,8464,8481]
 with open(name+'.csv','w',newline='',encoding='utf-8-sig') as h,sp.Popen(ff+['-i',out,'-an','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
  w=csv.writer(h);w.writerow(['local0','F','PTS','seconds','src_seconds','src_sample','exclusive_end','event','MAE'])
  errors=[]
  for i,t in enumerate(frames):
   f=a+i;im=Image.frombytes('RGB',(W,H),p.stdout.read(W*H*3))
   err=round(float(cv2.absdiff(np.asarray(im),np.asarray(draw(f))).mean()),4);errors.append(err)
   w.writerow([i,f,t,i/30,f/30,f*1470,(f+1)*1470,events.get(f,''),err])
   if f in picks:
    j=picks.index(f);canvas.paste(im.resize((426,240)),(426*(j%3),240*(j//3)))
   if f==8460:im.save('impact.png')
  assert p.wait()==0
 print(max(errors))
 Path(name+'.json').write_text(json.dumps(dict(streams=[v,s],frames=count,audio_packets_decoded=len(af),pcm_samples=len(dec),lag_corr=stats,max_MAE=max(errors)),indent=2))
canvas.save('check.png')
