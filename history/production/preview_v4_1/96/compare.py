from delta import *
def aac(path):
 args=['ffprobe','-v','error','-select_streams','a:0','-show_packets','-show_entries','packet=pts,dts,duration,size,data_hash,side_data_list','-show_data_hash','sha256','-of','json',path]
 return json.loads(sp.check_output(args))['packets']
def decode(v):
 return sp.Popen(['ffmpeg','-v','error','-threads','2','-i',v,'-map','0:v','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=sp.PIPE)
def compare():
 base='../94/94.mp4';out='96.mp4'
 assert hashfile(base)=='1a16345d4fdc8bea4d0a77a103b500d6d8e522377d99e2b77ddce65a482b4dad'
 aa=aac(base);ab=aac(out)
 print(len(aa),len(ab),aa[-1],ab[-1],flush=True)
 assert aa==ab and len(aa)>1800 and all(p['data_hash'].startswith('SHA256:') for p in aa)
 with open('aac.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['index','pts','duration','bytes','sha256_both'])
  for n,q in enumerate(aa):w.writerow([n,q['pts'],q['duration'],q['size'],q['data_hash'][7:]])
 src=obj('source96');ref=obj('../94/source94');support=obj('support')
 assert all(src[f]==v for f,v in support['source'].items())
 assert all(src[p.stem[1:]]==digest(I.open(p)) for p in Path('detail').glob('F*.png'))
 assert hashfile('lyrics.csv')==hashfile('../94/lyrics.csv') and hashfile('frames.csv')==hashfile('../94/frames.csv')
 changed=[f for f in range(7013,8273) if ref[str(f)]!=src[str(f)]]
 assert changed==list(range(7627,7780))
 frames=[];hold=[];outside=0
 with decode(base) as p,decode(out) as q,open('diff.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['F','shot','source_pixels_changed','hem_px','header_px','hem_xyxy','header_xyxy','94_sha256','96_sha256','decoded_yuv420_changed_samples','decoded_peak'])
  for f in range(7013,8273):
   a,b=[np.frombuffer(z.stdout.read(1280*720*3//2),'uint8') for z in [p,q]]
   assert a.size==b.size==1382400
   diff=cv.absdiff(a,b)
   if 7766<=f<=7779:hold.append(hashlib.sha256(b).hexdigest())
   if diff.any():
    frames.append(f)
    if f not in changed:outside=max(outside,int(diff.max()))
   row=support['stats'].get(str(f),[0,0,0,[],[]])
   w.writerow([f,shot(f)[1],*row,ref[str(f)],src[str(f)],int(np.count_nonzero(diff)),int(diff.max())])
  assert not p.stdout.read() and not q.stdout.read()
 assert p.returncode==q.returncode==0 and len(set(hold))==1
 assert not set([7013,8272,7779+1])&set(frames)
 result=dict(reference=hashfile(base),final=hashfile(out),source_changed=runs(changed),source_same=1260-len(changed),decoded_changed=runs(frames),decode_max_outside=outside,source_hold_hash=support['hold'],decoded_hold_hash=hold[0],source_unique=1,yuv_unique=len(set(hold)),aac_identical_packets=len(aa),same_pts_duration_side_data=aa==ab,detail=len(list(Path('detail').glob('F*.png'))),header_relative_contrast=support['text_relative_contrast'])
 print(result);Path('delta.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':compare()
