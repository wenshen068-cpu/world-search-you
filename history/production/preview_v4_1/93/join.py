from scene import *
from scipy.signal import correlate
from hashlib import sha256
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def sound(p,i,n):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a','-af',f'atrim=start_sample={1470*i}:end_sample={1470*(i+n)}','-ac','2','-ar','44100','-f','f32le','-']),'<f4').reshape(-1,2)
def video(p,i,n):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-ss',str(i/30),'-i',p,'-map','0:v','-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(n,720,1280,3)
v='../91/91.mp4'
record={'video_sha256':[sha256(Path(p).read_bytes()).hexdigest() for p in ['93.mp4',v]],'start':6205,'end':6246,'split_sample':6221*1470}
x=np.vstack([sound('93.mp4',884,16),sound(v,0,26)])
y=sound('song.mp3',6205,42)
assert x.shape==y.shape==(61740,2)
record['lag_corr']=[]
for a,b in zip(x.T,y.T):
 c=correlate(a,b,method='fft')/(np.linalg.norm(a)*np.linalg.norm(b))
 lag=int(c.argmax())-len(a)+1
 assert lag==0 and c.max()>.98
 record['lag_corr'].append([lag,float(c.max())])
r=read('frames.csv')[-16:]+read('../91/frames.csv')[:26]
assert [int(t['F']) for t in r]==list(range(6205,6247))
for t in r:
 f=int(t['F']);assert int(t['sample_in'])==f*1470
 if 6214<=f<=6226:assert t['lyric']==t['word']==''
 if 6227<=f<6242:assert t['word']=='Each'
 if f==6242:assert t['word']=='one' and t['event']=='land'
for a,b in zip(read('vocals.csv')[-2:],read('../91/lyrics.csv')[:2]):
 assert [a[k] for k in ['word','mix_est_F','mix_est_to_next_or_tail','display_trigger_F']]==[b[k] for k in ['word','mix_on_est','mix_end_est','display_in']]
a=np.vstack([video('93.mp4',884,16),video(v,0,26)])
with open('join.csv','w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow(['F','sample','word','y','decoded_central_ink_px','event'])
 for t,z in zip(r,a):
  f=int(t['F']);yy=round(630-546*prog(f,6221,6229))
  crop=z[yy-14:yy+14,603:677].astype('int16')
  ink=int((abs(crop[:,:,1]-np.median(crop[:,:,1]))>60).sum())
  if 6214<=f<=6226:assert ink==0,(f,ink)
  if 6227<=f<=6241:assert ink>100,(f,ink)
  w.writerow([f,t['sample_in'],t['word'],yy,ink,t.get('event',t.get('cue'))])
record['equal_39_673']=np.array_equal(np.asarray(I.open('F6220.png'))[39:674],np.asarray(I.open('../91/keys/VII-a/F6221.png'))[39:674])
assert record['equal_39_673']
record['empty_frames']=13
Path('join.json').write_text(json.dumps(record,indent=2))
print(record)
