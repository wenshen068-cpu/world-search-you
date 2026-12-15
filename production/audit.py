"""Inspect encoded samples, plot all production-marker windows and count exact overlapping frames."""
from check import *
from headers import raw
from scanmark import rules
from clean import kind
def sheet(src,frames,size=(400,225),ncols=3,name='final_samples',scale=1,shrink=True):
 cap=cv.VideoCapture(str(src));assert cap.isOpened()
 sm=[]
 for f in frames:
  cap.set(cv.CAP_PROP_POS_FRAMES,f)
  ok,im=cap.read()
  assert ok,f
  if scale>1:im=im[round(im.shape[0]*.1):]
  thumb=cv.resize(im,size,interpolation=cv.INTER_AREA)
  sm.append(thumb)
 cap.release()
 while len(sm)%ncols:sm.append(np.zeros_like(sm[0]))
 board=np.vstack([np.hstack(sm[i:i+ncols]) for i in range(0,len(sm),ncols)])
 cv.imencode('.jpg',board,[cv.IMWRITE_JPEG_QUALITY,94])[1].tofile(ROOT/'qa'/f'{name}.jpg')
def markers(src):
 # Look for the static slash/F part of the original timecode in a downsampled
 # luma band. A per-scene template catches either polarity.
 pick=ROOT/'work/topfinal.y8'
 sp.run(ff(['-xerror','-threads',6,'-i',src,'-an','-filter_threads',2,'-vf','crop=630:66:1290:0,extractplanes=y,scale=420:44:flags=area','-pix_fmt','gray','-f','rawvideo',pick]),check=True)
 a=np.memmap(pick,mode='r',dtype=np.uint8).reshape(-1,44,420)
 assert len(a)==N
 old=raw();info=[]
 for k,(f,l,r,x0,x1,ta,tb) in enumerate(rules):
  roi=np.s_[6:29,ta-860:tb-860]
  z=old[f][roi].astype('f').ravel();z-=z.mean()
  def correlate(a):
   cut=a[l:r,6:29,ta-860:tb-860].astype('f').reshape(r-l,-1)
   cut-=cut.mean(axis=1)[:,None]
   return (cut@z)/(np.maximum(np.linalg.norm(cut,axis=1),200)*np.linalg.norm(z))
  before,after=map(correlate,[old,a])
  visible=(np.abs(before)>.46)
  detections=np.flatnonzero(abs(after)>.46)+l
  info.append(dict(start=l,end=r-1,matched_before=int(visible.sum()),matched_after=len(detections),peak=float(np.max(abs(after))),hits=detections.tolist()))
  print(l,r,int(visible.sum()),'after',len(detections),round(float(np.max(abs(after))),3),'frames',detections[:15],flush=True)
 (ROOT/'qa/corners.json').write_text(json.dumps(info,indent=2))
def proof_pair(src,name='R4-R5_frames'):
 import csv
 edl=ROOT/'qa'/f'{src.stem}.csv'
 chosen=[1286,1755,2731,2960,3077,3452,5000,5330,5484,5515,5545,5587,5651,5755,6370,6649,7430,7800,7975]
 dd={int(k['global_frame']):int(k['display_frame']) for k in csv.DictReader(edl.open())}
 for i in range(0,len(chosen),6):
  f=[dd[k]for k in chosen[i:i+6] if k in dd]
  if f:sheet(src,f,(1056,330),1,name+str(i//6))
def inspect_film():
 for i,fs in enumerate([[0,208,453,606,795,1159,1286,1787,1885,2206,2418,2588,2731,2960,3077,3215],[3404,3525,3655,3708,3726,3746,4215,4422,4757,5000,5199,5330,5389,5471,5483,5508],[5509,5545,5579,5651,5741,5810,6144,6370,6401,6668,6684,6790,7017,7266,7428,7443],[7454,7468,7482,7611,7740,7763,7800,7832,7975,8196,8272,8430,8526,8712,8754,8856]]):
  sheet(OUT,fs,(392,221),4,'part'+str(i+1))
 from edge_audit import look
 look([0,144,384,526,690,1120,1280,1720,2045,2414,2525,2794,2911,3113,3258,3575,3704,4085,4362,4426,4490,4555,4711,5187,5365,5483,5580,6655,7017,7083,7420,7775,7832,8150,8255,8714],'final_corners',OUT)
if __name__=='__main__':
 if 'compare' in sys.argv:proof_pair(MEDIA/'WSY_R4_R5.mp4')
 if 'markers' in sys.argv:markers(OUT)
 if 'film' in sys.argv:inspect_film()


