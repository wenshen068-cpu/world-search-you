from assemble23 import *
def audit():
 doc=json.loads((d/'A23_sources.json').read_text('utf8'))
 assert doc['sha256']==old.hash_file(target)
 info={'file':target.name,'sha256':doc['sha256'],'probe':review.probe(target,1280),'audio':old.ahash(target),'segments':[]}
 assert info['audio']==old.ahash(A)==old.ahash(old.src)
 sp.run(ff+['-i',str(target),'-map','0:a:0','-f','null','-'],check=True)
 db=index();actual=old.blocks(ff+['-i',str(target),'-map','0:v:0','-pix_fmt','yuv420p','-f','rawvideo','-'])
 checkidx={8433,8446,8459,8665,8678,8691,8496,8500,8504,8414,8412,8410,8399,8481,8482,8520,8527}
 clock=json.loads((qadir/'dog23.json').read_bytes())
 checkidx.update(c['pose'] for c in clock.values() if c['pose']>=8428)
 checkidx.update(int(k) for k,c in clock.items() if c['pose']>=8428)
 rois={}
 for (l,h,k),row in zip(items(),doc['edits'],strict=True):
  err=[];sh=hashlib.sha256()
  for f,ref in enumerate(yuv((l,h,k),db),l):
   sh.update(ref)
   got=next(actual)
   if f==5483:hold=got
   if f==5484:assert got==hold
   if f==8766:last=got
   if f>=8766:assert last==got
   if f in checkidx:rois[f]=np.frombuffer(got,np.uint8)[:1280*720].reshape(720,1280)[319:532,166:410].copy()
   err.append(cv.mean(cv.absdiff(np.frombuffer(got,np.uint8),np.frombuffer(ref,np.uint8)))[0])
  assert f==h and sh.hexdigest()==row['yuv_sha256'] and max(err)<1.75
  info['segments'].append(dict(name=k,l=l,h=h,worst=l+int(np.argmax(err)),mae=round(float(np.mean(err)),5),peak=round(max(err),5)))
  if h>=8348 or h in [1855,3291,5381,6220,6868,8272]:print('verified through F',h,k,round(max(err),5),flush=True)
 assert next(actual,None)==None
 info['decode_all']=8857
 info['unchanged_audio']=True
 info['hold_5483_5484']=True;info['hold_last_91']=True
 info['pose_luma_error']={int(k):float(np.round(cv.mean(cv.absdiff(rois[int(k)],rois[c['pose']]))[0],3)) for k,c in clock.items() if c['pose']>=8428}
 assert max(info['pose_luma_error'].values())<1.6
 for f in (8665,8678,8691):assert cv.mean(cv.absdiff(rois[8414],rois[f]))[0]>5
 assert cv.mean(cv.absdiff(rois[8520],rois[8527]))[0]<1
 info['dog_reference_peaks']=[8433,8446,8459];info['dog_replay_peaks']=[8665,8678,8691]
 print('maximum dog deviation',max(info['pose_luma_error'].values()),flush=True)
 (d/'verification.json').write_text(json.dumps(info,indent=2,ensure_ascii=False),'utf8')
if __name__=='__main__':audit()

