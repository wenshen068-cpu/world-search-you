from render import *
import hashlib
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows(p):
 with open(p,encoding='utf-8-sig') as fp:return list(csv.DictReader(fp))
def writecsv(p,header,values):
 with open(p,'w',newline='') as fp:
  w=csv.writer(fp);w.writerow(header);w.writerows(values)
def sha(im):return hashlib.sha256(im.tobytes()).hexdigest()
rgb={int(r['F']):r['sourceRGB_sha256'] for r in rows('rgb.csv')}
baseline={int(r['F']):r['sourceRGB_sha256'] for r in rows('../93/rgb.csv')}
assert sha(I.open('F5798.png').convert('RGB'))==baseline[5798]
assert rgb[5890]==rgb[5891] and len(rgb)==303
assert len({rgb[f] for f in range(5981,5987)})==len({rgb[f] for f in range(5987,5997)})==1
assert len(rows('vocals.csv'))==len(rows('lyrics.csv'))==22
assert all(digest(p)==digest('../93/'+p) for p in ['song.mp3','arms.png','dial0.png','arms.svg','v27.lrc'])
assert layer('cat').getpixel(O)==layer('pad').getpixel(O)
assert tuple(np.rint(trace()[0][-1]))==(1023,131)
a=rows('frames.csv');s=rows('sync.csv');assert len(s)==12 and all(int(r['lag'])==0 for r in s)
assert all(r['sung']==r['word'] for r in a)
for r in words:
 t=int(r['display_trigger_F'])
 assert r['word']==a[t-5799]['word']
pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts','-of','json','97.mp4']))
assert [r['pts'] for r in pts['frames']]==[i*512 for i in range(303)]
links=['# 97 · 编码前源图','']
for j,h in enumerate(shots):
 n=h['id']
 p=[r for r in a if r['shot']==n and r['key']]
 assert len(p)==6
 links.extend(['## '+n,'','　'.join('[F'+r['F']+']('+r['key']+')' for r in p),''])
 for r in p:
  im=I.open(r['key']);assert sha(im)==rgb[int(r['F'])]
Path('keylinks.md').write_text('\n'.join(links),encoding='utf-8')
tracklog=[]
for f in range(5799,5997):
 x,y,z,ax,ay=camera(f)
 u,v=[round((i-j)*z/4) for i,j in zip(INK,O)]
 tracklog.append([f,x,y,z,ax,ay,x+u,y+v])
writecsv('anchors.csv',['F','pad_x','pad_y','scale','arrow_x','arrow_y','ink_x','ink_y'],tracklog)
for f in [5890,5891]:
 assert tracklog[f-5799][1:3]==[906,213] and tracklog[f-5799][4:]==[906,218,1020,268]
 assert I.open('keys/'+shot(f)[1]+f'/F{f}.png').getpixel((1020,268))==(25,30,48)
log=[]
for f in range(6044,6102):
 k=round(499*prog(f,6044,6070))
 g=min(2831,2818+f-6071)
 log.append([f,*np.rint(trace()[0][k]).astype(int),*( [g,*hook(g)] if f>=6071 else ['','',''] )])
writecsv('traces.csv',['F','raw_x','raw_y','rehearsed_source_F','now_x','now_y'],log)
p=json.loads(Path('probe.json').read_text())
assert digest('97.mp4')==p['sha256']
q=dict(source=digest('song.mp3'),output=p['sha256'],source_in=5799*1470,source_out_exclusive=6102*1470,
 frames=len(pts['frames']),step=512,movie_timescale=44100,word_triggers=len(words),png_matches=18,
 raw_boundary_hash=rgb[5890],raw_identical=[5890,5891],raw_matches_93=sum(rgb[f]==baseline[f] for f in rgb),
 channels_windows=len(s),min_corr=min(float(r['corr']) for r in s),max_abs_lag=0,
 pre=json.loads(Path('pre.json').read_text()),post=json.loads(Path('post.json').read_text()))
for k in ['pre','post']:
 r=q[k];assert r['max30']<=1 and max(g[1] for g in r['gold'].values())<=2 and not (r['red'] or r['black'])
Path('audit.json').write_text(json.dumps(q,indent=2))
print({k:v for k,v in q.items() if k not in ('pre','post')})

def decoded_pair():
 buf=sp.check_output(['ffmpeg','-v','error','-threads','1','-i','97.mp4','-vf','trim=start_frame=91:end_frame=93,setpts=PTS-STARTPTS','-pix_fmt','rgb24','-f','rawvideo','-'])
 return np.frombuffer(buf,'uint8').reshape(2,720,1280,3)
imgs=decoded_pair()
err=cv.absdiff(imgs[0],imgs[1])
q['boundary_decode']={'mean_abs':float(err.mean()),'max_abs':int(err.max()),'ink_rgb':imgs[:,268,1020].tolist()}
orig=next(p for p in (P.parent/'v27_pack/argon_climax_v27_render_pack/audio').glob('*') if p.is_file() and digest(p)==q['source'])
q['original']=str(orig.relative_to(P.parent))
Path('audit.json').write_text(json.dumps(q,indent=2,ensure_ascii=False),encoding='utf-8')
print(q['boundary_decode'],q['original'])

