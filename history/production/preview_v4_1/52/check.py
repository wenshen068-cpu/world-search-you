"""Independent readback and review sheets. Run after build.py."""
from build import *
import json
movie=OUT/'52.mp4'
meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))
v,a=meta['streams']
assert (v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==(1280,720,'30/1','80')
assert a['duration_ts']==117600 and a['time_base']=='1/44100'
assert float(v['start_time'])==float(a['start_time'])==0
assert abs(float(v['duration'])-80/30)<1e-6
pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_frames','-show_entries','frame=pts','-of','json',str(movie)])
assert [z['pts'] for z in json.loads(pts)['frames']]==list(range(0,40960,512))
def audio(path):
    return np.frombuffer(sp.check_output(FF+['-i',str(path),'-vn','-t','21.2','-ac','2','-ar','44100','-f','f32le','-']),'<f4').reshape(-1,2)
orig=audio(SONG)[815850:933450]
dec=audio(movie)
print('audio samples before trimming AAC tail',len(dec))
for x,y in zip(orig.T,dec[:117600].T):
    lag=np.argmax(np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(y).conj()))
    corr=np.corrcoef(x,y)[0,1]
    print('lag,corr',lag,corr)
    assert lag==0 and corr>.99
def oldframe():
    prior=ROOT/'review_director_brief03/film/I2a-IP1-v4-preview.mp4'
    return Image.frombytes('RGB',SIZE,sp.check_output(FF+['-i',str(prior),'-vf','select=eq(n\\,123)','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']))
frames={554:oldframe()}
rows=list(csv.DictReader((OUT/'frames.csv').open(encoding='utf-8-sig')))
assert len(rows)==80
err=[]
with sp.Popen(FF+['-xerror','-i',str(movie),'-an','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as proc:
    for f,row in enumerate(rows,555):
        assert int(row['F'])==f
        assert bool(row['glass'])==(f>=613)
        assert bool(row['W5_paper'])==bool(int(row['corners']))==(f<=630)
        assert int(row['nodes'])==4*(563<=f<=624)
        assert bool(int(row['arc_px']))==(561<=f<=626)
        assert float(row['indigo_pct'])>60
        if 561<=f<=626: assert abs(float(row['cw_deg'])+.075*min(20,max(0,f-592)))<1e-6
        im=Image.frombytes('RGB',SIZE,proc.stdout.read(1280*720*3))
        png=OUT/f'F{f:04}.png'
        if png.exists():
            frames[f]=im
            err.append(np.abs(np.asarray(Image.open(png),dtype=np.int16)-np.asarray(im)).mean())
    assert not proc.stdout.read() and proc.wait()==0
print('decoded keyframe max MAE',max(err))
assert max(err)<5
def source(f): return Image.open(OUT/f'F{f:04}.png')
def bounds(im):
    return Image.fromarray(np.any(np.asarray(im)!=[20,25,40],axis=-1)).getbbox()
for run in ip1.lettering(613):
    im,pos=letter(run,'#EFECE6')
    print(run.layer,pos,im.size,sum(len(g.chips) for g in run.glyphs))
print('clock visible bounds relative to x1000 y630',bounds(source(634).crop((1000,630,1280,720))))
for f in frames:
    if f==554: continue
    for box,ref in [((0,0,510,85),555 if f<=630 else 634),((1028,664,1187,690),634 if f>=613 else 555)]:
        assert source(f).crop(box).tobytes()==source(ref).crop(box).tobytes()
assert source(631).tobytes()==source(634).tobytes()
star=np.asarray(source(629).crop((715,170,795,250)))
core=(star[:,:,0]>230)&(star[:,:,1]>120)
print('protected gold core',core.sum())
for f in [624,625,627,629,630]:
    q=np.asarray(source(f).crop((715,170,795,250)))
    assert np.all(q[:,:,0][core]>220)
assert source(630).crop((715,170,795,250)).tobytes()==source(629).crop((715,170,795,250)).tobytes()
for f in (572,579,586,612,624):
    assert source(f).crop((375,518,510,575)).tobytes()==source(565).crop((375,518,510,575)).tobytes()
for f in (561,563,565,612,625,627,629):
    assert source(f).crop((0,0,75,75)).tobytes()==source(555).crop((0,0,75,75)).tobytes()
for ver in ('07','08'):
    ref=np.asarray(Image.open(ip1.REF/'I-P1_0001'/f'I-P1_0001_turn_v{ver}.png').resize(SIZE))
    for x,y,m in [(237,353,39/166),(237,454,-19/166)]:
        pts=[]
        for i in range(243,360):
            j=round(y+(i-x)*m)
            pts.append((i,j-4+np.argmax(ref[j-4:j+5,i,0])))
        print(ver,math.degrees(math.atan(np.polyfit(*zip(*pts),1)[0])))
for x,y,m in [(237,353,39/166),(237,454,-19/166)]:
    pts=[]
    arr=np.asarray(source(634),float)
    for i in range(243,360):
        j=round(y+(i-x)*m)
        pts.append((i,j-4+np.argmax(arr[j-4:j+5,i,0])))
    slope,b=np.polyfit(*zip(*pts),1)
    print('terminal slope, angle, ends',slope,math.degrees(math.atan(slope)),237*slope+b,364*slope+b)
def sheet(name,fs,cols,box,size):
    w,h=size
    im=Image.new('RGB',(cols*w,math.ceil(len(fs)/cols)*(h+20)),(36,41,56))
    for i,f in enumerate(fs):
        x,y=i%cols*w,i//cols*(h+20)
        im.paste(frames[f].crop(box).resize(size,Image.Resampling.LANCZOS),(x,y+20))
        ImageDraw.Draw(im).text((x+5,y+3),f'F{f:04}',fill='white')
    im.save(OUT/(name+'.png'))
sheet('review',[554,555,561,563,565,586,612,613,625,627,629,634],3,(0,0,1280,720),(400,225))
sheet('heads',[565,572,579,586,613,629],3,(510,140,870,410),(360,270))
sheet('arc',[561,563,612,625,627],5,(850,10,1030,330),(216,384))
sheet('detail',[565,613,625,627,629,634],2,(670,553,1270,720),(600,167))
sheet('label',[555,613,629,634],1,(20,20,520,78),(1000,116))
terminal=Image.new('RGB',(1080,300))
for i,pic in enumerate([Image.open(ip1.REF/'I-P1_0001/I-P1_0001_turn_v07.png').resize(SIZE),source(555),source(634)]):
    terminal.paste(pic.crop((205,330,385,480)).resize((360,300)),(360*i,0))
terminal.save(OUT/'terminal.png')
bezel=np.asarray(source(634))[346:460,215:375]
gold=bezel[:,:,0]>55
assert gold.sum()>300
for f in (555,561,613,629,631):
    assert np.array_equal(np.asarray(source(f))[346:460,215:375][gold],bezel[gold])
print('PASS')
