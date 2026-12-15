"""Use the IX hold as the actual foreground in I. Preserve the original boot plate and UI."""
from assemble23 import *
def planes(buf):
 u=np.frombuffer(buf,dtype='uint8')
 return u[:921600].reshape(720,1280),u[921600:1152000].reshape(360,640),u[1152000:].reshape(360,640)
def mixcell(z,src,fac,step):
 x0,x1,y0,y1=944//step,1040//step,244//step,436//step
 yy,xx=np.mgrid[y0:y1,x0:x1]*step+(step-1.)/2
 X=np.abs(xx-995.5);Y=np.abs(yy-341.5)
 # Keep every sample of the lock, including tip antialiasing and its 4:2:0 neighbours.
 # On blank paper, match the neighbourhood too. Let boot grid strokes enter behind it.
 alpha=np.minimum(np.clip((11-X)/4,0,1),np.clip((51-Y)/4,0,1))
 broad=np.minimum(np.clip((43-X)/12,0,1),np.clip((93-Y)/12,0,1))
 alpha=np.maximum(alpha,broad*fac);alpha*=alpha*(3-2*alpha)
 roi=np.s_[y0:y1,x0:x1]
 z[roi]=np.rint(src[roi]*alpha+z[roi]*(1-alpha)).astype('uint8')
def bake():
 db=old.source_index()
 last=frame(9,8856)
 plate=home/'Argon_Hairline_R1/Hair_1280.png'
 assert np.array_equal(np.array(I.open(plate)),last)
 # Identical conversion path for the two shots, without round-tripping the UI to RGB.
 tail=planes(list(yuv((8856,8856,'R5_09'),db))[0])
 out=d/'I_strand.mkv'
 assert not out.exists()
 tmp=d/'cache/strand.mkv'
 p=sp.Popen(ff+['-y','-f','rawvideo','-s','1280x720','-r','30','-pix_fmt','yuv420p','-colorspace','bt709','-color_range','tv','-i','pipe:0','-an','-c:v','libx264','-qp','0','-preset','ultrafast','-g','16','-threads','3','-colorspace','bt709','-color_range','tv',str(tmp)],stdin=sp.PIPE)
 hashes=[]
 try:
  for f,base in enumerate(yuv((0,76,'A21'),db)):
   b=bytearray(base);n=planes(b)
   for i,(z,src) in enumerate(zip(n,tail)):
    step=1 if not i else 2
    mixcell(z,src,max(0,1-f/2),step)
    sl=np.s_[296//step:388//step,990//step:1002//step]
    assert np.array_equal(z[sl],src[sl])
   p.stdin.write(b)
   hashes.append(hashlib.sha256(b).hexdigest())
 finally:
  p.stdin.close();assert not p.wait()
 assert len(hashes)==77
 assert [hashlib.sha256(b).hexdigest() for b in old.blocks(ff+['-i',str(tmp),'-map','0:v','-pix_fmt','yuv420p','-f','rawvideo','-'])]==hashes
 tmp.rename(out)
 print('identical YUV strand cell from R5_09 on all 77 boot frames',out.stat().st_size,flush=True)
if __name__=='__main__':bake()
