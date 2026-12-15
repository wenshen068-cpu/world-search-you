"""Verify every lossless pixel and the actual streams. Record old and new light changes separately."""
from assemble import *
from light import metrics,tally,decode
from scipy.signal import correlate,correlation_lags
from fractions import Fraction
def pcm(p):
 return raw('-i',p,'-map','0:a:0','-c:a','pcm_f32le','-f','f32le','-')
def verify():
 proof=ledger(ROOT/'input_hashes.json')
 for p,h in proof['source_sha256'].items():assert sha(Path(p))==h,p
 master=M/(MEDIA[0][0]+'_RGB_PCM.mkv')
 reference=pcm(SOURCE)[5321*1470*8:6221*1470*8]
 assert reference==pcm(master)==pcm(WAV)==pcm(FULL)
 assert len(reference)==900*1470*8
 assert reference[(5810-FIRST)*1470*8:(6094-FIRST)*1470*8]==pcm(CRASH)[216*1470*8:500*1470*8]
 summary=dict(master_sha256=sha(master),range=[FIRST,LAST],frames=900,rate=30,dimensions=[1280,720],
  head_RGB_matches_R3=489,middle_RGB_matches_R22=284,tail_new_RGB=127,all_900_master_RGB_match=True,
  PCM_samples_per_channel=len(reference)//8,pcm_matches_song_and_R3_and_overlap_R22=True,files={},light={})
 def check_one(f,buf):
  h=hashbuf(buf)
  assert hashbuf(read(f))==h,f
  if f<=6093:assert proof['source_RGB'][str(f)]==h,f
  return h
 def source_rows():
  with (ROOT/'RGB_SHA256.csv').open('w',encoding='utf-8-sig',newline='') as fp:
   wr=csv.writer(fp);wr.writerow(['frame','local','input','hash_RGB24'])
   for j,buf in enumerate(frames(master,0,899)):
    f=j+FIRST
    wr.writerow([f,j,'Pursuit_R3' if f<5810 else 'Climax_R2_2' if f<6094 else 'OldSelf_R3_1',check_one(f,buf)])
    yield f,np.frombuffer(buf,dtype='uint8').reshape(720,1280,3)
 def light(name,z):
  rows=metrics(z);l=min(rows);h=max(rows)
  with (REVIEW/(name+'_light.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
   wr=csv.writer(fp);wr.writerow(['global','area_ge_dY_0.10','meanY','black','red','events_30'])
   for k,v in rows.items():wr.writerow([k,*v.values(),sum(rows[j]['area']>=.25 for j in range(max(l,k-29),k+1))])
  allframes=tally(rows,l,h);tail=tally(rows,6094,h);joined=tally(rows,max(l,6009),h)
  assert tail['black']==tail['red']==0 and tail['max30']==0,(name,tail)
  assert joined['max30']<=1
  summary['light'][name]=dict(first=l,last=h,whole=allframes,from_6009=joined,from_6094=tail,
    max_tail_area=max((v['area'],k) for k,v in rows.items() if k>=6094))
  print(name,allframes,tail,flush=True)
 light('master',source_rows())
 for name,l,h in MEDIA:
  p=M/(name+'.mp4');n=h-l+1
  v,s=probe(p)
  assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1280,720,'30/1',n)
  assert s['channels']==2 and int(s['duration_ts'])==n*1470 and s['sample_rate']=='44100'
  pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts','-of','json',p]))['frames']
  assert len(pts)==n and all(Fraction(v['time_base'])*x['pts']==Fraction(j,30) for j,x in enumerate(pts))
  target=np.frombuffer(reference,'<f4').reshape(-1,2)[(l-FIRST)*1470:(h-FIRST+1)*1470]
  actual=np.frombuffer(pcm(p),'<f4').reshape(-1,2)[:len(target)]
  tests=[]
  for k in sorted(set([l,h-8]+[f for f in [5805,5810,6009,6090,6094,6111,6137,6157,6189,6206] if l<=f<=h-8])):
   off=(k-l)*1470
   for ch in range(2):
    a=target[off:off+9*1470,ch];b=actual[off:off+9*1470,ch]
    lag=int(np.argmax(correlate(a,b,method='fft'))-len(b)+1)
    c=float(np.corrcoef(a,b)[0,1]);assert lag==0 and c>.985,(p,k,ch,lag,c)
    tests.append([k,ch,lag,c])
  summary['files'][p.name]=dict(sha256=sha(p),start=l,end=h,frames=n,samples_per_channel=1470*n,pts='n/30',audio_windows=len(tests),max_offset=0,min_correlation=round(min(t[-1] for t in tests),7))
  light(name,decode(p,l,h))
 (ROOT/'technical.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
 print('Verified',flush=True)
if __name__=='__main__':verify()

