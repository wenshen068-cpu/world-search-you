from pathlib import Path
import sys,os,subprocess as sp
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from wbase import *
groups={
 'iva':[3292,3313,3337,3375,3416,3437,3498,3511,3541,3576],
 'ivb':[3599,3611,3621,3638,3649,3650,3662,3675,3680,3694,3703,3708],
 'viii':[7020,7040,7090,7141,7212,7235,7342,7412,7420,7421,7430,7445]}
raw=list((P.parents[1]/'WSY_W1W7_R4/work').glob('*.yuv'))
def image(f):
 for fn in raw:
  a,b=map(int,fn.stem.split('_')[-2:])
  if a<=f<=b:
   with fn.open('rb') as h:
    h.seek((f-a)*1280*720*3//2)
    buf=h.read(1280*720*3//2)
   result=sp.check_output(ff(['-v','error','-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-i','-','-vf','scale=in_color_matrix=bt709:out_range=full:flags=accurate_rnd+full_chroma_int+bicubic','-pix_fmt','rgb24','-f','rawvideo','-']),input=buf)
   return np.frombuffer(result,'uint8').reshape(720,1280,3).copy()
 return list(decode(f,f))[0]
def view(key,new=False,frames=None,compare=False):
 arr=[]
 if new: import gardenpass as gp
 for f in frames or groups[key]:
  a=image(f)
  org=a.copy()
  if new:a=gp.apply(f,a)
  if frames:I.fromarray(a).save(P/f"{'new' if new else 'orig'}{f}.jpg",quality=96,subsampling=0)
  for u in ([org,a] if compare else [a]):
   z=cv.resize(u,(576,324),interpolation=cv.INTER_AREA)
   cv.putText(z,str(f),(18,27),0,.68,(255,50,20),2)
   arr.append(z)
 if len(arr)%2:arr.append(z*0)
 I.fromarray(np.vstack([np.hstack(arr[i:i+2]) for i in range(0,len(arr),2)])).save(P/f'{key}{"_new" if new else ""}.jpg',quality=95)
if __name__=='__main__':
 keys=sys.argv[2:];mode=sys.argv[1]
 if keys and keys[0].isdigit():view('focus',mode!='old',[int(f) for f in keys],mode=='compare')
 else:
  for key in keys or groups:view(key,mode!='old')
