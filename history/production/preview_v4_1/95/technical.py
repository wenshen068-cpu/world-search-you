from render import *
from scipy.signal import correlate,correlation_lags
def probe(p):
 v=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]));v['sha256']=sha(Path(p).read_bytes())
 return v
def last94():
 raw=sp.check_output(['ffmpeg','-v','error','-sseof','-1','-i','../94/94.mp4','-an','-threads','1','-pix_fmt','rgb24','-f','rawvideo','-'])
 return np.frombuffer(raw[-1280*720*3:],np.uint8).reshape(720,1280,3)
def pcm(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-ar','44100','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
def sync():
 ref=pcm('song.mp3');n=len(ref);raw=ref[8273*1470:];out=pcm('95.mp4');y=out[:584*1470]
 print(n,len(raw),len(out),flush=True)
 assert len(raw)==583*1470
 p=probe('../94/94.mp4');assert int(p['streams'][0]['nb_frames'])==1260
 head=pcm('../94/94.mp4')[:1260*1470]
 rows=[]
 def align(s,u,v):
  for k in range(2):
   x=u[:,k].astype(float);y=v[:,k].astype(float)
   z=correlate(y,x,method='fft')/np.linalg.norm(y)/np.linalg.norm(x)
   rows.append([s,k,int(correlation_lags(len(y),len(x))[z.argmax()]),float(z.max())])
 h=24*1470
 align('94-95',ref[8273*1470-h:8273*1470+h],np.concatenate((head[-h:],y[:h])))
 for s in shots:
  i=(s['start']-8273)*1470;j=min((s['end']-8272)*1470,len(raw))
  align(s['id'],raw[i:j],y[i:j])
 with open('sync.csv','w',newline='') as o:
  w=csv.writer(o);w.writerow(['window','channel','lag_samples','correlation']);w.writerows(rows)
 print(rows,flush=True)
 return dict(source_samples=n,source_file=sha(Path('song.mp3').read_bytes()),last_nonzero=int(np.where(np.any(raw!=0,axis=1))[0][-1]+8273*1470),source_end_F=n/1470,source_seconds=n/44100,start=8273*1470,used=len(raw),pad=584*1470-len(raw),AAC_samples_valid=584*1470,AAC_decoded_incl_padding=len(out),tail_peak_ref=float(np.max(abs(raw[-44100:]))),tail_peak_output=float(np.max(abs(y[-45570:-1470]))),pad_peak=float(np.max(abs(y[-1470:]))),lag_max=max(abs(r[2]) for r in rows),corr_min=min(r[3] for r in rows),seam=rows[:2],upstream_mp4=p['sha256'])
def decode():
 hashes=jread('source95');up=last94();stats=Stats(up);frozen=[];pos=[];out={}
 with sp.Popen(['ffmpeg','-v','error','-threads','2','-i','95.mp4','-an','-filter_threads','1','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
  for f in range(8273,8857):
   z=p.stdout.read(720*1280*3);a=np.frombuffer(z,np.uint8).reshape(720,1280,3);stats.record(a,f)
   if f==8273:
    d=cv.absdiff(a[520:626],up[520:626]);out['edge_decoded_max']=int(d.max());out['edge_decoded_mae']=float(d.mean())
   if f>=8765:frozen.append([f,hashes[str(f)],sha(z)])
   if 8636<=f<=8694:
    x,y=stain;v=a[y-26:y+27,x-26:x+27]
    m=cv.inRange(cv.cvtColor(v,cv.COLOR_RGB2HSV),(4,100,130),(34,255,255));ys,xs=np.nonzero(m)
    pos.append([f,sway(f),x,y,xs.mean()-26+x,ys.mean()-26+y,hypot(xs.mean()-26,ys.mean()-26),len(xs)])
  assert not p.stdout.read()
 assert p.returncode==0
 stats.done('post')
 for fn,h,r in [('freeze',['F','source_rgb_sha256','decoded_rgb_sha256'],frozen),('seed',['F','paper_dx','anchor_x','anchor_y','decoded_cx','decoded_cy','error','pixels'],pos)]:
  with open(fn+'.csv','w',newline='') as o:w=csv.writer(o);w.writerow(h);w.writerows(r)
 out.update(source_unique=len(set(row[1] for row in frozen)),decoded_unique=len(set(row[2] for row in frozen)),copies=len(frozen)-1,max_seed_error=max(p[-2] for p in pos),max_seed_drift=max(hypot(r[4]-pos[0][4],r[5]-pos[0][5]) for r in pos))
 return out
def technical():
 up=join()
 meta=probe('95.mp4');jwrite('probe',meta);v,a=meta['streams']
 assert [v['nb_frames'],v['avg_frame_rate'],v['width'],v['height'],v['pix_fmt'],v['time_base']]==['584','30/1',1280,720,'yuv420p','1/15360']
 assert a['duration_ts']==858480 and a['time_base']=='1/44100' and a['channels']==2 and v['start_pts']==a['start_pts']==0
 info=sync();out=decode()
 rows=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
 assert len(rows)==584
 for f,r in enumerate(rows,8273):
  i,n=shot(f)
  assert int(r['F'])==f and r['shot']==n and int(r['local'])==f-8273
  assert bool(r['key'])==(f in keys[i]) and int(r['sample_in'])==f*1470
  if r['key']:
   b=I.open(r['key']);assert b.mode=='RGB' and b.size==(1280,720) and sha(b.tobytes())==r['RGB_SHA256']
 assert all(len(list((Path('keys')/s['id']).glob('*.png')))==6 for s in shots)
 assert len(list(csv.DictReader(open('lyrics.csv',encoding='utf-8-sig'))))==20
 assert np.array_equal(up,np.asarray(I.open(rows[0]['key'])))
 def countdots(f):
  v=np.asarray(I.open(f'detail/F{f}.png'));m=np.uint8(np.any(v!=[239,236,230],axis=2));return int(m.sum()),cv.connectedComponents(m)[0]-1
 assert countdots(8358)[1]==1 and countdots(8359)[0]==0
 dial=jread('dial')
 assert all(abs(dial[str(f)]['rotation']+.075*(f-8341))<1e-8 for f in range(8342,8352))
 assert all(dial[str(f)]['phase']=='off' for f in range(8355,8360))
 assert all((r['clock']=='')==(8320<=int(r['F'])<=8359) for r in rows)
 assert all((r['clock']=='12.15 00:01:52')==(int(r['F'])>=8760) for r in rows)
 assert all((int(r['P12'])==1)==(8500<=int(r['F'])<=8565) for r in rows)
 # Verify the paper shift using a stationary surface patch, outside glass decoration.
 roi=np.asarray(frame(8653))[395:450,573:802]
 shifts=[]
 for f in range(8653,8661):
  a=np.asarray(frame(f));offsets=[k for k in range(-6,7) if np.array_equal(roi,a[395:450,573+k:802+k])]
  assert offsets==[sway(f)];shifts.append(offsets[0])
 out.update(mp4=meta['sha256'],source_8272_8273=sha(up.tobytes()),audio=info,keys=54,words=20,F8358_pixels_components=countdots(8358),F8359_pixels_components=countdots(8359),paper_dx=shifts,tilt_measured_deg=degrees(atan2(Y(1019,8460)-Y(309,8460),710)))
 jwrite('technical',out);print(out)
 assert out['source_unique']==out['decoded_unique']==1 and out['copies']==91 and out['max_seed_error']<=2
 assert info['lag_max']==0 and info['corr_min']>.98
 for n in ['pre','post']:
  t=jread(n);assert t['black']==t['red']==0 and t['max30']<=1 and max(s[1] for s in t['gold'].values())<=2
 print('PASS technical only')
if __name__=='__main__':technical()
