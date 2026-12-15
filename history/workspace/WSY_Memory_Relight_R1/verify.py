from export import *
timeline={}
def probe(name,count):
 path=D/(name+'.mp4')
 streams=json.loads(sp.check_output(['ffprobe']+['-v','error','-show_entries','stream=codec_name,codec_type,start_time,duration,width,height,nb_frames,r_frame_rate','-of','json',str(path)]))['streams']
 v,a=streams
 assert int(v['nb_frames'])==count and v['r_frame_rate']=='30/1'
 assert v['width']==1280 and v['height']==720
 assert all(float(u['start_time'])==0 and abs(float(u['duration'])-count/30)<.001 for u in streams)
 with wave.open(str(path.with_suffix('.wav')),'rb') as fp:
  original=np.frombuffer(fp.readframes(fp.getnframes()),np.int16)
 assert original.size==count*2940
 samples=np.frombuffer(sp.check_output(opts+['-i',str(path),'-map','0:a:0','-f','s16le','-']),np.int16)[:len(original)]
 corr=float(np.corrcoef(original,samples)[0,1])
 print(name,count,round(corr,5),flush=True);assert corr>.99
 timeline[name]=dict(corr=corr,frames=count)
 p=sp.Popen(opts+['-i',str(path),'-an','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 for i in range(count):
  bar=p.stdout.read(720*1280*3)
  assert len(bar)==720*1280*3
  yield i,np.frombuffer(bar,'uint8').reshape((720,1280,3))
 assert p.stdout.read(1)==b'' and p.wait()==0
def get_anchor(n):
 if n==6:return 640,346
 if n==9:return 958,337
 data=json.loads((src[n][0].with_suffix('.json')).read_text())
 return tuple(map(round,data['pose'][str(ranges[n][-1])][:2]))
def scenes(name,spans):
 d=[];ex=[]
 for n,lo,hi in spans:
  a,e,b,c,end=ranges[n]
  if n==6:b,c=5460,5478
  d.extend((n,f,b,c,end) for f in range(lo,hi+1))
 sheet=I.new('RGB',(4*346,len(spans)*195))
 heads=I.new('RGB',(5*188,len(spans)*164))
 levels={}
 for i,m in probe(name,len(d)):
  n,f,b,c,last=d[i]
  ix=n-spans[0][0]
  x,y=get_anchor(n)
  when=expect(n)
  if when-7<=f<=when:
   levels.setdefault(n,[]).append(round(float(m[y-4:y+5,x-4:x+5].mean()),1))
  keys=[b-8,b+3,when,when+1 if n<=5 else (5509 if n==6 else 8414 if n==9 else last)]
  if f in keys:
   tile=I.fromarray(m).resize((346,195),I.Resampling.LANCZOS)
   sheet.paste(tile,(346*keys.index(f),195*ix))
  poses=[c,when-4,when-1,when,last+1 if n<=5 else (5509 if n==6 else 8414 if n==9 else last)]
  if f in poses:
   z=I.fromarray(m[y-82:y+82,x-94:x+94])
   heads.paste(z,(188*poses.index(f),164*ix))
  if n<=5 and f in [when-4,when,when+1]:ex.append((i,m.copy()))
  if n==5 and f in [5243,5257,5275]:I.fromarray(m).save(D/f'V_{f}.png')
  if n==8 and f==7839:I.fromarray(m).save(D/'next.png')
 print(levels,flush=True)
 sheet.save(D/(name+'_sequence.jpg'),quality=96)
 heads.save(D/(name+'_pins.png'))
 timeline[name]['levels']=levels
 if name.startswith('01'):
  for n,row in levels.items():
   assert max(row)<=row[-1]+1 and row[-1]-min(row)>58,(n,row)
  for j in range(0,len(ex),3):assert cv.absdiff(ex[j+1][1],ex[j+2][1]).mean()>7
if __name__=='__main__':
 scenes('01-05_Relight',first5)
 scenes('06-09_Relight',later)
 for i,z in probe('05_Scale',78):
  if i==44:I.fromarray(z).save(D/'Fit_comparison.png')
 for i,z in probe('05_Fit_and_Cut',105):pass
 (D/'verification.json').write_text(json.dumps(timeline,indent=2))
