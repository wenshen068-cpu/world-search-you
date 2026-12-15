from render import *
from scipy.signal import correlate
movie=D/'53.mp4'
def ff(path,*args):
    return sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),*args,'-'])
meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_frames','-select_streams','v','-show_entries','frame=pts:stream=width,height,avg_frame_rate,time_base','-of','json',str(movie)]))
v=meta['streams'][0]
assert (v['width'],v['height'],v['avg_frame_rate'])==(1280,720,'30/1')
assert [i['pts'] for i in meta['frames']]==list(range(0,207*512,512)) and v['time_base']=='1/15360'
a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-select_streams','a','-of','json',str(movie)]))['streams'][0]
assert a['duration_ts']==304290 and a['time_base']=='1/44100' and a['channels']==2 and a['start_pts']==0
def pcm(path,*args):
    return np.frombuffer(ff(path,*args,'-f','f32le'),'<f4').reshape(-1,2)[:304290]
ref=pcm(song,'-af','atrim=start_sample=933450:end_sample=1237740')
dec=pcm(movie)
corr=[]
for l,h in [(0,44100),(0,len(ref)),(-44100,None)]:
    for u,w in zip(ref[l:h].T,dec[l:h].T):
        lag=int(correlate(w,u,method='fft').argmax()-len(u)+1)
        c=float(np.corrcoef(w,u)[0,1])
        assert lag==0 and c>.99
        corr.append([lag,c])
rows=list(csv.DictReader((D/'frames.csv').open()))
assert [int(r['F']) for r in rows]==list(range(635,842))
for col,lo,hi in [('signature',675,680),('pop',730,740),('ink',730,759),('violet',734,759),('gold',738,759)]:
    assert [int(r['F']) for r in rows if int(r[col])]==list(range(lo,hi+1))
assert all((float(r['angle'])==0)==(int(r['F'])>=674) for r in rows)
assert all(r['ruler_gap']=='0' for r in rows[19:46])
assert all(int(r['ry'])+80==round(284-43*ease((int(r['F'])-719)/10)) for r in rows[85:95])
assert np.where(np.asarray(hand(887,267,640))[267,:,3]>=128)[0][-1]==887
assert all((r['arrow_x'],r['arrow_y'])==('900','267') for r in rows[122:])
assert rows[-1]['corner']=='636,267,264,180'
table=np.arange(256,dtype='f')/255
table=np.where(table<=.04045,table/12.92,((table+.055)/1.055)**2.4)
keys={};peaks=[];prev=None
with sp.Popen(['ffmpeg','-v','error','-xerror','-i',str(movie),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as p:
    for f in range(635,842):
        img=I.frombytes('RGB',size,p.stdout.read(1280*720*3))
        if f in frames or f in (683,686,746,754,840):keys[f]=img
        arr=np.asarray(img)
        L=sum(table[arr[:,:,k]]*c for k,c in enumerate((.2126,.7152,.0722)))
        if prev is not None:peaks.append((float((abs(prev-L)>=.1).mean()),f))
        prev=L
        if 760<=f<=840:assert (arr[267,888:900].min(axis=1)>145).all(),f
    assert not p.stdout.read() and p.wait()==0
assert max(peaks)[0]<.25
for f in (635,841):
    s=I.open(D/f'F{f:04}.png')
    assert s.tobytes()==render(f)[0].tobytes()
    assert np.abs(np.asarray(s,dtype=float)-np.asarray(keys[f])).mean()<4
assert render(654)[0].tobytes()==render(655)[0].tobytes()==render(656)[0].tobytes()
assert render(760)[0].crop((0,0,1280,674)).tobytes()==render(840)[0].crop((0,0,1280,674)).tobytes()
assert render(840)[0].getpixel((900,267))==(25,30,48)
sheet(keys.get,'keys.png')
frames[:]=[683,686,729,730,734,738,743,746,750,754,757,760,840,841,675,635,654,674]
sheet(keys.get,'motion.png')
detail=I.new('RGB',(960,480))
for i,f in enumerate((760,840,841)):
    detail.paste(keys[f].crop((846,244,966,304)).resize((320,160),I.Resampling.NEAREST),(i*320,0))
    detail.paste(keys[f].crop((600,225,920,545)),(i*320,160))
detail.save(D/'gap.png')
report=dict(frames=len(rows),samples=len(dec),lag_and_correlation_head_full_tail_LR=corr,largest_linear_change_fraction_and_F=max(peaks),alpha128_gap=12,sha256=hashlib.sha256(movie.read_bytes()).hexdigest())
print(report)
(D/'audit.json').write_text(json.dumps(report,indent=2))

# 10 STFT columns per picture. Each window centered in a 147-sample bin.
spec=I.new('RGB',(1080,550),N)
for j,track in enumerate((ref,dec)):
    x=track.mean(axis=1)
    st=(718-635)*1470
    cols=np.array([abs(np.fft.rfft(x[i-512:i+512]*np.hanning(1024)))[:232] for i in range(st+73,st+36*1470,147)])
    lum=np.clip((20*np.log10(cols.T[::-1]+1e-6)+49)/85,0,1)
    colors=np.array([20,25,40])+lum[:,:,None]*[229,178,72]
    y=j*275
    spec.paste(I.fromarray(colors.astype('uint8')).resize((1080,232)),(0,y+34))
    sd=draw(spec)
    for k in range(36):
        f=k+718
        c={730:W,734:'#bd93ff',738:G}.get(f,S)
        label(sd,(k*30+15,y+17),str(f),14,c)
        if f in (730,734,738):sd.line((k*30,y+32,k*30,y+266),c)
spec.save(D/'pops.png')

