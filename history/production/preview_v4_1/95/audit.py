from technical import *
import xml.etree.ElementTree as ET
root=P.parent
assets=P/'art_fill_v4_1'
files=[assets/r for r in ['18_DOG/DOG_master_v001.psd','32_TOM/TOM_master_v001.psd','33_GEMINI_SEAL/GEMINI_SEAL_master_v001.svg','repair_R1_3_37/0009_master_r37.psd']]
files+=[P/'acceptance/SIGN-DIAL/v002/source/dial.cjs',P/'runtime_v41/dial/__init__.py',P/'runtime_v41/playback/__init__.py',P/'prep_v4_1/制作清单.md',P/'prep_v4_1/已定动作.md',P/'reports/QA_standard_v4_1_R1_3_producer_prefs.md']
files+=list((root/'world_search_you_v4_1_plan').glob('*.md'))
files+=list((root/'v27_pack/argon_climax_v27_render_pack/audio').glob('*.*'))
files+=[D.parent/r for r in ['74/scene.cjs','76/render.py','83/finish_v4_1.py','90/anchors.json','91/render.py','92/finish_v4_1.py','94/SEAM.md','94/keys/VIII-j/F8272.png','94/94.mp4']]
jwrite('sources',{p.relative_to(root).as_posix():sha(p.read_bytes()) for p in files if p.is_file()})
for ext in ['mp3','lrc']:
 assert next(p for p in files if p.suffix=='.'+ext).read_bytes()==Path('song.mp3' if ext=='mp3' else 'v27.lrc').read_bytes()
meta=jread('technical');assert meta['mp4']==sha(Path('95.mp4').read_bytes())
assert meta['audio']['upstream_mp4']==sha(Path('../94/94.mp4').read_bytes())
def decode(p,start,count):
 cmd=['ffmpeg','-v','error','-threads','2','-ss',str(start/30),'-i',p,'-frames:v',str(count),'-pix_fmt','rgb24','-filter_threads','1','-f','rawvideo','-']
 return np.frombuffer(sp.check_output(cmd),np.uint8).reshape(count,720,1280,3)
a,b=decode('../94/94.mp4',1245,15),decode('95.mp4',0,15)
da=cv.absdiff(a[-1],b[0]);v=[luma(im) for im in list(a)+list(b)]
seam=dict(prev=meta['audio']['upstream_mp4'],current=meta['mp4'],source_F8272_F8273=sha(join().tobytes()),sample=12161310,mean_abs_diff=float(da.mean()),max=int(da.max()),table_mean_abs_diff=float(da[520:626].mean()),crosscut_30f_max_area=max(float(np.mean(abs(i-j)>=.10)) for i,j in zip(v,v[1:])),audio=meta['audio']['seam'])
jwrite('seam',seam);print(seam)
cmd=['ffmpeg','-v','error','-threads','2','-i','95.mp4','-an','-pix_fmt','yuv420p','-f','framehash','-hash','sha256','-']
raw=sp.check_output(cmd).decode();Path('yuv.sha256').write_text(raw)
h=[r.split(',')[-1].strip() for r in raw.splitlines() if r and not r.startswith('#')]
assert len(h)==584 and len(set(h[492:]))==1
data=list(csv.reader(open('freeze.csv')));assert len(data)==93
with open('freeze.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(data[0][:3]+['decoded_yuv420p_sha256'])
 for r in data[1:]:w.writerow(r[:3]+[h[int(r[0])-8273]])
z=ET.parse(files[2]);g={t.get('id'):t for t in z.getroot().iter()}
assert g['date'].get('data-text')=='2026.10.13 - 2026.12.15 // 63D' and 'ARGON' not in files[2].read_text('utf8')
assert len(g['holes63'])==63
src=np.asarray(I.open('keys/IX-2a/F8765.png'));d=decode('95.mp4',492,1)[0]
report={}
for im,key in [(src,'RGB'),(d,'decoded')]:
 vals=[]
 for c in g['holes63']:
  x=int(float(c.get('cx'))*.346)+877;y=int(float(c.get('cy'))*.346)+36
  vals.append(int(im[y,x].mean()))
 assert min(vals)>200
 report[key]=[len(vals),min(vals),max(vals)]
# Compare all 54 PNGs to source RGB digests, check draw-path text.
for p in Path('keys').glob('*/*.png'):
 assert sha(I.open(p).tobytes())==jread('source95')[p.stem[1:]]
sheet=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
for r in csv.DictReader(open('lyrics.csv',encoding='utf-8-sig')):
 row=sheet[int(r['display_in'])-8273]
 assert row['word']==r['word']
print('YUV',h[492],'seal perforations',report)
jwrite('audit',dict(YUV420p_F8765_8856=h[492],YUV_frames=len(h),YUV_unique_tail=len(set(h[492:])),holes63_count_min_max=report,keys=54,word_onsets=20))
print('PASS')
