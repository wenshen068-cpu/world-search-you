from pathlib import Path
import os,sys,csv,json,subprocess as sp
import numpy as np,cv2 as cv
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
os.chdir(D)
root=D.parents[2]
sys.dont_write_bytecode=True
sys.path[:0]=[str(root),str(D.parent/'r03')]
import finish_v4_1 as fx
from production.runtime_v41 import playback

cv.setNumThreads(1)
shots=json.loads((root/'production/config_v4_1/shots_manifest_prod.json').read_text(encoding='utf-8-sig'))['shots'][7:16]
keys=[[1238,1246,1275,1315],[1348,1364,1384,1402],[1446,1495,1502,1513],[1564,1569,1585,1619],[1652,1680,1699,1723],[1749,1764,1784,1828],[1843,1851,1866,1874],[1883,1891,1900,1937],[1974,1979,2005,2018]]
states={f:(s['id'],f-s['start'],int(f in [s['start'],*ks,s['end']])) for s,ks in zip(shots,keys) for f in range(s['start'],s['end']+1)}
assert list(states)==list(range(1227,2045)) and sum(k for s,i,k in states.values())==54
sp.run(['node','extract.cjs'],check=True)
def load(n):
 im=Image.open('cache/'+n+'.png').convert('RGBA')
 return im.resize((1280,720),Image.Resampling.LANCZOS,box=(0,.25,1672,940.75))
imgs={p.stem:load(p.stem) for p in Path('cache').glob('*.png') if p.stem not in ('plate2x','filaments','flow','skin')}
# Contact support of the original silhouette on the inclined plane.
y,x=np.nonzero(np.asarray(imgs['egg'])[:,:,3]>100)
hull=cv.convexHull(np.float32(np.stack([x-365.55,y-572.823],1)))[:,0]
Path('cache/hull.json').write_text(json.dumps(hull.tolist()))
paper=imgs['base'].copy()
for n in ['archive','scratch1','scratch2','scratch3_stem']:paper.alpha_composite(imgs[n])
font=ImageFont.truetype(str(root/'production/fonts/NotoSansMono-Bold.ttf'),19)
def grid(im,st,ch='body'):
 mask=Image.new('L',im.size)
 for box in playback.rectangles(st,playback.CANVAS,channel=ch):mask.paste(255,box)
 a=im.copy()
 a.putalpha(Image.fromarray(cv.bitwise_and(np.array(mask),np.array(im.getchannel('A')))))
 return a
def bend(im,box,dx,dy):
 x,y,w,h=box
 j,i=np.mgrid[:h,:w].astype('f')
 a=np.sin(i*np.pi/w)**2*np.sin(j*np.pi/h)**2
 region=(x,y,x+w,y+h)
 data=np.asarray(im.crop(region).convert('RGBa'))
 im.paste(Image.fromarray(cv.remap(data,(i-a*dx).astype('f'),(j-a*dy).astype('f'),cv.INTER_LINEAR),'RGBa').convert('RGBA'),region)
def memory(f):
 st=playback.at(f)
 b=paper.copy()
 if f>=1884:b.alpha_composite(imgs['partial' if f<1892 else 'hook'])
 if f<1936:
  dial=imgs['dial'].copy()
  theta=np.interp(f,[1884,1894,1900,1906],[-3,-2,1,0])*np.pi/180
  if theta:bend(dial,(924,164,158,102),-20*theta,168*theta)
  if f<=1881 or f>=1934:dial.paste((0,0,0,0),(0,161,1280,720))
  b.alpha_composite(dial)
  actor=imgs['actor'+str(sum(f>=t for t in (1884,1892,1901)))].copy()
  if 1901<=f<=1931:
   breath=np.sin(np.pi*(f-1901)/30)
   bend(actor,(538,1,246,137),2.6*breath,-1.3*breath)
   bend(actor,(784,486,471,234),-3.2*breath,-1.9*breath)
  b.alpha_composite(grid(actor,st) if st.body=='grid' else actor)
 if f<=1937:b.alpha_composite(grid(imgs['star'],st,'star'))
 if st.label:
  d=ImageDraw.Draw(b);n='#23223b'
  for x in (29,1251):
   for y in (22,698):
    sx=1 if x<640 else -1;sy=1 if y<360 else -1
    d.line([(x+sx*54,y),(x+sx*8,y),(x,y+sy*8),(x,y+sy*50)],n,3)
  tag=Image.new('RGBA',(438,36));q=ImageDraw.Draw(tag);q.rectangle((0,0,437,35),n)
  q.text((12,17),st.label.text,font=font,anchor='lm',fill='#ffeed9')
  for x,y,w,h in [(102,8,4,3),(186,22,5,2),(244,11,3,3),(362,25,6,2),(63,0,14,3),(275,31,8,5)]:q.rectangle((x,y,x+w,y+h),(0,0,0,0))
  b.alpha_composite(tag,(52,41))
 return np.asarray(b.convert('RGB'))
rng=np.random.default_rng(58)
noise=rng.normal(size=(720,1280)).astype('f')
y,x=np.ogrid[-1:1:720j,-1:1:1280j]
grain=np.rint(2.35*noise+cv.GaussianBlur(noise,(13,3),2.9)*5.2+cv.GaussianBlur(noise,(1,13),0)*2-1.2*(x*x+y*y)**2).astype('int16')
def finish(a):
 gray=cv.cvtColor(a,cv.COLOR_RGB2GRAY)
 edge=cv.Sobel(gray,cv.CV_16S,1,0,ksize=3,scale=-.017)+cv.Sobel(gray,cv.CV_16S,0,1,ksize=3,scale=-.021)
 return cv.add(a,cv.merge([grain+edge]*3),dtype=cv.CV_8U).clip(3,255)
def chrome(a,f):
 b=Image.fromarray(a)
 d=ImageDraw.Draw(b)
 fx.lace(b,9,41,1262,626)
 b.paste(fx.bar,(0,674))
 n='TABLE_SORT' if f<1634 else 'EGGPLANT'
 d.rectangle((145,681,354,708),fx.W)
 fx.text(b,250,695,'[ ■ '+n+' ]',18)
 d.rectangle((1039,682,1245,709),fx.N)
 fx.text(b,1143,696,f'12.14 23:{57+f//1800:02}:{f//30%60:02}',24,fx.W)
 d.rectangle((0,0,1279,34),'#10172d')
 d.line((0,34,1279,34),'#94a4c3')
 fx.text(b,147,17,'FORM_FILTER // '+('TABLE' if f<1634 else n),17,fx.W)
 fx.text(b,1118,17,f'00:{f//1800:02}:{f//30%60:02}.{f%30:02}   //   F{f}',16,'#94a4c3')
 for i in range(129):
  x=320+i*5
  d.line((x,10,x,23 if i%8==0 else 16),fx.G if i==f%129 else '#445377')
 return b
def count(a):
 return [cv.countNonZero(cv.inRange(a,col,col)) for col in [(0,0,0),(225,68,92)]]
pre=np.zeros(2,dtype=int)
audio=root/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
command=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-i',str(audio),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={1227*1470}:end_sample={2045*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-crf','10','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-c:a','aac','-ar','44100','-b:a','320k','-movflags','+faststart','58.mp4']
with sp.Popen(['node','scene.cjs'],stdout=sp.PIPE) as engine,sp.Popen(command,stdin=sp.PIPE) as enc,open('frames.csv','w',encoding='utf-8-sig',newline='') as file:
 writer=csv.writer(file);writer.writerow(['frame','local','shot','shot_local','sample_start','sample_end_exclusive','key'])
 for f,(name,i,key) in states.items():
  if name=='II-P1':result=memory(f)
  else:
   data=engine.stdout.read(1280*720*4)
   result=finish(cv.cvtColor(np.frombuffer(data,np.uint8).reshape(720,1280,4),cv.COLOR_RGBA2RGB))
  b=Image.fromarray(result) if name=='II-P1' else chrome(result,f)
  result=cv.max(np.asarray(fx.clean(b)),(22,27,45,0))
  pre+=count(result)
  dest=Path('keys')/name/f'F{f:04}.png'
  if key:
   dest.parent.mkdir(parents=True,exist_ok=True)
   Image.fromarray(result).save(dest,compress_level=3)
  enc.stdin.write(result.tobytes())
  writer.writerow([f,f-1227,name,i,1470*f,1470*(f+1),dest.as_posix() if key else ''])
  if i==0 or f%60==0:print(f,name,flush=True)
 enc.stdin.close()
 assert engine.wait()==0 and enc.wait()==0



print('pre black/red',pre)
Path('pre.json').write_text(json.dumps(pre.tolist()))
assert not pre.any()
sp.run([sys.executable,'-B','verify.py'],check=True)

