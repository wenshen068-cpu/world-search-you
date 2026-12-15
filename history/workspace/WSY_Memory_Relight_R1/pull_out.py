"""Assemble VI memory only in the local study. Verify the shared exposure after decoding compressed and RGB copies."""
from sources import *
import export as ex
spec=ilu.spec_from_file_location('local_verify_06',D/'verify.py')
ver=ilu.module_from_spec(spec);spec.loader.exec_module(ver)
import hashlib,math
from PIL import ImageFont
from pull6 import camera,stage,scene,pu,out,movie,board,encoder
base=out.name+'/'
primary=base+'06_Pullback'
long=base+'06-09_Pullback'
def assemble():
 key=out/'01_F5382-5459.mkv'
 legs=[(key,5382,5382,5404),(out/'insert_F5405-5414.mkv',5405,5405,5414),(key,5382,5415,5459),(out/'02_F5460-5508.mkv',5460,5460,5508),(D/'parts/06.mkv',5382,5509,5534)]
 enc=encoder(movie)
 expected=5382
 try:
  for path,offset,l,h in legs:
   for f,z in readseg((path,offset),l,h):
    assert f==expected
    enc.stdin.write(z.tobytes())
    expected+=1
 finally:enc.stdin.close();assert enc.wait()==0
 assert expected==5535
 print('RGB',expected-5382,flush=True)
default=ex.enc.copy()
def encode(key):
 # Encode both hinge frames as independent I pictures at the same quantizer.
 ex.enc=default.copy()
 j=ex.enc.index('-crf')
 ex.enc[j:j+2]=['-qp','14','-force_key_frames',f'expr:eq(n,{key})+eq(n,{key+1})','-x264-params','min-keyint=1:scenecut=0:aq-mode=0:mbtree=0']
def previews():
 pcm=ex.music()
 encode(5483-5352)
 w=ex.output(primary,[(6,5352,5553)],pcm)
 try:
  for port,l,h in [((iv,3292),5352,5381),((movie,5382),5382,5534),((vi,5321),5535,5553)]:
   for f,z in readseg(port,l,h):w.stdin.write(z.tobytes())
 finally:w.stdin.close();assert w.wait()==0
 print(primary,flush=True)
 encode(5483-5382);ex.src[6]=(movie,5382)
 ex.export(long,ex.later,pcm)
def pair(a,b):
 d=cv.absdiff(a,b)
 return dict(changed_pixels=int(np.count_nonzero(d.max(axis=2))),peak=int(d.max()),mae=float(d.mean()))
def check():
 qa={}
 h,rad=pu.jewel(84)
 m=h[:,:,3]==255
 print('opaque samples:',m.sum(),flush=True)
 settled={};frames={};moves={}
 ref=dict(readseg((D/'parts/06.mkv',5382),5509,5534))
 for f,z in readseg((movie,5382),5382,5534):
  if f>=5509:assert np.array_equal(z,ref[f])
  if f in (5396,5405,5420,5432,5448,5459,5460,5468,5471,5478,5483,5484,5490,5496,5508,5509):frames[f]=z
  if 5459<=f<=5477 or 5488<=f<=5510:
   reg=z[346-rad:346+rad,640-rad:640+rad,:]
   settled[f]=int(np.count_nonzero(np.any(reg[m]!=h[:,:,:3][m],axis=1)))
  if f<=5459:
   x,y,s,a=camera(f);pivot=scene.PIV[(f>=5390)+(f>=5393)+(f>=5396)]
   moves[f]=[pivot,x,y,s,a,stage(f)[2]]
   assert abs(s*173-stage(f)[2])<1e-8
   if f>5382:assert s<moves[f-1][3]
 qa['rgb']=pair(frames[5483],frames[5484])
 qa['rgb']['hashes']=[hashlib.sha256(frames[j]).hexdigest() for j in (5483,5484)]
 qa['rgb']['star_facet_checked_pixels']=int(m.sum())
 qa['rgb']['star_facet_different_pixels']=settled
 qa['rgb']['unchanged_from_previous']=[5509,5534]
 qa['camera']=moves
 print('hinge',qa['rgb']['changed_pixels'],'inlay',max(settled.values()),flush=True)
 assert qa['rgb']['changed_pixels']==0 and max(settled.values())==0
 # A clean view of the clasp through the pullback. Lower row shares the same real screen coordinates.
 crops=I.new('RGB',(1200,570),'#1c1930')
 for i,(f,x,y) in enumerate([(5396,451,56),(5420,357,117),(5459,397,210)]):
  crops.paste(I.fromarray(frames[f][y:y+330,x:x+400]),(i*400,0))
 for i,f in enumerate([5460,5471,5483,5496,5509]):
  crops.paste(I.fromarray(frames[f][226:466,520:760]),(i*240,330))
 crops.save(out/'Bun_to_desk.png')
 board(frames,4,368,'sequence.jpg')
 decoded={}
 for name,l,cnt in [(primary,5352,202),(long,5382,sum(h-l+1 for n,l,h in ex.later))]:
  chosen={}
  for n,z in ver.probe(name,cnt):
   f=n+l
   if f in (5483,5484):chosen[f]=z.copy()
   if name==primary and f in (5361,5381,5382,5389,5396,5405,5413,5421,5439,5454,5457,5461,5465,5470,5474,5479,5483,5484,5489,5490,5496,5508,5509,5515,5534,5535,5553):decoded[f]=z.copy()
  qa[name]=dict(ver.timeline[name],hinge=pair(chosen[5483],chosen[5484]))
  print(qa[name],flush=True)
 board(decoded,4,320,'decoded.jpg')
 (out/'verification.json').write_text(json.dumps(qa,indent=1))
if __name__=='__main__':
 if 'assemble' in sys.argv:assemble()
 if 'export' in sys.argv:previews()
 if 'check' in sys.argv:check()
