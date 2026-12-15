"""Export clean hero frames and the local record from the actual 1080p release."""
from build import *
from clean import kind
from compare import PARTS
def stamp(f):
 s=f//30
 return f'{s//60:02}:{s%60:02}.{f%30*1000//30:03}'
def cuts():
 output=['对照入点,正片入点,正片出点含本帧,内容,总帧数']
 t=0
 for a,b,title,k in PARTS:
  output.append(f'{stamp(t)},{stamp(a)},{stamp(b)},{title},{b-a+1}')
  t+=b-a+1
 (ROOT/'qa/片段对照.csv').write_text('\n'.join(output),encoding='utf-8-sig')
def samples():
 for f in [5483,5509,5651]:
  sp.run(ff(['-ss',f'{f/30:.8f}','-threads',3,'-i',OUT,'-an','-frames:v',1,'-vf','scale=in_color_matrix=bt709:out_range=full:flags=bicubic+accurate_rnd+full_chroma_int','-pix_fmt','rgb24','-threads',1,ROOT/f'qa/release_{f}.png']),check=True)
def metadata():
 items=[]
 for p in [OUT,MEDIA/'WSY_R4_R5.mp4',MEDIA/'WSY_VI_grid_R4_R5.mp4']:
  with p.open('rb') as stream:
   h=hashlib.file_digest(stream,'sha256').hexdigest()
  items.append(h+'  media/'+p.name)
 (ROOT/'qa/SHA256SUMS.txt').write_text('\n'.join(items))
 meta={'master':OUT.name,'technical_strip_frames':sum(bool(kind(f)) for f in range(N)),
 'source_audio':BASE.name,'prior_source':str(R4),'native_insert':[5509,5809],
 'composition_layers':{'base':'WSY_W1W7_R1','previous':list(sorted(p.name for p in (R4/'work').glob('*.yuv'))),'revision':list(sorted(p.name for p in WORK.glob('*.yuv')))}}
 (ROOT/'qa/build.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':
 cuts()
 if 'images' in sys.argv:samples()
 if 'files' in sys.argv:metadata()

