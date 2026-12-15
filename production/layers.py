"""Compose cumulative R5 material replacements against the R4 full sequence, before title-strip clean-up."""
from wbase import *
import importlib,time
from clean import planes
R4=ROOT.parent/'WSY_W1W7_R4'
B=1280*720*3//2;N=8857;WORK=ROOT/'work'
def table(folder,sz=B):
 pad={}
 for p in sorted(folder.glob('*_*_*.yuv')):
  _,a,b=p.stem.rsplit('_',2);a=int(a);b=int(b)
  assert p.stat().st_size==sz*(b-a+1),p
  raw=np.memmap(p,mode='r',dtype=np.uint8).reshape(-1,sz)
  for f in range(a,b+1):
   assert f not in pad,(p,f)
   pad[f]=raw[f-a]
 return pad
def feed(a,b,files):
 for f,data in enumerate(decode(a,b,BASE,False),a):
  yield f,files.get(f,data)
@cache(1)
def original():return table(R4/'work')
def colour(data):
 y,u,v=planes(data)
 chrom=np.stack([u,v],axis=2)
 uv=(cv.resize(chrom,(1280,720),interpolation=cv.INTER_CUBIC).astype('f')-128)*(255/224)
 z=(y.astype('f')-16)*(255/219)
 return np.clip(np.stack([z+1.5748*uv[:,:,1],z-.187324*uv[:,:,0]-.468124*uv[:,:,1],z+1.8556*uv[:,:,0]],2)+.5,0,255).astype('uint8')
def make(mod):
 eff=importlib.import_module(mod)
 os.chdir(ROOT)
 based=original()
 for a,b in eff.RANGES:
  last=time.time()
  name=WORK/(mod.split('.')[-1]+f'_{a}_{b}.yuv')
  partial=name.with_suffix('.part')
  print(mod,a,b,'start',flush=True)
  pipe=sp.Popen(ff(['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',30,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd','-threads',1,'-pix_fmt','yuv420p','-f','rawvideo',partial]),stdin=sp.PIPE)
  masks=[]
  try:
   for f,old in enumerate(decode(a,b),a):
    if f in based:old=colour(based[f])
    take=old.copy()
    res=eff.apply(f,take)
    if res is None:res=take
    assert res.dtype==np.uint8 and res.shape==(H,W,3)
    changed=cv.inRange(cv.absdiff(res,old),(0,0,0),(0,0,0))
    hit=cv.erode(changed,np.ones((3,3),'uint8'))==0
    masks.append(np.packbits(hit))
    pipe.stdin.write(np.ascontiguousarray(res))
    if (f-a)%60==59:print(mod,f,round(time.time()-last,2),flush=True)
  finally:pipe.stdin.close()
  assert pipe.wait()==0 and partial.stat().st_size==(b-a+1)*B
  with partial.open('r+b') as stream:
   count=[]
   for f,raw in feed(a,b,based):
    i=f-a
    m=np.unpackbits(masks[i]).reshape((H,W))
    m2=m[::2,::2]|m[::2,1::2]|m[1::2,::2]|m[1::2,1::2]
    m3=np.concatenate([m.ravel(),m2.ravel(),m2.ravel()])
    count.append(int(m.sum()))
    stream.seek(i*B);new=np.frombuffer(stream.read(B),dtype='uint8')
    final=np.where(m3,new,np.frombuffer(raw,'uint8'))
    stream.seek(i*B);stream.write(final)
  partial.replace(name)
  (ROOT/'qa'/f'{name.stem}.json').write_text(json.dumps(count))
  print(name.stem,'sec',round(time.time()-last,1),'changed',sum(i>0 for i in count),'frames',flush=True)
if __name__=='__main__':
 make(sys.argv[1])

