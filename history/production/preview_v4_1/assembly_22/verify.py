from assemble import *
import numpy as np,cv2 as cv
from itertools import groupby
cv.setNumThreads(1)
q=d/'qa'
proxy=q/'A22_watch_960.mp4'
def probe(p,w):
 obj=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,nb_frames,avg_frame_rate,start_time,duration,time_base,sample_rate,color_space','-of','json',str(p)]))
 v,a=obj['streams']
 assert int(v['nb_frames'])==8857 and v['avg_frame_rate']=='30/1' and v['width']==w and v['height']==w*9//16
 assert v['color_space']=='bt709' and all(abs(float(x['duration'])-8857/30)<.00001 and float(x['start_time'])==0 for x in (a,v))
 pk=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,dts','-of','json',str(p)]))['packets']
 assert v['time_base']=='1/44100' and sorted(int(x['pts']) for x in pk)==list(range(0,8857*1470,1470))
 assert all(int(x['dts'])<int(y['dts']) for x,y in zip(pk,pk[1:]))
 assert ahash(p)==ahash(src)
 print(p.name,v['nb_frames'],v['duration'],'timestamps, original audio OK',flush=True)
 return obj
def check():
 db=source_index();items=load_edits()
 manifest=json.loads((d/'A22_sources.json').read_text(encoding='utf-8'))
 assert hash_file(target)==manifest['sha256']
 info={'technical_only':True,'file':target.name,'sha256':manifest['sha256'],'media':probe(target,1280),'audio':ahash(target),'segments':[]}
 # Compare every decoded delivery frame to the matching uncompressed input
 # on the actual edit timeline, with no recourse to any historical rating.
 film=blocks(opts+['-i',str(target),'-map','0:v','-f','rawvideo','-pix_fmt','yuv420p','-'])
 for item,entry in zip(items,manifest['edits'],strict=True):
  l,h,key=item;refhash=hashlib.sha256()
  err=[];peaks=[]
  for f,y in enumerate(blocks(decode(item,db)),l):
   refhash.update(y);r=next(film)
   if f==5483:hold=r
   if f==5484:assert hold==r
   if f==8766:last=r
   if f>=8766:assert r==last
   diff=cv.absdiff(np.frombuffer(r,np.uint8),np.frombuffer(y,np.uint8))
   err.append(float(cv.mean(diff)[0]));peaks.append(float(cv.mean(diff[::8])[0]))
  assert f==h and refhash.hexdigest()==entry['yuv_sha256']
  info['segments'].append(dict(name=key,first=l,last=h,worst_f=l+int(np.argmax(err)),mae_avg=round(float(np.mean(err)),5),mae_max=round(max(err),5)))
  print(key,l,h,round(max(err),4),flush=True)
  assert max(err)<1.85
 assert next(film,None) is None
 info.update(full_decode=True,pts_1470_all=True,dts_increasing=True,hold_5483_5484=True,hold_last_91=True,source_match=8857)
 sp.run(opts+['-i',str(target),'-map','0:a:0','-f','null','-'],check=True)
 if proxy.exists():
  info['proxy']=probe(proxy,960)
  sp.run(opts+['-i',str(proxy),'-map','0:v','-map','0:a','-f','null','-'],check=True)
 (d/'verification.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
if __name__=='__main__':check()

