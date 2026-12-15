"""Audit the two edits against the R2.1 RGB ledger and the A20 seam."""
from package import *
from contact_ink import bead
from seam import plate_motion
ORIG=ROOT.parent/'WSY_VI_Climax_R2_1'
def read(n):return np.asarray(Image.open(P/f'{n}.png').convert('RGB'))
def audhash(p):
 return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-c','copy','-f','hash','-hash','SHA256','-']).decode().strip().split('=')[1]
def read_table(p):
 with p.open(encoding='utf-8-sig') as f:return {int(r[0]):r[-1] for r in list(csv.reader(f))[1:]}
def delta():
 data={}
 if (ORIG/'帧校验.csv').is_file():
  assert sha(ORIG/'帧校验.csv')==sha(A/'R21_rgb.csv')
  assert sha(ORIG/'assets'/SONG.name)==sha(SONG)
 before=read_table(A/'R21_rgb.csv');after=read_table(ROOT/'帧校验.csv')
 assert sorted(before)==sorted(after)==list(range(5594,6112))
 altered=[i for i in after if before[i]!=after[i]]
 assert altered==[*range(5978,5982),*range(6009,6094)],altered
 data['source_rgb']={'compared':518,'changed':len(altered),'locked':518-len(altered),'locked_differences':0,'frozen_ranges_inclusive':[[5594,5977],[5982,6008],[6094,6111]]}
 with (ROOT/'R2_2_差异逐帧.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['全局帧','源像素','R2.1 RGB24 SHA256','R2.2 RGB24 SHA256'])
  for k in after:w.writerow([k,'修改' if k in altered else '冻结',before[k],after[k]])
 data['aac_payload_sha256']={}
 expected=['10dc9a226e4cc4a1385e108e3d8f942852c3e6db8012f740f0ec0740ab5bff4f','4c87979b737b5f1ddfcc5a28f8d78965facd0121dd009c9112b3021f93e6b656']
 for idx,(name,l,h) in enumerate(names):
  dest=M/(name+'.mp4')
  result=audhash(dest)
  if idx<2:assert result==expected[idx]
  if (ORIG/'media'/dest.name.replace('R2_2_','R2_')).is_file():assert result==audhash(ORIG/'media'/dest.name.replace('R2_2_','R2_'))
  data['aac_payload_sha256'][dest.name]=result
 data['context_padding_equal_count']=sum(sha(P/f'{i}.png')==sha(A/f'context/{i}.png') for i in [*range(5559,5594),*range(6112,6137)])
 assert data['context_padding_equal_count']==60
 if OLD.exists():
  checks=0
  for l,h in [(5559,5593),(6112,6136)]:
   raw=sp.check_output(['ffmpeg','-v','error','-ss',str((l-5198)/30),'-i',OLD,'-frames:v',str(h-l+1),'-threads','3','-pix_fmt','rgb24','-f','rawvideo','-'])
   for k,ar in enumerate(np.frombuffer(raw,'uint8').reshape(-1,720,1280,3)):
    assert np.array_equal(read(l+k),ar)
    checks+=1
  assert checks==60;data['context_vs_A20_mp4']=checks
 cur=read(6111);nxt=np.asarray(Image.open(A/'A20_6112.png').convert('RGB'))
 def extent(rgb):
  roi=rgb[529:608,190:1100];m=(roi.max(axis=2)<100)
  ys,xs=np.where(m)
  return [int(xs.min()+190),int(ys.min()+529),int(xs.max()+191),int(ys.max()+530)]
 assert extent(cur)==extent(nxt)==[259,530,1021,598]
 assert np.array_equal(cur[435:530],nxt[435:530])
 assert np.array_equal(cur[539:590,278:983],nxt[539:590,278:983])
 for f in range(6104,6111):assert np.array_equal(read(f)[80:427,375:1050],cur[80:427,375:1050]),f
 # F6112 starts drawing the *new* thin frame at the upper amber endpoint.
 assert np.array_equal(cur[139:427],nxt[139:427])
 assert np.array_equal(cur[80:139,:1006],nxt[80:139,:1006])
 d=np.any(cur!=nxt,axis=2)
 data['seam_F6111_A20_F6112']={'code_xyxy_exclusive':[extent(cur),extent(nxt)],'bar_top_jump_px':0,'pointer_diff_pixels':int(d[435:530].sum()),'text_interior_diff_pixels':int(d[539:590,278:983].sum()),'origin':[640,380],'fixed_traces_frames':[6104,6111],'new_A20_frame_stroke_pixels_at_endpoint':int(d[80:139].sum()),'inside_edge_and_return_mark_pixels':int(d[530:598].sum())}
 # Test the actual distribution files as well. Both encoded MP4s are BT.709.
 def block(path,f0,f1,f2):
  raw=sp.check_output(['ffmpeg','-v','error','-ss',str((f1-f0)/30),'-i',path,'-frames:v',str(f2-f1+1),'-pix_fmt','rgb24','-f','rawvideo','-'])
  return np.frombuffer(raw,'uint8').reshape(-1,720,1280,3)
 rgb=block(M/(names[1][0]+'.mp4'),5559,6111,6112)
 assert [extent(i) for i in rgb]==[[259,530,1021,598]]*2
 data['context_MP4_measured_code_rect_xyxy_exclusive']=[extent(i) for i in rgb]
 def tip(p):
  # Determine extremes of the printed arrow outline without the code bar.
  m=np.uint8(p[443:528,880:982].max(axis=2)<112)
  x,y,w,h=cv.boundingRect(m)
  return [x+880,y+443,w,h]
 data['context_MP4_measured_cursor_dark_bbox_xywh']=[tip(i) for i in rgb]
 assert np.max(np.abs(np.diff([tip(i) for i in rgb],axis=0)))<=1
 with (ROOT/'动作定位.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['全局帧','对象','中心X','中心Y','X半径','Y半径','箭尖X','箭尖Y','箭头转角','按下'])
  for k in range(5753,5810):
   w.writerow([k,'墨滴',*[round(v,3) for v in bead(k)[:4]]])
  for k in range(6094,6112):
   y,sx,sy,x,v,r,sc,press=plate_motion(k)
   w.writerow([k,'代码条' if k==6111 else '铅字',640,y,round(sx*448,3),round(sy*53,3),x,v,r,int(press)])
 # Droplet centre and two glints meet the first frozen ink shot on precisely the same coordinates.
 ink=[read(f) for f in [5809,5810]]
 for ar in ink:
  assert np.all(ar[433,611]<80) and np.all(ar[383,581]>190) and np.all(ar[399,565]>190)
 assert np.array_equal(ink[0][375:449,556:671],ink[1][375:449,556:671])
 data['ink_match']={'origin':[640,380],'match_centre':[611,433],'glints':[[581,383],[565,399]],'same_RGB_patch_xyxy_exclusive':[556,375,671,449]}
 from measure import measure,impulses
 data['dynamics']=impulses(after)
 data['audio_and_video']=json.loads((ROOT/'technical.json').read_text(encoding='utf8'))
 data['song_sha256']=sha(SONG)
 data['RGB_R21_ledger_sha256']=sha(A/'R21_rgb.csv')
 data['RGB_R22_ledger_sha256']=sha(ROOT/'帧校验.csv')
 data['lighting']=measure()
 (ROOT/'delta_R2_1_to_R2_2.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
 print('Impact pass. Full range:',data['lighting']['full_518_limit_met'])
if __name__=='__main__':delta()

